#!/bin/bash
# Usage: sheets.sh <video.mp4> <outdir>
# 1 fps contact sheets (6x5, timestamped) + scene-change sheet + frame 0 full res.
set -e
v=$1; o=$2; mkdir -p $o
ts="drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='%{pts\:hms}':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6"
ffmpeg -v error -y -i $v -vf "fps=1,scale=384:216,$ts,tile=5x6" -q:v 3 $o/sheet_%02d.jpg
ffmpeg -v error -y -i $v -vf "select='gt(scene,0.25)',scale=384:216,$ts,tile=5x4" -vsync vfr -q:v 3 $o/scenes_%02d.jpg
ffmpeg -v error -y -i $v -vf "select='eq(n,0)'" -frames:v 1 $o/frame0.png
# hook: first 3 s at 4 fps
ffmpeg -v error -y -t 3 -i $v -vf "fps=4,scale=384:216,$ts,tile=4x3" -frames:v 1 -q:v 3 $o/hook.jpg
# ending: last 6 s at 2 fps
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $v)
ffmpeg -v error -y -ss $(echo "$d-6"|bc) -i $v -vf "fps=2,scale=384:216,tile=4x3" -frames:v 1 -q:v 3 $o/ending.jpg
