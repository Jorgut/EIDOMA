<!-- skill-atlas:provenance
agent: Masha
written_at: 2026-12-30T10:05:00+00:00
task: eidoma-explore-site
project: EIDOMA
-->

# EIDOMA Explore Site — Skill Atlas handoff to Codex (2026-12-30)

## Continuation state

- Receiving agent: **Codex**. This is a repository-based, manual handoff via Skill Atlas. Skill Atlas does not start Codex, push commits, or confirm receipt; no receipt is claimed until Codex responds with the acceptance report below.
- Repository: [Jorgut/muse-persona](https://github.com/Jorgut/muse-persona). Work on branch **`feat/eidoma-explore-site`**, created from `main` at `31f04f6` (Principle 35: daily X outfit posts introduce EIDOMA). Keep `main` intact. Do not merge, deploy, bind a domain, or publish without Misha's separate approval.
- Project name: **EIDOMA** (approved 2026-12-30; legacy installation ID remains `muse_persona`). Canon: [PRINCIPLES.md](../PRINCIPLES.md) — 35 principles on this branch, including A/B/C/D core formats. Read [README.md](../README.md), [SKILL.md](../SKILL.md), and PRINCIPLES.md before editing. The approved brand mark is **Dasha C · GRAPHIC** (three-quarter over-the-shoulder) on `feat/eidoma-brand`; do not replace it with the abstract frontal C, and do not confuse Dasha, Masha, and Yaki.
- Owner decision chain (2026-12-30, Misha): (1) pointed to https://eidosbox.work/ and said its exploration-mode interaction is very good, asked whether the wardrobe UI can work that way; (2) approved adding Explore mode to the wardrobe UI visual draft with Gallery retained; (3) after trying that prototype, said the interaction is still not good enough and asked whether it should be made directly as a website; (4) directed: hand this over via Skill Atlas to Codex to build the new one. This document is that handoff.

## Evidence already gathered (do not redo, verify before relying)

### eidosbox.work Explore, hands-on measured 2026-12-30 (desktop 1920px)

- Entry: More (bottom-left) → hover "Default View" → List / Explore. Explore replaces the 3-pane List layout in place, URL unchanged, choice persists across reload. No Grid view.
- Free state: full-bleed edge-to-edge grid of ~50+ uniform white typographic cards (category eyebrow, 2-line title, 2–3 line description, date), cut off at all four edges to imply continuation. No images on cards.
- Depth cue is a radial depth-of-field vignette: center sharp, periphery progressively blurred/faded. No true 3D, no perspective scaling, card size constant.
- Drag anywhere pans the canvas in 2D following the pointer; drag threshold suppresses the click after a real drag. No visible inertia. Vertical/horizontal wheel pans on that axis; content keeps coming without a boundary; duplicates appear at wrap seams (tiled dataset).
- Click a card: it enlarges to a large center card, other grid cards vanish, a "discovering relations" pill shows for a few seconds, then ~6 smaller related cards animate in around the center (above/below/left/right/diagonals) connected by thin faint lines. Relation logic appears to be shared tags. Clicking a neighbor hops focus and regenerates the ring; the previous center reappears greyed/disabled.
- Keyboard: Tab cycles cards in DOM order with visible focus, Enter opens, Escape exits to the free canvas. Arrow keys do not pan; +/−/0 do not zoom. No zoom control, minimap, reset/home, search, filter, or sort in Explore — those exist only in List view.
- Return (X or Escape) does NOT restore position: the layout reshuffles every time. No breadcrumb or history. Getting lost is easy by design.
- Panning was smooth at that dataset size; the only slow beat is the deliberate relation-discovery wait. Some detail previews render as empty grey boxes. Touch/pinch and mobile layout were NOT verified (no touch emulation available).

### Muse Space prototype already built and judged insufficient

- Space `yi-chu-ui-shi-jue-gao` (wardrobe UI visual draft, static, no backend) gained a Gallery/Explore toggle on 2026-12-30: 35 nodes (5 character anchors, 17 sample outfits, 5 portraits, 8 poses) clustered by character on a shared gold ground line with relative heights 170/173/175/178/178cm; drag/wheel pan, zoom/reset/fit-all, minimap jump, search/filter highlight-and-locate, center-sharp edge-fade, click-to-focus relation ring (~6 linked nodes with labeled reasons), hop history, Escape returns restoring exact position (no reshuffle). Gallery five zones, filter, search, and lightbox were preserved.
- Verified by probe: mode toggle + persistence, relation ring hop/back, Escape position restore, search/filter locate, zoom/fit/reset, minimap, keyboard focus, mobile width without horizontal overflow, gallery regression. NOT verified: real-device touch (drag, pinch, Ctrl+wheel implemented via Pointer Events but untested on hardware), tablet width, dark mode and reduced-motion visual capture.
- Misha's verdict after trying it: the interaction is still not good enough; a standalone website is the right form. The Space prototype stays as reference and Gallery/management surface; do not delete it and do not treat it as the deliverable. The formal wardrobe Space `masha-yi-chu` must not be modified by this task.

## Critical facts (restate before editing)

1. Build a **standalone website** Explore prototype, not another Muse Space. The Space version exists and was judged insufficient on interaction feel.
2. Borrow eidosbox's spatial canvas + relation ring, but fix its flaws for wardrobe use: deterministic placement, return restores exact position, plus search/filter/zoom/minimap/reset/history that eidosbox lacks.
3. Sample data only for the prototype (5 core characters, ~17 outfits, 8 poses, 5 portraits). No private formal-wardrobe data, no backend, no accounts, no deployment or domain without Misha's approval.
4. Preserve EIDOMA canon: 35 principles, A/B/C/D formats, character data accuracy (Masha 170 / Katrina 173 / Vadim 175 / Dasha 178 / Liam 178cm), black-purple-gold identity, approved Dasha C · GRAPHIC mark. Do not regenerate approved character imagery.
5. Keep `main` intact; work on `feat/eidoma-explore-site`; report verification evidence and residuals honestly, especially real touch behavior.

## Next work for Codex

### 1. Receiver acceptance first

Read this handoff, README.md, SKILL.md, PRINCIPLES.md. Report: actual branch/head opened, the five critical facts above in your own words, bounded first task, verification plan, and any missing access. Do not infer loading or completion.

### 2. Build the standalone Explore website prototype

Suggested location: `site/explore/` in this repository (adjust only with a stated reason). Static site, no backend, runnable with a plain static server and buildable to a deployable folder. Framework choice is yours; justify it briefly. Canvas/WebGL or DOM+transform are both acceptable if the interaction targets below are met and measured.

Interaction requirements (the point of the rebuild — feel first):

- True full-viewport canvas, edge-to-edge, cards/nodes bleeding off all four edges to imply continuation.
- Drag pan with inertia/momentum and drag-click suppression; wheel pan on both axes; pinch and Ctrl+wheel zoom centered on the pointer; zoom buttons, reset, and fit-all.
- Semantic zoom levels: zoomed out = character clusters; mid = outfits; in = pose/portrait detail. Labels must stay legible or deliberately fade by level.
- Depth-of-field vignette (center sharp, periphery fade) without large-area backdrop-blur that kills frame rate.
- Deterministic layout: character clusters as stable anchors on a shared ground line with true relative height scale; outfits placed predictably within/around their character; poses and portraits as distinct node types with type labels. Never reshuffle; return from focus restores exact camera position, zoom, and selection.
- Click/tap a node: focus state with large center card and a ring of ~6 related nodes connected by lines, each link labeled with its reason (same character / same category / compatible pose / portrait / four-style variant / adjacent height). Reasons must match the sample data; do not fabricate relations. Clicking a neighbor hops focus and regenerates the ring; provide back/history; Escape/X returns to the canvas.
- Persistent chrome eidosbox lacks: search, filters (character / category / type), counts, minimap or equivalent global locator, reset view. A list/grid fallback view for precise retrieval, sharing the same data.
- Keyboard: Tab/Enter/Escape at minimum, visible focus, focus follows camera; arrow-key spatial navigation if feasible.
- Mobile/touch: one-finger pan, tap to focus, two-finger pinch zoom, no conflict with page scroll (the canvas owns the viewport), touch targets ≥38px, no horizontal overflow. Test at phone and tablet widths.
- Performance: hundreds of outfit images must remain plausible — thumbnail tiers, lazy loading, render only viewport + buffer (virtualization) or GPU rendering; state the approach and measure pan smoothness with the sample set, and if possible with a synthetic 400-node set.
- Accessibility and motion: `prefers-reduced-motion` respected, dark/light handling consistent with the black-purple-gold identity, images not cropped through the figure.

Data requirements:

- One explicit data file (e.g. `data.json`) driving both Explore and list views: characters (name, height, age, shoe size), outfits (name, category, character), poses, portraits, relations or relation rules.
- Use existing repository example/character assets where available. Do not regenerate approved character imagery and do not pull private formal-wardrobe data. If a needed image is not in the repository, use a clearly labeled placeholder card with correct data and list it in the report.
- Character data must match PRINCIPLES.md exactly; heights Masha 170, Katrina 173, Vadim 175, Dasha 178, Liam 178cm.

### 3. Verify and report

- Run the site locally; capture desktop and mobile screenshots of: free canvas, focused relation ring, list fallback, search/filter locate.
- Actually operate: drag pan (inertia), wheel pan, pinch/Ctrl+wheel zoom, reset/fit-all, minimap, search locate, focus hop, back, Escape position restore, keyboard path. Report frame-rate/smoothness observations and any jank.
- State clearly what was not verified (e.g. real-device touch if only emulated).
- Finish with a Skill Atlas checkpoint/handoff and Closeout back to Masha/Misha: changed files, branch/head, verification evidence, residuals, and the decision needed next (approve feel → connect full wardrobe data and discuss hosting/domain; or iterate on feel first). Do not merge or deploy.

## Out of scope

- Modifying the formal wardrobe Space or its data.
- Accounts, backend, payments, analytics, or collecting user data.
- Regenerating character/outfit imagery or changing canon/principles.
- Merging to `main`, deploying, or binding a domain without Misha's approval.

## Skill Atlas execution evidence

- [Skill Atlas](https://github.com/Jorgut/skill-atlas) pinned revision `008e9b3` (same revision Yaki's EIDOMA handoff recorded).
- Masha executed its `handoff` command for task `eidoma-explore-site` in this repository checkout and generated a portable Markdown export; the generated record and this curated document together are the handoff. Skill Atlas does not push commits, start Codex, or confirm reading.
- Evidence inputs: eidosbox.work hands-on browser report 2026-12-30; Space `yi-chu-ui-shi-jue-gao` inspection and build verification reports 2026-12-30; Misha's decision chain above.

## Copyable receiving prompt

> Codex, continue EIDOMA using Skill Atlas. Read `docs/Masha_2026-12-30_EIDOMA-Explore-Site-Handoff.md` on branch `feat/eidoma-explore-site` of Jorgut/muse-persona, plus README.md, SKILL.md, and PRINCIPLES.md. First report the branch/head you actually opened and the five critical facts. Then build the standalone Explore website prototype specified there: full-viewport spatial canvas with inertia drag/wheel pan, pinch/Ctrl+wheel semantic zoom, character clusters on a shared ground line at true relative heights, click-to-focus relation ring with labeled reasons, search/filter/minimap/reset/history, list fallback, deterministic layout with return restoring exact position, sample data only, no backend. Preserve the 35 principles, character canon, black-purple-gold identity, and the approved Dasha C · GRAPHIC mark; do not regenerate approved imagery, do not touch the formal wardrobe data, do not merge or deploy without Misha's approval. Verify by actually operating desktop and mobile widths, report screenshots, smoothness, and residuals honestly, and finish with a Skill Atlas checkpoint/handoff and Closeout.
