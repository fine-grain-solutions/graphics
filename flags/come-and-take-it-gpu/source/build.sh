#!/bin/sh
# Rebuild every color scheme (2-fan and 3-fan) as SVG, PDF and 3000x2000 PNG.
# Needs python3 and typst (https://typst.app).
set -e
cd "$(dirname "$0")"
python3 build.py
