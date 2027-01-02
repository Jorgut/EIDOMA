# Gagalena E / F / G QA

Spec: docs/EIDOMA-EFG-DECISION.md on feat/eidoma-explore-site, re-read this run. Candidates only, not approved. Nothing committed.

Generations this stage: 5 (E sheet v1, F sheet v1, G, E sheet v2, F sheet v2). No blocks, no retries.

## Files
- final/E/Gagalena-E-head-{front,right45,right90,right135,left135}.webp (+ PNG masters), 1050x1470
- final/E/Gagalena-E-head-contact.jpg (review; left90 and left45 marked missing)
- final/F/Gagalena-F-expr-{neutral,smile,laugh,serious,surprised,sad}.webp (+ PNG masters), 1050x1470
- final/F/Gagalena-F-expr-contact.jpg
- final/G/gagalena-G-full-3q-v01-white.png, 1152x2048 RGB PNG, no alpha
- final/Gagalena-EFG-contact-sheet.png

## QA1 face
Purple eyes, dark wavy hair with purple sheen, bangs, adult face consistent with avatar, selfie, and C. Signature headset omitted to match B/C base with no adornment. Clearly adult, non-explicit. E cells are soft because the source heads are ~149 px and were scaled ~4.74x. F source heads ~227 px, scaled ~3.11x, softer than B.

## QA2 measurements
E front: hair top y=174 (11.84%), chin ~880 (59.9%), head ~48.0%. Target 12% / 60% / 48%.
E other tops: right45 174 (11.84%), right90 179 (12.18%), right135 176 (11.97%), left135 176 (11.97%). Same scale 4.736. Chin not measured on turned cells.
Missing: left45, left90. Both E sheets turned the same way (nose toward image left = her right). No mirroring used.
Angle labels are visual estimates, not measured degrees. right45 is closer to a mild three-quarter; right135 and left135 are rear three-quarters.

F tops: neutral 176 (11.97%), smile 176, laugh 176, serious 176, surprised 175 (11.90%), sad 175 (11.90%).
F neutral chin ~882 (60.0%), head ~48.0%. Other chins not locked, as expressions change the jaw.
Serious is mild. Sad is mild. No text inside cells.

G: 1152x2048. Hair top y=101 (4.93%), sole y=1944, bottom margin 5.03%, horizontal center x=576.
Chin ~352. Head ~251. Body height 1844. About 7.3 heads (target ~7.5).
Sole thickness about 10 px.
Turn: toes and torso angle toward image left, which is her own right if the face is toward camera. Spec asks ~30-45 degrees toward her own left. Not corrected by mirroring.
Outfit: white camisole, white shorts, white low flats. Hands and feet complete. No text or props.
D front remains ~6.6 heads. Not regenerated; fixing it is not cheap within this budget.

## QA3
Re-read finals: sizes, RGB, white corners, counts. E has 5 of 7 cells. F has 6. G is white PNG, no fake alpha. G wardrobe-change and video-export checks in the spec were not run.


## Follow-up: missing E angles and G direction

Two more generations, no blocks, no retries, no mirroring. Total generations for E+F+G: 7.

### E left sheet
Raw: raw/E-left-sheet-raw.jpg, 1280x720.
- Left bust: nose toward image right, three-quarter, both eyes visible. Accepted as left45. Angle is a visual estimate, not a measured degree.
- Right bust: nose toward image left, profile. This is a right profile, not left90. Not used. left90 remains missing.

New cell: final/E/Gagalena-E-head-left45.webp and .png, 1050x1470.
Source head: hair top y=24, chin y=400, head 376 px. The earlier E sheet heads were about 149 px, so the same 4.736x multiplier would make this head about 1781 px tall. Scale used: 1.877x, which maps this head to the same 48% head height as the other E cells.
Measured: hair top y=175 (11.90%). Chin about 882 (60.0%). Head about 48.1%.

QA1: same adult face, purple eyes, dark wavy hair with purple sheen, white camisole, no headset. Sharper than the other E cells because the source head was larger. Nose points image right, opposite the right-side cells.
QA3: RGB, white corners, 1050x1470.

Contact sheets rebuilt:
- final/E/Gagalena-E-head-contact.jpg now includes left45; left90 still marked missing.
- final/Gagalena-EFG-contact-sheet.png same change. G shown is still v01.

### G v02
Raw: raw/G-v02-raw.jpg. Processed candidate: final/G/archive/gagalena-G-full-3q-v02-white.png, 1152x2048.
Hair top y=103 (5.03%), sole y=1945, bottom margin 4.98%, center x=576.5.
Direction: toes and body still angle toward image left, her own right. Same failure as v01. Face toward camera, neutral, white camisole, shorts, flats, full hands and feet.
v01 was not replaced, because v02 does not fix the turn. v01 remains final/G/gagalena-G-full-3q-v01-white.png. v02 is stored in the archive folder as a rejected candidate, not as the current G.


## Second follow-up: E left90 and G direction (current status)

2026-12-31. Three generations: E left90 ×1, G ×2. No blocks, no horizontal mirroring. Total generations for E+F+G: 10. F unchanged. Candidates only, not user-approved. Nothing committed.

Current files:
- E: 7 of 7 cells, final/E/Gagalena-E-head-{left135,left90,left45,front,right45,right90,right135}.png and .webp
- F: 6 of 6 cells, unchanged
- G: final/G/gagalena-G-full-3q-v04-white.png (the only current G)
- Archived G: final/G/archive/gagalena-G-full-3q-v01-white.png, v02 and v03 with the same naming pattern.
- Review sheets rebuilt: final/E/Gagalena-E-head-contact.jpg and final/Gagalena-EFG-contact-sheet.png.

### E left90
Raw: raw/E-left90-raw.jpg, standalone single bust, 864x1152. Source hair top y=63, chin y=630 (567 px), horizontal extent x=92–764. Uniform scale 1.2444x. Centered on the head-and-hair extent (source x=428) so the full hair stays inside the frame. An initial placement centered on the neck clipped the back hair; the file was recomputed from the raw image before delivery.
Residual: because the centering follows the whole hair silhouette, the neck sits to the right of the canvas center rather than on the same rotation center as the front view. Vertical alignment matches the other cells.

### G v03 and v04
- v03: raw/G-v03-raw.jpg. Correct direction, but about 6.22 heads. Archived.
- v04: raw/G-v04-raw.jpg, 720x1280. Correct direction and better proportions; selected as current G after the G budget was used. Uniform scale 1.5424x. Still about 6.62 heads, short of the ~7.5 target.

### QA1 face and content
Side-by-side: qa/EFG-new-face-compare.png (avatar, selfie, C, left90, G v04).
- E left90: pass. Single pure side profile; nose, lips and chin point to the right edge of the image. One eye and her right cheek and right ear are visible. Purple eye, dark wavy hair with purple sheen, bangs, fair skin; clearly adult. Plain white camisole, no headset.
- G v04: identity and direction pass; proportion fails the ~7.5 target. Torso, hips and knees angle toward image right, both shoes point toward the bottom-right. Her right shoulder (image left) is forward; her left shoulder (image right) is further back. Head faces the camera, neutral expression. Angle is a visual estimate of roughly 30–45°, not a measured degree. Plain white camisole, white shorts, white low flats with a thin brown sole edge. No headset. Both hands and both feet complete, both feet on the ground. Clearly adult, non-explicit.
- Direction convention: the new images follow the user's explicit instruction, where the character turns toward her own left and therefore points toward image right. This matches the existing E left cells. Note a pre-existing conflict: the decision document defines E left45 as the camera being at the character's left-front, and D labels the image-left-facing figure "LEFT SIDE". Under that camera-orbit definition, E left90 would show the nose toward image left. Not changed here; the user should choose one convention.

### QA2 measurements
Foreground threshold min(RGB)<235. Chin and body joints are manual visual readings.
- E left90, 1050x1470: hair top y=176 (11.97%); chin y≈882 (60.00%); head ≈706 px (48.03%). x extent 106–943; bottom reaches y=1469. Target 12% / 60% / 48%, within 2%. Overlay against existing right90 (no mirroring): qa/EFG-left90-overlay.png; landmark lines: qa/EFG-left90-landmarks.png.
- G v04, 1152x2048: hair top y=102 (4.98%); sole bottom y=1944, bottom margin 5.03%. x extent 362–791, center x=576.5. Chin y≈380 (18.56%); head ≈278 px. Full height 1843 px = 6.62 heads. Target ~7.5 would give a head of about 246 px; measured head is about 13% larger. Not stretched or warped.
- G has low flat shoes with a thin brown sole edge, roughly 10 px (visual estimate). Excluding the sole changes the head ratio by only a few hundredths.
- Comparison with D front: qa/EFG-G-v04-vs-D.png. Excluding estimated soles, D ≈6.48 heads and G ≈6.60 heads. Approximate D joints: hip y=620, knee y=860, ankle y=1085; approximate G joints: hip y=935, knee y=1405, ankle y=1805. Normalized to height excluding soles: D hip-to-knee 24.51%, knee-to-ankle 22.98%; G hip-to-knee 25.60%, knee-to-ankle 21.79%. Joint estimates are uncertain by roughly 10–20 px on G; D is frontal and G is three-quarter. Legs do not appear exaggerated by a wide-angle camera.
- Archived G v03: hair top y=102, sole y=1944, chin ≈398, ≈6.22 heads.

### QA3 delivery check
Re-read the saved files and both contact sheets. Counts: E 7 PNG + 7 WEBP, F 6, current G 1. All new files are RGB with embedded sRGB; no alpha. New E and G corners are pure white (255,255,255). The outer near-white background of left90 was cleaned to pure white without changing the white clothing; the contact sheets were built just before this minor cleanup and differ only by a few color levels in thumbnail backgrounds. E WEBP is lossless and pixel-identical to its PNG. Labels are outside the cells. Both contact sheets show left90; the combined sheet shows G v04.
G wardrobe-change and video-export checks were not run. D was not changed.
- /workspace/eidoma-gagalena/final/E/Gagalena-E-head-left90.png: PNG RGB 1050x1470, ICC=True, modified 2026-12-31T20:11:02 (Asia/Almaty, UTC+5), corners [(255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)], SHA256 0ca8bcdead78d2b583f3e389fea6af64f392b4e1e0470a4ea54cd2b37436f665
- /workspace/eidoma-gagalena/final/E/Gagalena-E-head-left90.webp: WEBP RGB 1050x1470, ICC=True, modified 2026-12-31T20:11:03 (Asia/Almaty, UTC+5), corners [(255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)], SHA256 48906e86302784c2fa96a2087e11dddce4d8f122c3f27e0f1c743cc92bfb048b
- /workspace/eidoma-gagalena/final/G/gagalena-G-full-3q-v04-white.png: PNG RGB 1152x2048, ICC=True, modified 2026-12-31T20:09:25 (Asia/Almaty, UTC+5), corners [(255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)], SHA256 c04d53a7108cb46b4d845da4b9cf07d357a37968713851e721ae4bb1cb336246
- /workspace/eidoma-gagalena/final/E/Gagalena-E-head-contact.jpg: JPEG RGB 2228x556, ICC=True, modified 2026-12-31T20:09:26 (Asia/Almaty, UTC+5), corners [(255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)], SHA256 c021c313e385cc3a3c6e9efbef25e36fef08c820561838a3ecdbaf39dc481642
- /workspace/eidoma-gagalena/final/Gagalena-EFG-contact-sheet.png: PNG RGB 1964x1044, ICC=True, modified 2026-12-31T20:09:27 (Asia/Almaty, UTC+5), corners [(255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)], SHA256 c9291d5536f03689a4b6489de1cbd083bd34636078af88592e9a8e7be931080b
- /workspace/eidoma-gagalena/final/G/archive/gagalena-G-full-3q-v01-white.png: PNG RGB 1152x2048, ICC=False, modified 2026-12-31T17:17:17 (Asia/Almaty, UTC+5), corners [(255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)], SHA256 83095d7b3f5f128f5b7bb4fa1a839ab3c41970e18736dd76530957123e5c5c57
- /workspace/eidoma-gagalena/final/G/archive/gagalena-G-full-3q-v03-white.png: PNG RGB 1152x2048, ICC=True, modified 2026-12-31T20:09:25 (Asia/Almaty, UTC+5), corners [(255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)], SHA256 e051d87d7998528a37fd0deacca2e382585013283f1c3bfd6a1676796459d17c

### Result
E left90 is complete under the requested direction convention. G direction gap is fixed by v04, but G remains a candidate with a proportion failure (≈6.62 vs ~7.5 heads). Budget for G is exhausted.
