#!/bin/bash
# Usage: pipeline/v2/render_upload.sh <scene-dir-id> <dest.mp4>
# Cloud render at 1080p60 (VM_SCALE=1), then a <10 MB upload copy for TikTok Studio (hqdn3d + single-pass x264).
set -e
cd "$(dirname "$0")"
ID=$1; DEST=$2
VM_SCALE=1 VM_PRESET=medium python3 engine.py "$ID"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$ID/out.mp4")
KB=$(python3 -c "print(int(9.4*8*1024/$DUR-128))")
ffmpeg -y -v error -i "$ID/out.mp4" -vf hqdn3d=2:2:3:3 -c:v libx264 -preset slow -b:v ${KB}k -maxrate $((KB*2))k -bufsize $((KB*2))k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "../../$DEST"
ls -la "../../$DEST"
