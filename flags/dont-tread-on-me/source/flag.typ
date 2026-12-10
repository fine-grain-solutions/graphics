// "Dont tread on me" USB flag, 3:2. Colors via --input bg= fg= accent= ; transparent if bg=none.
// fg = snake and text, accent = the dot, square and arrowhead of the USB end.
#let I(k, d) = sys.inputs.at(k, default: d)
#let W = 1500pt
#let bg = if I("bg", "#F5C518") == "none" { none } else { rgb(I("bg", "#F5C518")) }
#let ink = rgb(I("fg", "#111111"))
#let acc = rgb(I("accent", I("fg", "#111111")))
#set page(width: 1500pt, height: 1000pt, margin: 0pt, fill: bg)
// smooth (Archimedean) spiral that ends at the bottom heading right,
// then sweeps up into the USB stem on the spiral's center line
#let tw = 18
#let cx = 490
#let cy = 420
#let r0 = 6
#let pitch = 60
#let turns = 2.75
#let n = 360
#let P = range(0, n + 1).map(i => {
  let th = i / n * turns * 2 * calc.pi
  let r = r0 + pitch * th / (2 * calc.pi)
  (cx + r * calc.cos(th * 1rad), cy - r * calc.sin(th * 1rad))
})
#let last = P.last()
#let re = calc.abs(last.at(1) - cy)
#let N = (cx + re + 105, cy)
#place(curve(stroke: (paint: ink, thickness: tw * 1pt, cap: "round", join: "round"),
  curve.move((P.at(0).at(0) * 1pt, P.at(0).at(1) * 1pt)),
  ..P.slice(1).map(p => curve.line((p.at(0) * 1pt, p.at(1) * 1pt))),
  curve.cubic(((last.at(0) + re * 0.85) * 1pt, last.at(1) * 1pt), ((N.at(0) - 85) * 1pt, N.at(1) * 1pt), (N.at(0) * 1pt, N.at(1) * 1pt))))
// head = the business end of the USB trident (no circle at the base)
// drawn in logo units (stem 16 wide) and scaled so the stem matches the track
#let sc = tw / 16
#let T(x, y) = ((N.at(0) + (x - 95) * sc) * 1pt, (N.at(1) + (y - 112) * sc) * 1pt)
#let st = (paint: ink, thickness: tw * 1pt, cap: "butt", join: "round")
// stem
#place(curve(stroke: st, curve.move(T(94, 112)), curve.line(T(414, 112))))
// upper branch to the dot
#place(curve(stroke: st, curve.move(T(118, 112)), curve.cubic(T(150, 112), T(178, 40), T(222, 40)), curve.line(T(272, 40))))
#place(dx: T(290, 40).at(0) - 24 * sc * 1pt, dy: T(290, 40).at(1) - 24 * sc * 1pt, circle(radius: 24 * sc * 1pt, fill: acc))
// lower branch to the square
#place(curve(stroke: st, curve.move(T(170, 112)), curve.cubic(T(210, 112), T(236, 186), T(282, 186)), curve.line(T(330, 186))))
#place(dx: T(326, 162).at(0), dy: T(326, 162).at(1), rect(width: 48 * sc * 1pt, height: 48 * sc * 1pt, fill: acc))
// arrowhead
#place(polygon(fill: acc, T(462, 112), T(408, 78), T(408, 146)))
#place(top + left, dx: 0pt, dy: 780pt, block(width: W, align(center, text(font: "Nimbus Sans", weight: "bold", size: 92pt, fill: ink, tracking: -1pt)[DONT TREAD ON ME])))
