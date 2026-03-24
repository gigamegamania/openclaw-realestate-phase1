#!/usr/bin/env python3
"""Generate TikTok video from text using ffmpeg."""

import subprocess
import sys
import json
from pathlib import Path

def create_video(text, output_path, duration=8):
    """Create a vertical video (1080x1920) with text centered."""
    
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    cmd = [
        "ffmpeg",
        "-f", "lavfi",
        "-i", f"color=c=black:s=1080x1920:d={duration}",
        "-vf", f"drawtext=text={json.dumps(text)}:fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:fontsize=65:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2:line_spacing=15",
        "-pix_fmt", "yuv420p",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-r", "30",
        str(output_path),
        "-y"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        size_mb = output_path.stat().st_size / 1024 / 1024
        print(f"✓ Video created: {output_path} ({size_mb:.1f}MB)")
        return str(output_path)
    else:
        print(f"✗ Error: {result.stderr[-200:]}")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: gen_video.py '<text>' [output.mp4] [duration]")
        sys.exit(1)
    
    text = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else "video.mp4"
    duration = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    
    create_video(text, output, duration)
