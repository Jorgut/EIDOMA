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
