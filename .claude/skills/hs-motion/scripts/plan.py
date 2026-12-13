#!/usr/bin/env python3
"""timeline.json (voice timing) + shots.json (director) -> plan.json (frames per shot + lip-sync cues).

usage: plan.py EP_DIR OUT_DIR
  EP_DIR/shots.json   written by the hs-director agent
  OUT_DIR/timeline.json + OUT_DIR/audio.wav   from story-video build_audio.py (voice-only pass)
Shot timing: each shot starts at the start of its first beat and runs until the next shot starts
(the last shot runs to the end of the timeline), so shots tile the audio with no gaps.
"""
import json, os, subprocess, sys, tempfile

FPS = 30
RHUBARB = os.path.expanduser("~/cosmic-run/vendor/rhubarb/Rhubarb-Lip-Sync-1.14.0-macOS/rhubarb")

def main(ep, out):
    tl = json.load(open(os.path.join(out, "timeline.json")))
    sj = json.load(open(os.path.join(ep, "shots.json")))
    beats, shots = tl["beats"], sj["shots"]
    starts = [0.0 if i == 0 else beats[s["beats"][0]]["start"] for i, s in enumerate(shots)]
    ends = starts[1:] + [tl["duration"]]
    speakers = sj.get("speakers", {})
    audio = os.path.join(out, "audio.wav")
    tmp = tempfile.mkdtemp(prefix="hsm-")
    for i, s in enumerate(shots):
        s["start"], s["end"] = round(starts[i], 3), round(ends[i], 3)
        s["frames"] = max(2, round((ends[i] - starts[i]) * FPS))
        s["lines"] = [l for l in s.get("lines", []) if "cues" in l]   # keep hand-made cues
        for bi in range(len(beats)):
            b = beats[bi]
            if not (s["start"] - 0.01 <= b["voiceStart"] < s["end"]): continue
            who = speakers.get(b.get("speaker"))
            if not who or who not in {c["who"] for c in s.get("cast", [])}: continue
            wav, txt, js = (os.path.join(tmp, f"b{bi}.{e}") for e in ("wav", "txt", "json"))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(b["voiceStart"]), "-t",
                            str(b["voiceEnd"] - b["voiceStart"] + 0.15), "-i", audio, "-ac", "1", "-ar", "16000", wav], check=True)
            open(txt, "w").write(b["text"])
            subprocess.run([RHUBARB, "-q", "-f", "json", "-d", txt, wav, "-o", js], check=True)
            cues = json.load(open(js))["mouthCues"]
            s["lines"].append({"who": who, "t": round(b["voiceStart"] - s["start"], 3), "cues": cues, "beat": bi})
    warn = check_framing(shots)
    plan = {"res": sj.get("res", [1080, 1920]), "cast": sj["cast"], "shots": shots}
    json.dump(plan, open(os.path.join(out, "plan.json"), "w"), indent=1)
    for s in shots:
        print(f'{s["id"]}: {s["start"]:6.2f}-{s["end"]:6.2f}s {s["frames"]:4d}f  lines={len(s["lines"])}  set={s.get("set")}')

def check_framing(shots):
    """Warn when a character is cut by the 9:16 frame or the camera sits inside someone.
    Visible width at depth d with lens L (36 mm sensor on the long side) = d * 20.25 / L."""
    import math
    out = []
    for s in shots:
        cam = s["cam"]
        for key, look in (("from", "look"), ("to", "look_to")):
            f = cam.get(key, cam["from"]); l = cam.get(look, cam.get("look", [0, 0, 1.5]))
            fw = [l[i] - f[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in fw)) or 1; fw = [v / n for v in fw]
            rt = [fw[1], -fw[0], 0]; rn = math.hypot(rt[0], rt[1]) or 1; rt = [rt[0] / rn, rt[1] / rn, 0]
            for c in s.get("cast", []):
                p = [c.get("pos", [0, 0])[0], c.get("pos", [0, 0])[1], 1.3]
                d = [p[i] - f[i] for i in range(3)]
                depth = sum(d[i] * fw[i] for i in range(3)); lat = d[0] * rt[0] + d[1] * rt[1]
                half = depth * 10.125 / cam.get("lens", 50)
                if depth < 0.9: out.append(f'{s["id"]} cam.{key}: camera {depth:.2f} m from {c["who"]} (inside/too close)')
                elif abs(lat) > 0.15 and abs(lat) + 0.3 > half and depth > 1.3:
                    out.append(f'{s["id"]} cam.{key}: {c["who"]} cut by the frame (offset {lat:+.2f} m, half width {half:.2f} m)')
    for w in out: print("FRAMING", w)
    return out

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
