// "Come and take it" neural-network flag, 3:2. Colors via --input bg= fg= star= line= ; transparent if bg=none.
#let I(k, d) = sys.inputs.at(k, default: d)
#let bg = if I("bg", "#FFFFFF") == "none" { none } else { rgb(I("bg", "#FFFFFF")) }
#let fg = rgb(I("fg", "#111111"))
#let st = rgb(I("star", I("fg", "#111111")))
#let ln = rgb(I("line", I("fg", "#111111")))
#set page(width: 1500pt, height: 1000pt, margin: 0pt, fill: bg)
#let dx = 168pt
#let dy = 12pt
#let P(x, y) = (x * 1pt + dx, y * 1pt + dy)
#let ins = ((380, 428), (380, 540))
#let hid = ((582, 305), (582, 393), (582, 485), (582, 573), (582, 663))
#let out = (785, 485)
#let w = 1.6pt
// edges
#for a in ins { for h in hid { place(line(start: P(..a), end: P(..h), stroke: w + ln)) } }
#for h in hid { place(line(start: P(..h), end: P(..out), stroke: w + ln)) }
// nodes
#let node(c) = place(dx: c.at(0) * 1pt + dx - 24pt, dy: c.at(1) * 1pt + dy - 24pt, circle(radius: 24pt, fill: fg))
#for c in ins + hid { node(c) }
#node(out)
// arrows
#let arrow(x0, x1, y) = {
  place(line(start: P(x0, y), end: P(x1 - 14, y), stroke: 2.4pt + fg))
  place(polygon(fill: fg, P(x1, y), P(x1 - 20, y - 7), P(x1 - 20, y + 7)))
}
#arrow(278, 338, 428)
#arrow(278, 338, 540)
#arrow(825, 885, 485)
// star
#let cx = 582
#let cy = 170
#let R = 82
#let r = 33
#place(polygon(fill: st, ..range(10).map(i => {
  let a = -90deg + i * 36deg
  let rr = if calc.even(i) { R } else { r }
  P(cx + rr * calc.cos(a), cy + rr * calc.sin(a))
})))
// text
#place(top + left, dx: 0pt, dy: 762pt, block(width: 1500pt, align(center, text(font: "Nimbus Sans", size: 92pt, fill: fg, tracking: -1pt)[COME AND TAKE IT])))
