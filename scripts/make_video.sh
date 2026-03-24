#!/bin/bash
# Quick TikTok video generator using ffmpeg only
# Usage: ./make_video.sh "Your text here" output.mp4

TEXT="$1"
OUTPUT="${2:-video.mp4}"
DURATION=8

echo "[1/2] Generating video with text..."

ffmpeg -f lavfi -i color=c=black:s=1080x1920:d=$DURATION \
  -vf "drawtext=text='$TEXT':fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:fontsize=80:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2:line_spacing=15:borderw=2:bordercolor=black:box=1:boxcolor=black@0.8:wrap=word" \
  -pix_fmt yuv420p -c:v libx264 -preset veryfast "$OUTPUT" -y 2>/dev/null

if [ $? -eq 0 ]; then
  echo "[2/2] Done! Video saved: $OUTPUT"
  ls -lh "$OUTPUT"
else
  echo "Error creating video"
  exit 1
fi
