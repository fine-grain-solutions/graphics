#!/bin/sh
# Rebuild every color scheme as SVG, PDF and 3000x2000 PNG. Needs typst (https://typst.app).
# Each line: name background foreground star lines ("none" background = transparent).
set -e
cd "$(dirname "$0")"
mkdir -p ../svg ../pdf ../png
b() { n=$1; shift
  A="--input bg=$1 --input fg=$2 --input star=$3 --input line=$4"
  typst compile $A --format svg flag.typ ../svg/$n.svg
  typst compile $A --format pdf flag.typ ../pdf/$n.pdf
  typst compile $A --format png --ppi 144 flag.typ ../png/$n-3000x2000.png
}
b classic           "#FFFFFF" "#111111" "#111111" "#111111"
b inverted          "#0B0B0C" "#F2F2F0" "#F2F2F0" "#F2F2F0"
b fgs-dark          "#0B0B0C" "#E8E8E6" "#EC5C39" "#8C8C92"
b lone-star         "#FFFFFF" "#002868" "#BF0A30" "#002868"
b navy              "#002868" "#FFFFFF" "#BF0A30" "#FFFFFF"
b parchment         "#EDE3CC" "#1E1A14" "#1E1A14" "#1E1A14"
b gadsden-yellow    "#F5C518" "#111111" "#111111" "#111111"
b terminal          "#000000" "#33FF66" "#33FF66" "#1F9E40"
b transparent-black none      "#111111" "#111111" "#111111"
b transparent-white none      "#FFFFFF" "#FFFFFF" "#FFFFFF"
