# EIDOMA Reference Studio — reference and roadmap (2026-12-30)

## Decision
EIDOMA remains a cross-platform system for consistent, embodied AI characters. Build an original visual reference workbench that combines a searchable asset library and composable generation recipes with a free-panning exploration canvas and relationship-driven focus. This is a separate feature, not a replacement for the existing wardrobe or brand work. Do not rename the repository, change Muse's installation ID, merge main or deploy without a separate decision.

## Verified references
- [AI Pose Gallery](https://ai-pose-gallery.anhao.app/) / [source](https://github.com/anhao/ai-pose-gallery-zh/tree/a74be33039a300bcb4fc6286f5e8ee12cd2d7a28), inspected README, LICENSE and type schema on 2026-12-30. Reported four libraries: 1,000 character sheets, 1,439 pose records, 3,224 clothing records, 1,499 portrait records (7,162 total), white-model/depth pairs and multiple views, two composition modes, character-sheet editor, generation history/queue, multilingual UI, Remote MCP and ComfyUI. Counts are upstream-reported, not independently counted. MIT covers application code, not images/data; separate source rights and reference-only restrictions apply. Do not import or redistribute reference images/data wholesale. Code reuse requires retaining applicable notice and auditing dependencies; this initial slice is original code.
- [EIDOS / Eidosbox](https://eidosbox.work/), directly inspected live: More → default view → Explore, panned the card field, selected a card, observed centered detail with linked related cards; selected a neighbor and saw the focus transfer. The value is spatial browsing and progressive context, not the exact styling / logo / source. Our proposal uses images and explicit relationships appropriate to character design.

## Architecture and backlog
| Area | Upstream pattern | EIDOMA target |
|---|---|---|
| Character | reference sheets | fixed identity, five core characters + approved future characters; A close-up 68 / B passport / C portrait / D four-view and QA with current principles |
| Pose | grouped action and five angles with depth | standing, sitting, walking, gesture, motion-ready states; neutral original rigs, verified angles and actual depth later |
| Wardrobe | categories, garment tags, source, views | 19 canonical categories, existing approved outfit IDs, flat/ghost mannequin breakdown, accessories and material, transparent source, variants and revision lineage |
| Portrait | hairstyle/face gallery | identity-locked expression, hairstyle and portrait reference; never blend a different identity inadvertently |
| Scene | not a primary upstream library | furniture, props, environments, gaze, task state, motion (own extension) |
| Browse | filters, search, detail | grid and panning Explore; focus node, typed links, related items, back trail, zoom, keyboard/reduced motion |
| Recipe | portrait+outfit+pose or sheet+pose | two intentional modes (new character vs locked character), scene + expression, source provenance, immutable character ID, reference roles and per-target edit |
| Studio | sheet editor, provider integration, history | approval before transparent render, generation adapters, retry/cancel, local drafts, QA1–3 gates, export manifest |
| Agent access | remote MCP & ComfyUI | extend existing stdio MCP without breaking tools; later remote read-only MCP with rights-filtered search/get/compose, local ComfyUI adapter only after validation |
| Interoperability | multilingual | Chinese/English first, portable localized metadata; future Muse/Dot/Work pet, AR and spatial runtime as distinct modules |

## Data contract
Stable ID, type, title and localized tags, asset path/checksum, approval status, reference version, rights/provenance, typed relations, preview/alpha metadata, canonical character ID, wardrobe category, QA results. A reference-only asset is not an exportable licensed asset. Approved identity cannot be silently overwritten. Selected pose, outfit, expression and scene are separate roles; export a recipe snapshot including source IDs, paths, model/version if used, constraints and approval state, never include credentials. Use existing principles as the sole canonical source; derive display metadata from them, do not duplicate authoritative measurements. All generated output stays draft until the user-approved QA workflow passes; no automated posting or character activation in the workbench.

## V0.1 implemented slice
`studio/explore.html`: standalone offline 22-record interaction prototype. Five character portrait previews cropped from the public repository's latest labeled group contact sheet, six existing clothing-category samples (not the approved 34-set inventory), four original schematic pose cards (not actual depth/rig data), four core portrait-format index cards (A–D; D has a text placeholder with source path), three scene-definition drafts. Source data are original or already in this project; no third-party assets imported.
- Search, 5 type filters, grid/Explore switching, drag/pan/zoom/reset, random discovery, focus and related nodes ranked by shared tags and type, breadcrumb navigation.
- Select character/outfit/pose/scene into a single recipe; download JSON with source fields and QA reminders. No AI provider, no actual renders, no writes to source assets, no background jobs or key storage.
- Build via `python studio/build_explore.py` from source template (Pillow needed). Open `studio/explore.html` directly. The generated HTML is standalone and carries preview thumbnails only.

## Acceptance gates for complete implementation
1. Asset audit against latest main and verified wardrobe archive: enumerate every approved outfit/version, reconcile 34-set pack vs samples, no false completeness; add all character A–D sources individually with real IDs/QA, rights and hashes.
2. Desktop/mobile UX with click vs drag threshold, anchored zoom, focus/back retaining pan and filters, keyboard navigation and prefers-reduced-motion, 390px usability, clear distinction between references and draft/generated outputs; load 1k/5k/10k test assets via virtualized rendering and report actual latency/leaks.
3. Complete searchable, filterable multidimensional libraries, tagged graph with explainable relation reason, actual full-view poses/depth, garment breakdowns and scene/prop entries.
4. Both recipe modes, local upload/paste, character lock, structured prompts and provider adapter; no paid calls by default; result history, queue, resume/cancel, alpha QA and revision proof.
5. MCP read-only discovery tools and recipe export with contract tests; ComfyUI workflow integration with native result evidence; signed-off license provenance.
6. Compare against upstream feature checklist; do not call a static mockup a complete workbench. Main remains untouched; rebase or merge explicitly after approval and test.

## Handoff
Base main: `31f04f6ecad777131ac65f8d104f01273233af79` (PRINCIPLES 1–35; retain latest rules). Brand work remains in `feat/eidoma-brand` at observed `739f2833e869b55890f31f6b2e20b50b239fef9f`, which diverged and contains only principles 1–34; do not use it to downgrade canon. Read README, SKILL and PRINCIPLES from this branch, this spec, and studio sources before proceeding; do not change existing assets or interpret preview crops as fresh approved canon. First operational QA gate is the full browser test of the 22-item prototype and refining the spatial UX.

## V0.2 — exploration interaction refinement (2026-12-30)

Based on V0.1 commit `ceddd8db5fff6caaa28ffa23ec4283888101ed9a`. No new canonical imagery or clothing inventory was approved or added. The 22 records remain reference examples, including schematic draft scenes and poses; no external gallery asset was imported.

- Original editorial canvas and restrained, provisional interface styling; image-first overview, centered enlarged selected card, compact related cards arranged around the center and dashed annotated connectors. Clicking a related card changes the focus; suggestions explicitly distinguish shared tags and candidate compatibility, not actual generated combinations.
- Independent Explore, Library, Collection navigation; searchable/filterable inventory; saved collection and four-slot recipe retained locally when browser storage is available. Detailed provenance/status and immutable reference roles in the exported JSON. Portrait-format cards remain informational.
- Free two-axis panning with click-versus-drag threshold, pointer-anchored zoom, touch pinch handling, keyboard movement, reduced-motion styling, zoom-fit/reset and random discovery. Focus history preserves the previous camera and mode; responsive mobile gets a related-item strip, scrollable filters and recipe slots.
- User-facing preview is the standalone HTML built by `python studio/build_explore.py` (Pillow) with only project-owned sample thumbnails. Main and brand branch remain unchanged.

Verification: `node studio/test_explore.cjs` passes ten logic/DOM-stub checks: inventory, related selection/reasons, history and camera restoration, detail, collection and persistence, four-slot recipe and source export, filter/no-results, anchored zoom/bounds, pointer drag threshold, and mobile geometry. Script checks are not browser visual acceptance, multi-touch interaction proof or human testing. Cloud Chromium installation returned HTTP 403; no real-browser layout result claimed. Next QA: run the same standalone entry point at 1440×900 and 390×844, compare initial canvas and Dasha focus, inspect all images, test actual mouse drag/wheel and mobile touch pinch, verify collection restores on reload and exported recipe JSON. Only after this visual review should we expand into the full library and creation/adapter modules.
