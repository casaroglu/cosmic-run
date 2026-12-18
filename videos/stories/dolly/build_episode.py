"""Build one Dolly episode from its 3 Veo clips, cutting out still moments.

Usage:  tools/venv-ace/bin/python videos/stories/dolly/build_episode.py 02
Clips:  dolly/<id>-<slug>/clips/s1.mp4 s2.mp4 s3.mp4   (ep01 uses c1_veo.mp4 ...)
Output: dolly/<id>-<slug>/render/dolly<id>.mp4

Still-trim: per-frame motion is measured on a small grey copy; any run of
near-still frames longer than KEEP_STILL is shortened to KEEP_STILL, so the
Veo pauses (start-of-clip freeze, held poses) don't drag.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
STILL_THRESH = 1.0   # mean abs pixel diff (0-255), 90x160 grey, 10 fps, 3-sample smoothed
AFPS = 10            # analysis rate
KEEP_STILL = 0.6     # seconds of stillness we keep from any still run
MAX_SHOT = 7.0       # hard cap per shot after trimming
LAST_SHOT_MAX = 8.0


def motion_profile(path):
    w, h = 90, 160
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-vf",
                          f"fps={AFPS},scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    diff = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    diff = np.concatenate([[diff[0] if len(diff) else 0], diff])
    return np.convolve(diff, np.ones(3) / 3, mode="same")


def keep_ranges(motion, cap):
    """Return [(start_s, end_s)] to keep, shortening still runs."""
    still = motion < STILL_THRESH
    ranges, i, n = [], 0, len(motion)
    keep_f = int(KEEP_STILL * AFPS)
    while i < n:
        j = i
        while j < n and still[j] == still[i]:
            j += 1
        if still[i] and (j - i) > keep_f:
            # keep the last bit of the still run (lands into the next motion)
            ranges.append((j - keep_f, j))
        else:
            ranges.append((i, j))
        i = j
    # merge adjacent, convert to seconds, apply cap
    merged = []
    for a, b in ranges:
        if merged and merged[-1][1] == a:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    out, total = [], 0.0
    for a, b in merged:
        s, e = a / AFPS, b / AFPS
        if total + (e - s) > cap:
            e = s + (cap - total)
        if e - s > 0.05:
            out.append((s, e))
            total += e - s
        if total >= cap:
            break
    return out, total


def text_png(text, cy, size, path, box=False):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lines = text.split("\n")
    maxw = W - 110 - (68 if box else 0)
    while True:  # shrink until the widest line fits
        f = ImageFont.truetype(FONT, size, index=1)
        if max(d.textlength(l, font=f) for l in lines) <= maxw or size <= 36:
            break
        size -= 2
    lh = size * 1.18
    y0 = cy - lh * len(lines) / 2
    if box:  # phone-notification style bubble
        wmax = max(d.textlength(l, font=f) for l in lines)
        pad = 34
        d.rounded_rectangle(((W - wmax) / 2 - pad, y0 - pad * 0.7,
                             (W + wmax) / 2 + pad, y0 + lh * len(lines) + pad * 0.5),
                            radius=36, fill=(245, 245, 250, 235))
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=f)
        if box:
            d.text(((W - w) / 2, y0 + i * lh), ln, font=f, fill=(20, 20, 25))
        else:
            d.text(((W - w) / 2, y0 + i * lh), ln, font=f, fill="white",
                   stroke_width=max(3, size // 14), stroke_fill="black")
    im.save(path)


def main(ep_id, variant="youtube"):
    data = json.load(open(os.path.join(ROOT, "episodes.json")))
    ep = next(e for e in data["episodes"] if e["id"] == ep_id)
    d = os.path.join(ROOT, ep.get("dir", f"{ep['id']}-{ep['slug']}"))
    clips = []
    for n in (1, 2, 3):
        p = os.path.join(d, "clips", f"s{n}.mp4")
        if not os.path.exists(p):
            p = os.path.join(d, "clips", f"c{n}_veo.mp4")
        clips.append(p)
    out_dir = os.path.join(d, "render")
    tmp = os.path.join(out_dir, "tmp")
    os.makedirs(tmp, exist_ok=True)

    # per shot keep-ranges
    shot_ranges, shot_len = [], []
    for k, p in enumerate(clips):
        cap = LAST_SHOT_MAX if k == 2 else MAX_SHOT
        if ep.get("shot_caps"):
            cap = ep["shot_caps"][k]
        if ep.get("shot_trim") and ep["shot_trim"][k]:  # dialogue clips: fixed [a, b], no still-trim (it would cut speech)
            a, b = ep["shot_trim"][k]
            r, tot = [(a, b)], b - a
        else:
            r, tot = keep_ranges(motion_profile(p), cap)
        shot_ranges.append(r)
        shot_len.append(tot / ep["shots"][k].get("speed", 1.0) if ep.get("shots") else tot)
    starts = np.cumsum([0] + shot_len[:-1])
    total = sum(shot_len)

    # captions
    text_png(ep["caption"], ep.get("caption_y", 330), 80 if ep["caption"].count("\n") < 2 else 70,
             os.path.join(tmp, "cap.png"))
    voices = []
    overlays = [("cap.png", 0, total - 0.3)]
    if ep.get("caption_gap"):  # [shot, t0, t1]: hide the top caption, e.g. over a real app screen
        gs, g0, g1 = ep["caption_gap"]
        overlays = [("cap.png", 0, starts[gs] + g0)]
        g_end = starts[gs] + (g1 if g1 >= 0 else shot_len[gs])
        if g_end < total - 0.3:
            text_png(ep["caption"], ep.get("caption_y", 330), 80 if ep["caption"].count("\n") < 2 else 70, os.path.join(tmp, "cap2.png"))
            overlays.append(("cap2.png", g_end, total - 0.3))
    if ep.get("end_caption"):
        text_png(ep["end_caption"], 1380, 72, os.path.join(tmp, "end.png"))
        overlays.append(("end.png", starts[2] + min(1.2, shot_len[2] * 0.3), total - 0.3))
    # beats: timed text (+ optional voice) inside a shot; t<0 counts from the shot's end
    for b_i, bt in enumerate(ep.get("beats", [])):
        s_ = bt["shot"]
        t0 = starts[s_] + (bt["t"] if bt["t"] >= 0 else shot_len[s_] + bt["t"])
        t1 = total - 0.3 if s_ == 2 else starts[s_] + shot_len[s_]
        if bt.get("text"):
            name = f"beat{b_i}.png"
            text_png(bt["text"], int(H * bt.get("y", 0.72)), bt.get("size", 72), os.path.join(tmp, name))
            overlays.append((name, t0, t1))
        if bt.get("voice"):
            voices.append((os.path.join(d, bt["voice"]), t0 + bt.get("voice_delay", 0.0)))
    if ep.get("end_voice"):  # spoken with the end caption
        voices.append((os.path.join(d, ep["end_voice"]), next(o for o in overlays if o[0] == "end.png")[1] + 0.1))
    for u, item in enumerate(ep.get("ui", [])):
        name = f"ui{u}.png"
        text_png(item["text"], int(H * item["y"]), 54, os.path.join(tmp, name), box=True)
        s = item["shot"]
        u0 = starts[s] + item.get("t", 0.3)
        u1 = starts[s] + item["t_end"] if "t_end" in item else starts[s] + shot_len[s]
        overlays.append((name, u0, min(u1, total - 0.3)))
        if item.get("voice"):  # spoken line, e.g. the phone assistant
            voices.append((os.path.join(d, item["voice"]), starts[s] + 0.3 + item.get("voice_delay", 0.2)))

    if ep.get("end_logo"):  # {"icon": path, "name": "Wearwell", "secs": 5}: app icon + name, screen centre
        lg = ep["end_logo"]
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ic = Image.open(os.path.expanduser(lg["icon"])).convert("RGBA").resize((360, 360), Image.LANCZOS)
        m = Image.new("L", ic.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, 359, 359), radius=80, fill=255)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle(((W - 360) // 2 - 6, 690 - 6, (W + 360) // 2 + 6, 1050 + 6),
                                              radius=86, fill=(255, 255, 255, 230))
        im.alpha_composite(sh)
        im.paste(ic, ((W - 360) // 2, 690), m)
        d_ = ImageDraw.Draw(im)
        f = ImageFont.truetype(FONT, 92, index=1)
        tw = d_.textlength(lg.get("name", ""), font=f)
        d_.text(((W - tw) / 2, 1080), lg.get("name", ""), font=f, fill="white", stroke_width=6, stroke_fill="black")
        im.save(os.path.join(tmp, "logo.png"))
        overlays.append(("logo.png", max(0, total - lg.get("secs", 5)), total))

    args = ["ffmpeg", "-loglevel", "error", "-y"]
    for p in clips:
        args += ["-i", p]
    for name, _, _ in overlays:
        args += ["-i", os.path.join(tmp, name)]
    for vp, _ in voices:
        args += ["-i", vp]
    music = ep.get("music") if variant == "youtube" else None
    if music:
        args += ["-i", os.path.join(d, music["youtube"])]
    fc, labels = "", []
    seg = 0
    for k, rngs in enumerate(shot_ranges):
        sh = ep["shots"][k] if ep.get("shots") else {}
        sp = sh.get("speed", 1.0)
        for a, b in rngs:
            dur = (b - a) / sp
            afx = (f"atempo={sp}," if sp != 1.0 else "") + ("volume=0," if sh.get("mute") else "")
            fc += (f"[{k}:v]trim={a:.3f}:{b:.3f},setpts=(PTS-STARTPTS)/{sp},"
                   f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                   f"fps={FPS},setsar=1[v{seg}];"
                   f"[{k}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,{afx}aresample=44100,"
                   f"aformat=channel_layouts=stereo,afade=t=in:d=0.02,"
                   f"afade=t=out:st={max(0, dur - 0.02):.3f}:d=0.02[a{seg}];")
            labels.append(f"[v{seg}][a{seg}]")
            seg += 1
    fc += "".join(labels) + f"concat=n={seg}:v=1:a=1[cv][ca];"
    last = "cv"
    for i, (name, t0, t1) in enumerate(overlays):
        nxt = f"o{i}"
        fc += f"[{last}][{3 + i}:v]overlay=0:0:enable='between(t,{t0:.2f},{t1:.2f})'[{nxt}];"
        last = nxt
    if voices:
        vi0 = 3 + len(overlays)
        duck = "+".join(f"between(t,{t:.2f},{t + 3.6:.2f})" for _, t in voices)
        fc += f"[ca]volume=0.35:enable='{duck}'[cad];"
        mix = "[cad]"
        for j, (_, t) in enumerate(voices):
            ms = int(t * 1000)
            fc += f"[{vi0 + j}:a]aformat=channel_layouts=stereo,aresample=44100,volume=2.2,adelay={ms}|{ms}[vo{j}];"
            mix += f"[vo{j}]"
        fc += f"{mix}amix=inputs={1 + len(voices)}:normalize=0:duration=first[ca];"
    if music:
        mi = 3 + len(overlays) + len(voices)
        ms_, mt0 = music["shot"], starts[music["shot"]]
        mdur = shot_len[ms_]
        fc += (f"[{mi}:a]aformat=channel_layouts=stereo,aresample=44100,atrim=0:{mdur:.3f},"
               f"afade=t=in:d=0.05,afade=t=out:st={mdur - 0.03:.3f}:d=0.03,volume={music.get('volume', 0.5)},"
               f"adelay={int(mt0 * 1000)}|{int(mt0 * 1000)}[mus];")
        fc += "[ca][mus]amix=inputs=2:normalize=0:duration=first[ca];"
    fc += f"[ca]loudnorm=I=-14:TP=-1.5,afade=t=out:st={total - 0.4:.2f}:d=0.4[aout]"
    suffix = "_tiktok" if variant == "tiktok" else ""
    out = os.path.join(out_dir, f"dolly{ep_id}{suffix}.mp4")
    args += ["-filter_complex", fc, "-map", f"[{last}]", "-map", "[aout]",
             "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    print(f"ep{ep_id}: {total:.1f}s  shots={['%.1f' % s for s in shot_len]}  -> {out}")


if __name__ == "__main__":
    main(sys.argv[1])
    _ep = next(e for e in json.load(open(os.path.join(ROOT, "episodes.json")))["episodes"] if e["id"] == sys.argv[1])
    if _ep.get("music"):  # TikTok copy: no baked-in music, the trending sound is added in TikTok
        main(sys.argv[1], "tiktok")
