#!/bin/bash
# contact sheet: 12 frames evenly over clip, 4x3
f=$1; out=$2
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
fps=$(python3 -c "print(12/$d)")
ffmpeg -v error -y -i "$f" -vf "fps=$fps,scale=480:-1,tile=4x3:padding=4" -frames:v 1 "$out"
