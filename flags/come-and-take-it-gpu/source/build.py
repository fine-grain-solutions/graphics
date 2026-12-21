#!/usr/bin/env python3
"""
Rebuild every color scheme for the "Come and Take It" GPU flags (2-fan and 3-fan)
as standalone SVG, vector PDF, and 3000x2000 PNG.

Requirements: Python 3 and Typst (https://typst.app) with Nimbus Sans Narrow Bold.
All fan blades, hubs, and PCIe pin slots are true evenodd vector cutouts so the
transparent variants work cleanly on any background.
"""

import math
import os
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
W, H = 1500.0, 1000.0

# (name, background, foreground, star/accent) — "none" background = transparent
SCHEMES = [
    ("classic",           "#FFFFFF", "#111111", "#111111"),
    ("inverted",          "#0B0B0C", "#F2F2F0", "#F2F2F0"),
    ("fgs-dark",          "#0B0B0C", "#E8E8E6", "#EC5C39"),
    ("lone-star",         "#FFFFFF", "#002868", "#BF0A30"),
    ("navy",              "#002868", "#FFFFFF", "#BF0A30"),
    ("parchment",         "#EDE3CC", "#1E1A14", "#1E1A14"),
    ("gadsden-yellow",    "#F5C518", "#111111", "#111111"),
    ("terminal",          "#000000", "#33FF66", "#33FF66"),
    ("transparent-black", None,      "#111111", "#111111"),
    ("transparent-white", None,      "#FFFFFF", "#FFFFFF"),
]


def fmt(n: float) -> str:
    s = f"{n:.3f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def extract_text_svg_group(
    text: str,
    font_family: str,
    font_size: float,
    weight: str = "bold",
    stretch: str = "87.5%",
    tracking: str = "0.5pt",
    scale_x: float = 0.80,
    center_x: float = 750.0,
    baseline_y: float = 886.0,
) -> tuple[str, str]:
    """Compile slogan text via Typst and flatten outlined glyphs into inline <path>s."""
    with tempfile.TemporaryDirectory() as td:
        typ_path = Path(td) / "t.typ"
        svg_path = Path(td) / "t.svg"
        typ_src = (
            f'#set page(width: 2400pt, height: 400pt, margin: 0pt, fill: none)\n'
            f'#place(top + left, dx: 0pt, dy: 80pt, block(width: 2400pt, align(center, '
            f'text(font: "{font_family}", weight: "{weight}", stretch: {stretch}, '
            f'size: {font_size}pt, fill: rgb("#000000"), tracking: {tracking})[{text}])))\n'
        )
        typ_path.write_text(typ_src)
        cmd = ["typst", "compile", "--format", "svg"]
        for candidate in ("/usr/share/fonts/opentype/urw-base35",):
            if os.path.isdir(candidate):
                cmd += ["--font-path", candidate]
        cmd += [str(typ_path), str(svg_path)]
        subprocess.run(cmd, check=True)
        raw = svg_path.read_text()

    root = ET.fromstring(raw)
    ns = {"svg": "http://www.w3.org/2000/svg", "xlink": "http://www.w3.org/1999/xlink"}

    glyphs: dict[str, str] = {}
    for sym in root.findall(".//svg:defs/svg:symbol", ns) + root.findall(".//svg:defs/svg:g", ns):
        gid = sym.attrib.get("id")
        path_el = sym.find("svg:path", ns)
        if gid and path_el is not None:
            glyphs[gid] = path_el.attrib["d"]
    for p in root.findall(".//svg:defs/svg:path", ns):
        pid = p.attrib.get("id")
        if pid:
            glyphs[pid] = p.attrib["d"]

    placements = []
    outer_dx, outer_dy = 0.0, 0.0
    mat_tx, mat_ty = 0.0, 0.0

    for g in root.iter("{http://www.w3.org/2000/svg}g"):
        tr = g.attrib.get("transform", "")
        m_trans = re.match(r"translate\(([-\d.]+)\s+([-\d.]+)\)", tr)
        if m_trans:
            outer_dx, outer_dy = float(m_trans.group(1)), float(m_trans.group(2))
        m_mat = re.match(r"matrix\(1 0 0 -1 ([-\d.]+) ([-\d.]+)\)", tr)
        if m_mat:
            mat_tx, mat_ty = float(m_mat.group(1)), float(m_mat.group(2))
            for use in g.findall("svg:use", ns):
                href = use.attrib.get("{http://www.w3.org/1999/xlink}href", "")
                gid = href.lstrip("#")
                ux = float(use.attrib.get("x", "0"))
                uy = float(use.attrib.get("y", "0"))
                if gid in glyphs:
                    placements.append((ux, uy, glyphs[gid]))

    if not placements:
        raise RuntimeError(f"Failed to extract glyphs for {text!r}")

    local_center_x = 1200.0 - outer_dx - mat_tx
    parts = [
        f'    <path d="{d}" transform="translate({fmt(ux - local_center_x)},{fmt(uy)})"/>'
        for ux, uy, d in placements
    ]
    group_transform = f"translate({fmt(center_x)},{fmt(baseline_y)}) scale({fmt(scale_x)},-1)"
    return group_transform, "\n".join(parts)


def star_path(cx: float, cy: float, r_outer: float, r_inner: float) -> str:
    pts = []
    for i in range(10):
        ang = math.radians(-90.0 + i * 36.0)
        r = r_outer if i % 2 == 0 else r_inner
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    cmds = [f"M {fmt(pts[0][0])} {fmt(pts[0][1])}"]
    for x, y in pts[1:]:
        cmds.append(f"L {fmt(x)} {fmt(y)}")
    cmds.append("Z")
    return " ".join(cmds)


def circle_subpath(cx: float, cy: float, r: float, ccw: bool = True) -> str:
    sweep = 0 if ccw else 1
    return (
        f"M {fmt(cx - r)} {fmt(cy)} "
        f"A {fmt(r)} {fmt(r)} 0 1 {sweep} {fmt(cx + r)} {fmt(cy)} "
        f"A {fmt(r)} {fmt(r)} 0 1 {sweep} {fmt(cx - r)} {fmt(cy)} Z"
    )


def rect_subpath(x: float, y: float, w: float, h: float, rx: float = 0.0) -> str:
    if rx <= 0.0:
        return f"M {fmt(x)} {fmt(y)} H {fmt(x + w)} V {fmt(y + h)} H {fmt(x)} Z"
    r = min(rx, w / 2.0, h / 2.0)
    return (
        f"M {fmt(x + r)} {fmt(y)} "
        f"H {fmt(x + w - r)} "
        f"A {fmt(r)} {fmt(r)} 0 0 1 {fmt(x + w)} {fmt(y + r)} "
        f"V {fmt(y + h - r)} "
        f"A {fmt(r)} {fmt(r)} 0 0 1 {fmt(x + w - r)} {fmt(y + h)} "
        f"H {fmt(x + r)} "
        f"A {fmt(r)} {fmt(r)} 0 0 1 {fmt(x)} {fmt(y + h - r)} "
        f"V {fmt(y + r)} "
        f"A {fmt(r)} {fmt(r)} 0 0 1 {fmt(x + r)} {fmt(y)} Z"
    )


def fan_cutout_subpaths(
    cx: float,
    cy: float,
    r_outer: float,
    r_hub: float,
    hub_gap: float = 6.5,
    n_blades: int = 9,
    start_deg: float = -82.0,
) -> list[str]:
    subpaths = [circle_subpath(cx, cy, r_hub, ccw=True)]
    r_in = r_hub + hub_gap
    step = 360.0 / n_blades

    def pt(r: float, deg: float) -> tuple[float, float]:
        a = math.radians(deg)
        return (cx + r * math.cos(a), cy + r * math.sin(a))

    for i in range(n_blades):
        a0 = start_deg + i * step
        p_in_cw = pt(r_in, a0 + 14.5)
        p_out_cw = pt(r_outer, a0 - 1.0)
        p_out_ccw = pt(r_outer, a0 - 35.2)
        p_in_ccw = pt(r_in, a0 - 14.0)

        r_mid1 = r_in + (r_outer - r_in) * 0.40
        r_mid2 = r_in + (r_outer - r_in) * 0.78
        c1_cw = pt(r_mid1, a0 + 17.5)
        c2_cw = pt(r_mid2, a0 + 11.5)
        c1_ccw = pt(r_mid2, a0 - 18.5)
        c2_ccw = pt(r_mid1, a0 - 11.0)

        blade = (
            f"M {fmt(p_in_cw[0])} {fmt(p_in_cw[1])} "
            f"C {fmt(c1_cw[0])} {fmt(c1_cw[1])}, {fmt(c2_cw[0])} {fmt(c2_cw[1])}, {fmt(p_out_cw[0])} {fmt(p_out_cw[1])} "
            f"A {fmt(r_outer)} {fmt(r_outer)} 0 0 0 {fmt(p_out_ccw[0])} {fmt(p_out_ccw[1])} "
            f"C {fmt(c1_ccw[0])} {fmt(c1_ccw[1])}, {fmt(c2_ccw[0])} {fmt(c2_ccw[1])}, {fmt(p_in_ccw[0])} {fmt(p_in_ccw[1])} "
            f"A {fmt(r_in)} {fmt(r_in)} 0 0 1 {fmt(p_in_cw[0])} {fmt(p_in_cw[1])} Z"
        )
        subpaths.append(blade)

    return subpaths


def build_gpu_paths(
    num_fans: int,
    center_x: float = 750.0,
    shroud_top: float = 282.0,
    shroud_h: float = 315.0,
) -> tuple[str, str]:
    s = shroud_h / 296.0

    if num_fans == 2:
        shroud_w = 732.0 * s
        fan_r_outer = 130.0 * s
        fan_r_hub = 44.5 * s
        fan_hub_gap = 6.5 * s
        fan_offsets = [-195.5 * s, +195.5 * s]
        corner_r = 44.0 * s
        shroud_cx = center_x + 14.0 * s
    elif num_fans == 3:
        shroud_w = 930.0 * s
        fan_r_outer = 123.0 * s
        fan_r_hub = 42.0 * s
        fan_hub_gap = 6.0 * s
        fan_offsets = [-284.0 * s, 0.0, +284.0 * s]
        corner_r = 40.0 * s
        shroud_cx = center_x + 12.0 * s
    else:
        raise ValueError("num_fans must be 2 or 3")

    xL = shroud_cx - shroud_w / 2.0
    xR = shroud_cx + shroud_w / 2.0
    yT = shroud_top
    yB = shroud_top + shroud_h
    fan_cy = (yT + yB) / 2.0

    pcie_x0 = xL + 144.0 * s
    pcie_drop = 34.0 * s
    pcie_yB = yB + pcie_drop

    pwr_pins = 4
    pin_w = 4.6 * s
    pin_gap = 4.2 * s
    pin_pad_x = 4.0 * s
    pin_h = 16.5 * s
    pin_bottom_bar = 4.5 * s
    pin_y = pcie_yB - pin_bottom_bar - pin_h

    pwr_w = pin_pad_x * 2 + pwr_pins * pin_w + (pwr_pins - 1) * pin_gap
    pwr_x1 = pcie_x0 + pwr_w

    key_w = 8.0 * s
    key_r = key_w / 2.0
    key_top_y = yB + 7.5 * s
    data_x0 = pwr_x1 + key_w

    data_pins = 24
    data_w = pin_pad_x * 2 + data_pins * pin_w + (data_pins - 1) * pin_gap
    data_x1 = data_x0 + data_w

    latch_gap_w = 10.5 * s
    latch_gap_r = latch_gap_w / 2.0
    latch_x0 = data_x1 + latch_gap_w
    latch_neck_w = 16.0 * s
    latch_hook_ext = 17.0 * s
    latch_y_shelf = yB + 11.5 * s
    latch_y_bot = yB + 27.5 * s
    latch_chamfer = 6.5 * s

    outer = (
        f"M {fmt(xL + corner_r)} {fmt(yT)} "
        f"H {fmt(xR - corner_r)} "
        f"A {fmt(corner_r)} {fmt(corner_r)} 0 0 1 {fmt(xR)} {fmt(yT + corner_r)} "
        f"V {fmt(yB - corner_r)} "
        f"A {fmt(corner_r)} {fmt(corner_r)} 0 0 1 {fmt(xR - corner_r)} {fmt(yB)} "
        f"H {fmt(latch_x0 + latch_neck_w)} "
        f"V {fmt(latch_y_shelf)} "
        f"H {fmt(latch_x0 + latch_neck_w + latch_hook_ext)} "
        f"V {fmt(latch_y_bot - latch_chamfer)} "
        f"L {fmt(latch_x0 + latch_neck_w + latch_hook_ext - latch_chamfer)} {fmt(latch_y_bot)} "
        f"H {fmt(latch_x0)} "
        f"V {fmt(key_top_y + latch_gap_r)} "
        f"A {fmt(latch_gap_r)} {fmt(latch_gap_r)} 0 0 0 {fmt(data_x1)} {fmt(key_top_y + latch_gap_r)} "
        f"V {fmt(pcie_yB)} "
        f"H {fmt(data_x0)} "
        f"V {fmt(key_top_y + key_r)} "
        f"A {fmt(key_r)} {fmt(key_r)} 0 0 0 {fmt(pwr_x1)} {fmt(key_top_y + key_r)} "
        f"V {fmt(pcie_yB)} "
        f"H {fmt(pcie_x0)} "
        f"V {fmt(yB)} "
        f"H {fmt(xL)} "
        f"V {fmt(yT + corner_r)} "
        f"A {fmt(corner_r)} {fmt(corner_r)} 0 0 1 {fmt(xL + corner_r)} {fmt(yT)} Z"
    )

    cutouts: list[str] = []
    for dx in fan_offsets:
        cutouts.extend(
            fan_cutout_subpaths(
                shroud_cx + dx,
                fan_cy,
                fan_r_outer,
                fan_r_hub,
                hub_gap=fan_hub_gap,
                n_blades=9,
                start_deg=-82.0,
            )
        )
    for i in range(pwr_pins):
        px = pcie_x0 + pin_pad_x + i * (pin_w + pin_gap)
        cutouts.append(rect_subpath(px, pin_y, pin_w, pin_h, rx=0.6 * s))
    for i in range(data_pins):
        px = data_x0 + pin_pad_x + i * (pin_w + pin_gap)
        cutouts.append(rect_subpath(px, pin_y, pin_w, pin_h, rx=0.6 * s))

    main_body_d = " ".join([outer] + cutouts)

    seam = 4.5 * s
    brk_t = 6.2 * s
    brk_xR = xL - seam
    brk_xL = brk_xR - brk_t
    tab_xL = brk_xL - 34.0 * s
    brk_yT = yT + 14.0 * s
    tab_t = 5.4 * s
    tab_r = 2.7 * s
    brk_yB = yB + 86.0 * s
    tongue_r = brk_t / 2.0

    io_bracket_d = (
        f"M {fmt(tab_xL + tab_r)} {fmt(brk_yT)} "
        f"H {fmt(brk_xR - tab_r)} "
        f"A {fmt(tab_r)} {fmt(tab_r)} 0 0 1 {fmt(brk_xR)} {fmt(brk_yT + tab_r)} "
        f"V {fmt(brk_yB - tongue_r)} "
        f"A {fmt(tongue_r)} {fmt(tongue_r)} 0 0 1 {fmt(brk_xL)} {fmt(brk_yB - tongue_r)} "
        f"V {fmt(brk_yT + tab_t)} "
        f"H {fmt(tab_xL + tab_r)} "
        f"A {fmt(tab_r)} {fmt(tab_r)} 0 0 1 {fmt(tab_xL)} {fmt(brk_yT + tab_r)} "
        f"A {fmt(tab_r)} {fmt(tab_r)} 0 0 1 {fmt(tab_xL + tab_r)} {fmt(brk_yT)} Z"
    )

    return main_body_d, io_bracket_d


def build_svg(
    *,
    bg: str | None,
    fg: str,
    accent: str,
    num_fans: int,
    text_transform: str,
    text_paths: str,
    shroud_top: float,
    shroud_h: float,
    title: str,
) -> str:
    main_d, brk_d = build_gpu_paths(
        num_fans=num_fans,
        center_x=750.0,
        shroud_top=shroud_top,
        shroud_h=shroud_h,
    )
    st_d = star_path(750.0, 152.0, 86.0, 86.0 * 0.402)
    bg_el = f'  <rect id="background" width="{fmt(W)}" height="{fmt(H)}" fill="{bg}"/>\n' if bg else ""

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(W)} {fmt(H)}" width="{int(W)}" height="{int(H)}" role="img" aria-label="{title}">
  <title>{title}</title>
{bg_el}  <g id="star" fill="{accent}">
    <path d="{st_d}"/>
  </g>
  <g id="gpu" fill="{fg}">
    <path id="gpu-shroud-and-pcie" fill-rule="evenodd" d="{main_d}"/>
    <path id="pcie-io-bracket" d="{brk_d}"/>
  </g>
  <g id="slogan" fill="{fg}" transform="{text_transform}">
{text_paths}
  </g>
</svg>
'''


def export_pdf_and_png(svg_path: Path, pdf_path: Path, png_path: Path, wrap_typ: Path) -> None:
    rel_svg = os.path.relpath(svg_path, wrap_typ.parent)
    subprocess.run(
        [
            "typst",
            "compile",
            "--root",
            str(BASE_DIR),
            "--input",
            f"src={rel_svg}",
            "--format",
            "pdf",
            str(wrap_typ),
            str(pdf_path),
        ],
        check=True,
    )
    subprocess.run(
        [
            "typst",
            "compile",
            "--root",
            str(BASE_DIR),
            "--input",
            f"src={rel_svg}",
            "--format",
            "png",
            "--ppi",
            "144",
            str(wrap_typ),
            str(png_path),
        ],
        check=True,
    )


def main() -> None:
    cond_tr, cond_paths = extract_text_svg_group(
        "COME AND TAKE IT",
        font_family="Nimbus Sans",
        font_size=148.0,
        weight="bold",
        stretch="87.5%",
        tracking="0.5pt",
        scale_x=0.80,
        center_x=750.0,
        baseline_y=886.0,
    )

    variants = [
        ("2-fan", 2, 282.0, 315.0),
        ("3-fan", 3, 288.0, 300.0),
    ]

    wrap_typ = BASE_DIR / "source" / "_wrap.typ"
    wrap_typ.write_text(
        '#set page(width: 1500pt, height: 1000pt, margin: 0pt, fill: none)\n'
        '#image(sys.inputs.at("src"), width: 1500pt, height: 1000pt)\n'
    )
    try:
        for folder, num_fans, shroud_top, shroud_h in variants:
            vdir = BASE_DIR / folder
            svg_dir = vdir / "svg"
            pdf_dir = vdir / "pdf"
            png_dir = vdir / "png"
            for d in (svg_dir, pdf_dir, png_dir):
                d.mkdir(parents=True, exist_ok=True)

            for name, bg, fg, acc in SCHEMES:
                svg_text = build_svg(
                    bg=bg,
                    fg=fg,
                    accent=acc,
                    num_fans=num_fans,
                    text_transform=cond_tr,
                    text_paths=cond_paths,
                    shroud_top=shroud_top,
                    shroud_h=shroud_h,
                    title=f"Come and Take It GPU Flag ({folder}, {name})",
                )
                sp = svg_dir / f"{name}.svg"
                sp.write_text(svg_text)
                export_pdf_and_png(
                    sp,
                    pdf_dir / f"{name}.pdf",
                    png_dir / f"{name}-3000x2000.png",
                    wrap_typ,
                )
    finally:
        if wrap_typ.exists():
            wrap_typ.unlink()

    print("Rebuilt 2-fan and 3-fan GPU flag sets (10 schemes x SVG/PDF/PNG each).")


if __name__ == "__main__":
    main()
