# EIDOMA optical icon + wordmark candidates (2026-12-30)

Status: owner review, not final. Approved primary **Dasha C · GRAPHIC** unchanged; this optical variant is only for 16–24 px surfaces. Wordmark/palette/typography remain unapproved candidates. No merge, deploy, rename, or avatar activation.

## Resume evidence
- Branch read: `feat/eidoma-brand`, head at resume `fe92d89cac86b2e5c536576299d28803d3de0814` (docs: align handoff filename with Skill Atlas author provenance); approved asset baseline `a233c9de65a2ead05531445db4acf17d9861e40d`.
- Files read: `docs/Yaki_2026-12-30_EIDOMA-Handoff.md`, `docs/EIDOMA_BRAND.md`, `README.md`, `SKILL.md`, `PRINCIPLES.md` (blob `ec62482036becc377104689232bf0b04fd8fd49b`, 34 principles), `assets/brand/eidoma/dasha-c-graphic/README.md` + black/white SVG/PNG/proof/reference.
- Skill Atlas evidence is as recorded in the handoff (pinned `008e9b363d6c995b1437df66f85f8a5bc212783d`, task `eidoma-brand-c-graphic`); Skill Atlas itself was not re-executed here and does not push/confirm receipt.

## Five critical facts
1. EIDOMA is approved; legacy installation ID remains `muse_persona`.
2. Original C GRAPHIC over-the-shoulder mark is approved; abstract frontal C is not.
3. Current 34 principles and A/B/C/D canon remain unchanged; distinguish Dasha, Masha and Yaki.
4. Yaki branch is adapter evidence, not a current canon baseline; no wholesale merge.
5. Eight assets passed byte checks and visual/technical proof; tiny-size legibility and platform runtime are separate unresolved tasks.

## Deliverables
- Optical icon: black/white SVG (editable rect-path geometry, no embedded raster) + 1024 transparent PNG + 16/24/32/64 PNGs. REDO 2026-12-30 from sole source `workspace/user/files/EIDOMA-Dasha-C-Graphic-Assets.zip` (owner-directed): kept contour subpaths [0,1,2,8,10,15,19,20,21,24,26] of 27 from zip black SVG (outer/bun/fringe/face/ear/shoulder/mouth), removed micro-detail subpaths (eye/nose/lens cuts/hair strands), tight square crop viewBox 33.40 33.40 445.20 445.20. Previous threshold-blob optical superseded. Glasses read as solid bar at 16-24px; use primary at 32px+.
- Wordmark candidates: v1 geometric stroke (recommended), v2 grotesk tracked, v3 O-dot + open A; black/white PNGs.
- Lockups: horizontal optical + v1, black/white (review only; production lockup should use primary mark).
- Proof: `EIDOMA-Optical-Wordmark-Proof.png` — primary vs optical, reverse, actual 16/24/32/64 px + enlarged nearest, dark actuals, circle mask, wordmarks, palette.
- Palette candidates: INK `#111014`, PAPER `#F4F1EA`, VIOLET `#3B245E`, GOLD `#C6A15B` (unapproved).
- `manifest.json`: bytes + SHA-256 per file.

## Verification
- SVG parses as XML, contains geometry, no `<image>`.
- PNGs: optical 1024×1024 RGBA true alpha (corner alpha 0); size PNGs exact px.
- PRINCIPLES blob unchanged; primary asset hashes unchanged vs asset README.
- Visual QA (redo): contour identical to primary at large size; 16/24px actual+enlarged light/dark read bun+fringe+glasses bar+shoulder, face negative space retained. Residual: solid glasses bar (sunglasses-like) is optical trade-off, owner to approve; wordmark v1 A crossbar/spacing need owner pick.

## Closeout
| Plane | Status | Evidence / residual |
|---|---|---|
| Code/assets | changed-and-verified (candidates) | This folder; hashes in manifest.json |
| Runtime | pending | No app/deploy/avatar activation; platform masks are design proof only |
| Docs | changed | This README/checkpoint |
| Rules | verified-current | SKILL.md + 34 PRINCIPLES unchanged |
| Memory | out-of-scope | No memory writes |
| Workspace | verified | Source copies under local eidoma-brand-work/source |

Checkpoint 2026-12-30 redo: zip-source optical + proof verified, pushed to feat/eidoma-brand only. Next: owner approves/rejects optical glasses bar + picks wordmark v1/v2/v3; then lock palette/type, platform packaging separate. Do not merge/deploy/rename without approval.
