"""Render a video page into a narrated 1080p MP4 (Chinese or English voice-over).

Usage:  python tools/make_mp4.py zh|en [page.html] [fps]      (page defaults to index.html)
Needs:  playwright (with Chrome), edge-tts, ffmpeg on PATH. edge-tts sends the caption text to
        Microsoft's online speech service.
Output: index.html -> transistor_5nm_3nm_2nm_<lang>.mp4; other pages -> <page_name>_<lang>.mp4, next to the page

Timing: each caption line gets its own time slot. If the voice is longer than the slot, the
picture holds just before the next caption (or before the scene's fade-out) until the line ends.
"""
import os, asyncio, base64, json, pathlib, subprocess, sys

import edge_tts
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
ARGS = sys.argv[1:]
LANG = ARGS[0] if ARGS else "zh"
PAGE = next((a for a in ARGS[1:] if a.endswith(".html")), "index.html")
FPS = next((int(a) for a in ARGS[1:] if a.isdigit()), 30)
STEM = "transistor_5nm_3nm_2nm" if PAGE == "index.html" else pathlib.Path(PAGE).stem.replace("-", "_")
VOICE = {"zh": "zh-TW-HsiaoChenNeural", "en": "en-US-AriaNeural"}[LANG]
WORK = ROOT / "tools" / (f"_build_{LANG}" if PAGE == "index.html" else f"_build_{STEM}_{LANG}")
WORK.mkdir(parents=True, exist_ok=True)
OUT = ROOT / f"{STEM}_{LANG}.mp4"
TMP = ROOT / f"{STEM}_{LANG}.part.mp4"  # renamed to OUT at the end (OUT may be open in a player)
LEAD, TAIL, FADE = 0.3, 0.5, 0.45  # s before voice, gap after voice, scene fade-out length


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


async def tts_all(lines):
    for i, text in enumerate(lines):
        f = WORK / f"line_{i:03d}.mp3"
        if f.exists() and f.stat().st_size > 0 and (WORK / f"line_{i:03d}.txt").read_text("utf-8") == text:
            continue
        await edge_tts.Communicate(text, VOICE).save(str(f))
        (WORK / f"line_{i:03d}.txt").write_text(text, "utf-8")
        print(f"  tts {i+1}/{len(lines)}", flush=True)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1400, "height": 1000})
        page.add_init_script(f"localStorage.setItem('lang','{LANG}');localStorage.setItem('theme','dark')")
        page.goto((ROOT / PAGE).as_uri(), wait_until="domcontentloaded", timeout=120000)
        page.wait_for_function("window.__video", timeout=60000)
        page.evaluate("Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 15000))])")
        page.wait_for_timeout(1000)
        meta = page.evaluate("__video.meta()")

        lines = [c["say"] for s in meta for c in s["cues"]]
        print(f"{len(lines)} lines, voice {VOICE}")
        import concurrent.futures  # Playwright's sync API owns this thread's event loop
        with concurrent.futures.ThreadPoolExecutor(1) as ex:
            ex.submit(asyncio.run, tts_all(lines)).result()
        lens = [duration(WORK / f"line_{i:03d}.mp3") for i in range(len(lines))]

        # build the segment plan: (orig_start, hold_at, orig_end, extra) and audio offsets
        plan, clips, out_t, k = [], [], 0.0, 0
        for s in meta:
            cues = s["cues"]
            for j, c in enumerate(cues):
                c0 = c["t"]
                c1 = cues[j + 1]["t"] if j + 1 < len(cues) else s["dur"]
                hold = c1 - 0.02 if j + 1 < len(cues) else s["dur"] - FADE
                hold = max(c0, hold)
                need = LEAD + lens[k] + TAIL
                extra = max(0.0, need - (c1 - c0))
                plan.append((s["start"] + c0, s["start"] + hold, s["start"] + c1, extra))
                clips.append((k, out_t + LEAD))
                out_t += (c1 - c0) + extra
                k += 1
        total = out_t
        print(f"original {meta[-1]['start'] + meta[-1]['dur']:.0f}s -> narrated {total:.0f}s")
        (WORK / "plan.json").write_text(json.dumps({"plan": plan, "clips": clips, "total": total}, indent=1))

        # audio track
        audio = WORK / "voice.m4a"
        args = ["ffmpeg", "-y", "-v", "error"]
        for i, _ in clips:
            args += ["-i", str(WORK / f"line_{i:03d}.mp3")]
        fc = "".join(f"[{n}:a]adelay={int(off*1000)}:all=1[a{n}];" for n, (_, off) in enumerate(clips))
        fc += "".join(f"[a{n}]" for n in range(len(clips))) + f"amix=inputs={len(clips)}:normalize=0,apad,atrim=0:{total:.3f}[out]"
        args += ["-filter_complex", fc, "-map", "[out]", "-c:a", "aac", "-b:a", "192k", str(audio)]
        subprocess.run(args, check=True)

        # video frames piped into ffmpeg
        enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg",
                                "-i", "-", "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                                "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy",
                                "-movflags", "+faststart", "-shortest", str(TMP)], stdin=subprocess.PIPE)
        nframes, seg_i, seg_out0 = int(total * FPS), 0, 0.0
        for f in range(nframes):
            u = f / FPS
            while seg_i < len(plan) - 1 and u >= seg_out0 + (plan[seg_i][2] - plan[seg_i][0]) + plan[seg_i][3]:
                seg_out0 += (plan[seg_i][2] - plan[seg_i][0]) + plan[seg_i][3]
                seg_i += 1
            a, h, b, extra = plan[seg_i]
            d = u - seg_out0
            if d < h - a:
                T = a + d
            elif d < h - a + extra:
                T = h
            else:
                T = min(b - 1e-3, h + (d - (h - a) - extra))
            data = page.evaluate(f"__video.frame({T:.4f})")
            enc.stdin.write(base64.b64decode(data.split(",", 1)[1]))
            if f % (FPS * 10) == 0:
                print(f"  frame {f}/{nframes}", flush=True)
        enc.stdin.close()
        enc.wait()
        browser.close()
    if enc.returncode:
        sys.exit(f"ffmpeg failed ({enc.returncode})")
    try:
        os.replace(TMP, OUT)
    except PermissionError:
        print(f"NOTE: {OUT.name} is open in another program; new video left at {TMP.name}")
        return
    print("done:", OUT, f"{duration(OUT):.1f}s")


if __name__ == "__main__":
    main()
