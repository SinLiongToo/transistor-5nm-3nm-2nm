# 5nm · 3nm · 2nm Transistors — animated video

An animated explainer (Traditional Chinese / English) of how 5 nm, 3 nm and 2 nm transistors are built:
structure, key numbers, process flow, and how they differ from the planar MOSFET (planar → FinFET → GAA nanosheet).

**Live:** https://sinliongtoo.github.io/transistor-5nm-3nm-2nm/

## Pages
- `index.html` — 5 nm / 3 nm / 2 nm transistors (13 chapters, ~4:58, drawn live on a 1920×1080 canvas with burned-in subtitles)
- `bcd-soi-pmic.html` — CMOS SOI / BCD-on-SOI PMIC for ADAS cars & AI data centers (10 chapters, ~3:38, covering BOX + DTI isolation, self-heating trade-offs, BCD-SOI process flow, ADAS & 48 V AI data-center power trees, and foundry nodes)
- Chinese / English, dark / light theme, chapter jump, 0.5×–2× speed, full screen
- 🔊 Voice: reads the captions with the browser's built-in speech and waits for each line to finish
- ⏺ Record WebM: plays once and downloads a (silent) video file

## Narrated MP4
- `transistor_5nm_3nm_2nm_zh.mp4`: Mandarin voice-over (6:56)
- `transistor_5nm_3nm_2nm_en.mp4`: English voice-over (7:04)

Rebuild after editing `index.html` (needs Playwright with Chrome, edge-tts and ffmpeg):

```
python tools/make_mp4.py zh
python tools/make_mp4.py en
```

## Numbers
PPA figures are TSMC's public claims; pitches and dimensions are approximate values from public analyses
(IEDM, WikiChip, TechInsights) and are marked as estimates where not disclosed. For teaching only.

## Sources
- TSMC N5 / N3 / N2 technology pages and press releases (PPA claims, volume-production dates)
- G. Yeap et al., "5nm CMOS Production Technology Platform…", IEDM 2019 (TSMC N5)
- S.-Y. Wu et al., "A 3nm CMOS FinFlex™ Platform Technology…", IEDM 2022 (TSMC N3)
- G. Yeap et al., "2nm Platform Technology featuring Energy-efficient Nanosheet Transistors…", IEDM 2024 (TSMC N2)
- C. Auth et al., "A 22nm high performance and low-power CMOS technology featuring fully-depleted tri-gate transistors…", VLSI 2012 (Intel FinFET)
- IRDS (International Roadmap for Devices and Systems), More Moore chapter
- WikiChip and TechInsights analyses (pitches and dimensions)

## Credits
Created by Masa TU · 2026 · MIT project

Related: [MOSFET Carrier Flow](https://sinliongtoo.github.io/mosfet-carrier-flow/)
