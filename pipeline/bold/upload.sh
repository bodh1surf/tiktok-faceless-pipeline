#!/bin/bash
# Usage: pipeline/motiv/upload.sh <video_dir> <dest.mp4>   -> <10 MB 1080p60 Studio copy, voice -15 LUFS / TP <= -3 dB after AAC (13 Dec fix: old chain let m08 hit 0.0 dBTP)
# VOL=<dB> overrides the 1.6 dB make-up gain when a voice lands outside -15 +-0.5 LUFS (m14: 2.2).
# MB=30 makes a bigger, un-denoised copy (test T7: is the 10 MB copy too soft?). Default stays under 10 MB.
set -e
MB=${MB:-9.4}; VF="-vf hqdn3d=2:2:3:3"; python3 -c "import sys;sys.exit(not $MB>12)" && VF=""
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1/out.mp4"); KB=$(python3 -c "print(int($MB*8*1024/$DUR-160))")
ffmpeg -y -v error -i "$1/out.mp4" $VF -c:v libx264 -preset slow -b:v ${KB}k -maxrate $((KB*2))k -bufsize $((KB*2))k -pix_fmt yuv420p -r 60 \
  -af loudnorm=I=-15:TP=-1:LRA=11,aresample=192000,volume=${VOL:-$(python3 -c "import json,sys;print(json.load(open('$1/script.json')).get('vol',1.6))")}dB,alimiter=limit=${LIM:-0.66}:level=false:attack=5:release=50,aresample=48000,alimiter=limit=${LIM:-0.66}:level=false:attack=5:release=50 -c:a aac -b:a 160k -movflags +faststart "$2"
