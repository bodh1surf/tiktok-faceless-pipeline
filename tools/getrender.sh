#!/bin/bash
# Fetch what the render workflow made.  bash tools/getrender.sh <id> [folder]
set -e; R=repos/bodh1surf/tiktok-faceless-pipeline; D=${2:-.}; mkdir -p "$D"
gh api "$R/releases/tags/renders" -q ".assets[]|select(.name|test(\"^$1[.-]\"))|[.id,.name]|@tsv" | while read -r i n; do gh api -H "Accept: application/octet-stream" "$R/releases/assets/$i" > "$D/$n"; echo "$D/$n"; done
