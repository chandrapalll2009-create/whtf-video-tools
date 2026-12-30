#!/usr/bin/env python3
"""Check a short video before posting: duration, resolution, fps, audio match.
Uses ffprobe (part of FFmpeg). No dependencies beyond the standard library.
"""
import json, subprocess, sys

def probe(path):
    out = subprocess.check_output([
        "ffprobe","-v","error","-show_entries",
        "format=duration:stream=codec_type,width,height,r_frame_rate,duration",
        "-of","json",path])
    return json.loads(out)

def main():
    if len(sys.argv) != 2:
        print("usage: video_qa.py <video>"); return 2
    data = probe(sys.argv[1])
    dur = float(data["format"]["duration"])
    video = next((s for s in data["streams"] if s["codec_type"]=="video"), None)
    audio = next((s for s in data["streams"] if s["codec_type"]=="audio"), None)
    print(f"duration: {dur:.2f}s")
    if video: print(f"video: {video.get('width')}x{video.get('height')} fps={video.get('r_frame_rate')}")
    if not audio:
        print("FAIL: no audio stream"); return 1
    adur = float(audio.get("duration", dur))
    print(f"audio: {adur:.2f}s")
    if abs(adur-dur) > 0.5:
        print("FAIL: audio/video duration mismatch"); return 1
    print("PASS"); return 0

if __name__ == "__main__":
    raise SystemExit(main())
