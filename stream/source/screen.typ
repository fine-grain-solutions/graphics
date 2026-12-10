#set page(width: 1920pt, height: 1080pt, margin: 0pt, fill: rgb("#0B0B0C"))
#set text(font: "Paper Mono", fill: rgb("#E8E8E6"))
// faint grid
#place(top + left, for i in range(0, 25) {
  place(dx: i * 80pt, line(start: (0pt, 0pt), end: (0pt, 1080pt), stroke: 0.6pt + rgb("#161618")))
})
#place(top + left, for j in range(0, 14) {
  place(dy: j * 80pt, line(start: (0pt, 0pt), end: (1920pt, 0pt), stroke: 0.6pt + rgb("#161618")))
})
#place(center + horizon, dy: -150pt, image("lockup.svg", width: 1200pt))
#place(center + horizon, dy: 95pt, text(size: 28pt, fill: rgb("#EC5C39"), tracking: 8pt, weight: "medium")[● #sys.inputs.at("label", default: "STREAM")])
#place(center + horizon, dy: 185pt, text(size: 104pt, weight: "semibold", tracking: 12pt)[#sys.inputs.at("headline", default: "STARTING SOON")])
#place(center + horizon, dy: 310pt, image("divider.svg", width: 1200pt))
#place(bottom + center, dy: -56pt, text(size: 26pt, fill: rgb("#8C8C92"), tracking: 4pt)[finegrain.solutions])
