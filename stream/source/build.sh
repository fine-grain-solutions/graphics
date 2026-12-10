#!/bin/sh
# Rebuild the 1920x1080 stream screens. Needs typst (https://typst.app) and the
# Paper Mono font (https://github.com/paper-design/paper-mono, SIL OFL 1.1).
# Pass the folder with the Paper Mono font files as the first argument if it isn't installed.
set -e
cd "$(dirname "$0")"
F=${1:+--font-path $1}
s() { typst compile $F --input label="$2" --input headline="$3" --format png --ppi 72 screen.typ ../$1-1920x1080.png; }
s starting-soon "STREAM"       "STARTING SOON"
s be-right-back "PAUSED"       "BE RIGHT BACK"
s stream-ending "STREAM ENDED" "THANKS FOR WATCHING"
