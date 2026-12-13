#!/usr/bin/env python3
"""Fit every shot clip to its exact length, then write EP/episode_motion.json for story-video.

usage: compose.py EP_DIR OUT
For each shot: OUT/shots/<id>_styled.mp4 if present, else <id>_raw.mp4 -> OUT/shots/<id>.mp4 with exactly
plan frames (speed change when within 12 %, otherwise trim / hold the last frame).
episode_motion.json = episode.json + "clips" {shot id: clip} + every beat's scene set to the shot that covers it.
Then run: make_video.sh EP/episode_motion.json OUT   (captions, logo, loop, CTA, music, loudness as before)
"""
import json, os, subprocess, sys

FPS = 30
ep, out = sys.argv[1], sys.argv[2]
plan = json.load(open(os.path.join(out, "plan.json")))
tl = json.load(open(os.path.join(out, "timeline.json")))
clips = {}
for s in plan["shots"]:
    d = os.path.join(out, "shots"); src = os.path.join(d, f'{s["id"]}_styled.mp4')
    if not os.path.exists(src): src = os.path.join(d, f'{s["id"]}_raw.mp4')
    if not os.path.exists(src): print("MISSING", s["id"]); continue
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    want = s["frames"] / FPS; ratio = want / dur
    vf = f"setpts={ratio:.5f}*PTS," if abs(1 - ratio) <= 0.12 else ""
    vf += f"fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,tpad=stop_mode=clone:stop_duration=3"
    dst = os.path.join(d, f'{s["id"]}.mp4')
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", vf, "-frames:v", str(s["frames"]),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", dst], check=True)
    clips[s["id"]] = os.path.abspath(dst)
    print(f'{s["id"]}: {os.path.basename(src)} {dur:.2f}s -> {want:.2f}s' + (" (speed)" if vf.startswith("setpts") else " (trim/hold)"))

story = json.load(open(os.path.join(ep, "episode.json")))
story.pop("images", None)
story["clips"] = clips
for i, b in enumerate(story["beats"]):
    t = tl["beats"][i]["start"]
    cover = [s for s in plan["shots"] if s["start"] - 0.01 <= t < s["end"]]
    if cover: b["scene"] = cover[0]["id"]
    b.pop("move", None)
json.dump(story, open(os.path.join(ep, "episode_motion.json"), "w"), indent=1)
print("wrote", os.path.join(ep, "episode_motion.json"))
