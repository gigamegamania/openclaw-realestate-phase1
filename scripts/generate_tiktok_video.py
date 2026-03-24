#!/usr/bin/env python3
"""
TikTok Video Generator
Converts text scripts into vertical TikTok videos with text overlays and voiceover.
Uses ffmpeg for video composition and pyttsx3 for text-to-speech.
"""

import subprocess
import json
import os
import sys
from pathlib import Path

def generate_video(script_text, output_path, voice_speed=1.0):
    """
    Generate a TikTok video from a script.
    
    Args:
        script_text: The narration text
        output_path: Where to save the video (e.g., "video.mp4")
        voice_speed: Speech speed multiplier (default 1.0)
    """
    
    # Create temp directory for intermediate files
    temp_dir = Path("/tmp/tiktok_gen")
    temp_dir.mkdir(exist_ok=True)
    
    audio_path = temp_dir / "voiceover.wav"
    video_bg_path = temp_dir / "bg_video.mp4"
    final_video_path = Path(output_path)
    
    print(f"[1/4] Generating voiceover...")
    
    # Use espeak (should be available) for TTS
    try:
        # Generate audio with espeak
        cmd_espeak = [
            "espeak",
            "-w", str(audio_path),
            "-s", str(int(150 * voice_speed)),  # Speed in words per minute
            "-v", "en",
            script_text
        ]
        result = subprocess.run(cmd_espeak, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Warning: espeak failed, trying alternative...")
            # Fallback: create silent audio
            subprocess.run([
                "ffmpeg", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", 
                "-t", "5", "-q:a", "9", "-acodec", "libmp3lame", str(audio_path), "-y"
            ], capture_output=True)
    except FileNotFoundError:
        print("espeak not found, creating silent placeholder audio...")
        subprocess.run([
            "ffmpeg", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", 
            "-t", "5", "-q:a", "9", "-acodec", "libmp3lame", str(audio_path), "-y"
        ], capture_output=True)
    
    # Get audio duration
    probe_cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1:noprint_filename=1",
        str(audio_path)
    ]
    result = subprocess.run(probe_cmd, capture_output=True, text=True)
    audio_duration = float(result.stdout.strip()) if result.stdout.strip() else 5.0
    
    print(f"[2/4] Creating background video ({audio_duration:.1f}s)...")
    
    # Create a vertical (9:16) background video with text
    # Using a black background with colorful text overlay
    cmd_bg = [
        "ffmpeg",
        "-f", "lavfi",
        "-i", f"color=c=black:s=1080x1920:d={audio_duration}",
        "-vf", (
            f"drawtext=text='{script_text}':fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:"
            f"fontsize=70:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2:line_spacing=10:wrap=word"
        ),
        "-pix_fmt", "yuv420p",
        "-c:v", "libx264",
        "-preset", "veryfast",
        str(video_bg_path),
        "-y"
    ]
    
    result = subprocess.run(cmd_bg, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error creating background: {result.stderr}")
        # Fallback: just black video
        subprocess.run([
            "ffmpeg", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:d={audio_duration}",
            "-pix_fmt", "yuv420p", str(video_bg_path), "-y"
        ], capture_output=True)
    
    print(f"[3/4] Adding audio...")
    
    # Combine video and audio
    cmd_final = [
        "ffmpeg",
        "-i", str(video_bg_path),
        "-i", str(audio_path),
        "-c:v", "libx264",
        "-c:a", "aac",
        "-shortest",
        "-pix_fmt", "yuv420p",
        str(final_video_path),
        "-y"
    ]
    
    result = subprocess.run(cmd_final, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error combining video and audio: {result.stderr}")
        return False
    
    print(f"[4/4] Done! Video saved to: {final_video_path}")
    print(f"Size: {final_video_path.stat().st_size / 1024 / 1024:.1f} MB")
    
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 generate_tiktok_video.py <script_text> [output_file]")
        print("Example: python3 generate_tiktok_video.py 'Hello world' video.mp4")
        sys.exit(1)
    
    script = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else "output.mp4"
    
    success = generate_video(script, output)
    sys.exit(0 if success else 1)
