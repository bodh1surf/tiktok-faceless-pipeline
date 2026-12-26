#!/bin/bash
# Usage: pipeline/bold/upload.sh <video_dir> <dest.mp4>   -> <10 MB 1080p60 Studio copy, voice -15 LUFS / TP <= -3 dB after AAC
# The sound is made first and measured; the make-up gain is corrected until it lands within 0.2 of -15 LUFS (26 Dec: m97 and m89 kept missing by 0.1).
# VOL=<dB> or "vol" in script.json sets the first guess. MB=30 makes a bigger, un-denoised copy (test T7). Default stays under 10 MB.
set -e
MB=${MB:-9.3}; VF="-vf hqdn3d=2:2:3:3"; python3 -c "import sys;sys.exit(not $MB>12)" && VF=""
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1/out.mp4"); KB=$(python3 -c "print(int($MB*8*1024/$DUR-160))")
V=${VOL:-$(python3 -c "import json;print(json.load(open('$1/script.json')).get('vol',2.0))")}; L=${LIM:-0.66}; A=$(mktemp --suffix=.m4a)
for try in 1 2 3 4 5 6 7; do
  ffmpeg -y -v error -i "$1/out.mp4" -vn -af "loudnorm=I=-15:TP=-1:LRA=11,aresample=192000,volume=${V}dB,alimiter=limit=$L:level=false:attack=5:release=50,aresample=48000,alimiter=limit=$L:level=false:attack=5:release=50" -c:a aac -b:a 160k "$A"
  I=$(ffmpeg -nostats -i "$A" -af ebur128 -f null - 2>&1 | grep -oE "I: +-?[0-9.]+" | tail -1 | grep -oE "\-?[0-9.]+$")
  P=$(ffmpeg -nostats -i "$A" -af ebur128=peak=true -f null - 2>&1 | grep -oE "Peak: +-?[0-9.]+" | tail -1 | grep -oE "\-?[0-9.]+$"); echo "sound pass $try: gain $V dB, limit $L -> $I LUFS, peak $P dB"
  # AAC can push a sharp letter over the limiter (m193 came out at -0.7 dB): lower the limiter and try again.
  if python3 -c "import sys;sys.exit(not $P>-1.3)"; then L=$(python3 -c "print(round($L*10**((-1.8-($P))/20),3))"); continue; fi
  python3 -c "import sys;sys.exit(not abs($I+15)<=.2)" && break
  V=$(python3 -c "print(round($V+1.4*(-15-($I)),2))")
done
for try in 1 2 3; do      # detailed pictures can overshoot: shrink until it is under 9.95 MB
  ffmpeg -y -v error -i "$1/out.mp4" -i "$A" -map 0:v -map 1:a $VF -c:v libx264 -preset slow -b:v ${KB}k -maxrate $((KB*2))k -bufsize $((KB*2))k -pix_fmt yuv420p -r 60 -c:a copy -movflags +faststart "$2"
  SZ=$(stat -c %s "$2"); echo "picture pass $try: ${KB}k -> $SZ bytes"; python3 -c "import sys;sys.exit(not $SZ<=$MB*1048576*1.01)" && break
  KB=$(python3 -c "print(int($KB*$MB*1048576*.985/$SZ))")
done; rm -f "$A"
