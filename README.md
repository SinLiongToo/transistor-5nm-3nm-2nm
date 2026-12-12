# 5nm · 3nm · 2nm Transistors — animated video

An animated explainer (Traditional Chinese / English) of how 5 nm, 3 nm and 2 nm transistors are built:
structure, key numbers, process flow, and how they differ from the planar MOSFET (planar → FinFET → GAA nanosheet).

**Live:** https://sinliongtoo.github.io/transistor-5nm-3nm-2nm/

## Page
- 12 chapters, about 4:46, drawn live on a 1920×1080 canvas with burned-in subtitles
- Chinese / English, dark / light theme, chapter jump, 0.5×–2× speed, full screen
- 🔊 Voice: reads the captions with the browser's built-in speech and waits for each line to finish
- ⏺ Record WebM: plays once and downloads a (silent) video file

## Narrated MP4
- `transistor_5nm_3nm_2nm_zh.mp4`: Mandarin voice-over (6:39)
- `transistor_5nm_3nm_2nm_en.mp4`: English voice-over (6:47)

Rebuild after editing `index.html` (needs Playwright with Chrome, edge-tts and ffmpeg):

```
python tools/make_mp4.py zh
python tools/make_mp4.py en
```

## Numbers
PPA figures are TSMC's public claims; pitches and dimensions are approximate values from public analyses
(IEDM, WikiChip, TechInsights) and are marked as estimates where not disclosed. For teaching only.

Related: [MOSFET Carrier Flow](https://sinliongtoo.github.io/mosfet-carrier-flow/)
