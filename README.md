# 5nm · 3nm · 2nm Transistors — animated video

An animated explainer (Traditional Chinese / English) of how 5 nm, 3 nm and 2 nm transistors are built:
structure, key numbers, process flow, and how they differ from the planar MOSFET (planar → FinFET → GAA nanosheet).

**Live:** https://sinliongtoo.github.io/transistor-5nm-3nm-2nm/

## Pages
- `index.html` — 5 nm / 3 nm / 2 nm transistors (13 chapters, ~4:58, drawn live on a 1920×1080 canvas with burned-in subtitles)
- `rf-pa-ldmos-gan.html` — Si LDMOS vs GaN-on-SiC HEMT for RF power amplifiers (14 chapters, ~5:18: structures, 2DEG physics, materials, process flows, Doherty PA and back-off efficiency, applications by frequency)
- `bcd-soi-pmic.html` — CMOS SOI / BCD-on-SOI PMIC for ADAS cars & AI data centers (10 chapters, ~3:38, covering BOX + DTI isolation, self-heating trade-offs, BCD-SOI process flow, ADAS & 48 V AI data-center power trees, and foundry nodes)
- Chinese / English, dark / light theme, chapter jump, 0.5×–2× speed, full screen
- 🔊 Voice: reads the captions with the browser's built-in speech and waits for each line to finish
- ⏺ Record WebM: plays once and downloads a (silent) video file

## Narrated MP4
- `transistor_5nm_3nm_2nm_zh.mp4`: Mandarin voice-over (6:56)
- `transistor_5nm_3nm_2nm_en.mp4`: English voice-over (7:04)
- `rf_pa_ldmos_gan_zh.mp4` / `rf_pa_ldmos_gan_en.mp4`: LDMOS vs GaN, Mandarin / English voice-over

Rebuild after editing a page (needs Playwright with Chrome, edge-tts and ffmpeg):

```
python tools/make_mp4.py zh                       # index.html
python tools/make_mp4.py en rf-pa-ldmos-gan.html  # any other page -> <page_name>_<lang>.mp4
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

LDMOS vs GaN page:
- S. C. Cripps, *RF Power Amplifiers for Wireless Communications*, 2nd ed., Artech House, 2006
- U. K. Mishra, L. Shen, T. E. Kazior, Y.-F. Wu, "GaN-Based RF Power Devices and Amplifiers," Proc. IEEE 96(2), 2008
- O. Ambacher et al., "Two-dimensional electron gases induced by spontaneous and piezoelectric polarization charges in N- and Ga-face AlGaN/GaN heterostructures," J. Appl. Phys. 85, 1999
- Y.-F. Wu et al., "40-W/mm double field-plated GaN HEMTs," Device Research Conference 2006
- W. H. Doherty, "A New High Efficiency Power Amplifier for Modulated Waves," Proc. IRE, 1936
- LDMOS and GaN vendor datasheets and application notes (typical supply, breakdown, power density)

## Credits
Created by Masa TU · 2026 · MIT project

Related: [MOSFET Carrier Flow](https://sinliongtoo.github.io/mosfet-carrier-flow/)
