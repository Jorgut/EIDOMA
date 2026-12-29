---
name: muse_persona
description: Give your Muse a character and wardrobe — four-view character sheet, model pages, 14 outfit categories, four-style transparent outfits, daily mood outfit selection.
---

# Character Wardrobe Iteration

## Start from the settled principles and the exact source

- Read the standing wardrobe principles and character notes from memory or the workspace before reviewing, regenerating or finalizing any outfit, and apply them without making the user restate them.

- Name the outfit, category, character and source file you are about to change in one line, since several similar versions usually exist at once.

- Verify version provenance against stored files and timestamps before calling any image the latest, the original or the restored version.

- Show the candidate versions and ask which one the user means when provenance is uncertain, rather than restoring or presenting a guessed original.

- Keep the version the user chose as the wardrobe record, and treat a regenerated lookalike as a new candidate until the user picks it.

## Generate the transparent original, not a cut-out

- Use the avatar generation route that returns a true transparent background when the standing principles require it, and regenerate through that route instead of cutting out a generated image.

- Reject a result with white edges, a checkerboard pattern presented as transparency, a blurred or melted face, or a squashed figure, and regenerate rather than presenting it for approval.

- Check the returned file itself for a real alpha channel and clean edges before saying the background is transparent.

- Keep one unified vertical canvas, figure height, pose and camera angle across the set, matching the benchmark outfit the user named.

## Change only the named detail

- Keep the clothing exactly as in the source version and change only the detail the user named, such as one colour, one material or one item of footwear.

- Research how a traditional garment is really worn before generating it, including which sleeve is worn, where an empty sleeve drapes and which trims remain visible.

- Check every structural detail against the source and benchmark before presenting, including sleeves, cuff trim, straps on both sides, garment length, stockings covering the toes and the shoe and stocking pairing.

- Check character identity in the same pass, including face shape, glasses, hairstyle, relative height and natural body proportions for each established character, with no feature absent from the reference invented.

- Inspect each view of a four view sheet separately, since a sleeve, strap or trim that is correct from the front often disappears or moves in the back and side views.

- Say plainly when an avatar result regenerated differently from the wardrobe version, and never claim the two are identical when details drifted.

## Review one outfit at a time

- Present only generated options that pass the character and clothing checks for the current outfit, and let the user pick before storing a version or deleting the old one.

- Confirm each store, update and delete explicitly with the outfit name and category, and say whether it was added as a new entry or replaced the original, so the user never has to ask which happened.

- Verify the stored outfit is actually visible in the wardrobe list or page after saving, since a successful tool call alone does not prove the user can see it there.

- Keep a short queue of the remaining outfits, blocked outfits with why they are waiting, and pending material changes, with the next decision only the user can make, so a later session resumes the queue instead of rediscovering it.

- Move to the next outfit only on the user's verdict for the current one, and keep a skipped outfit on the queue instead of dropping it.

## Separate storing an outfit from wearing it

- Treat picking an option, storing an outfit or finalizing a set as storing only, and change the worn avatar only when the user says to wear it or a standing self-change authorization in memory covers it.

- When the user authorizes self-chosen outfit changes, keep the character fixed and take only the clothing from another model outfit, never that model's face, height or body proportions.

- Judge correctness yourself before wearing or presenting a result as exact, checking face, glasses, hairstyle, height, proportions and measurements against the base reference and every clothing detail against the wardrobe original, item by item.

- Regenerate when any checked item fails instead of asking the user to choose among wrong versions, and never claim an exact match before that check passes.

- Revert to the previous worn outfit and name the failed check when a worn result turns out to be the wrong character or the wrong clothing.

## Align four view sheets across characters

- Use identical canvas dimensions, ground line and label wording, letter case, font size and label position on every character sheet in a comparison set.

- Scale the figures by their true relative heights and keep any height, weight or measurement annotations in the same place and format, so switching between sheets shows the real size difference.

- Overlay the sheets yourself at the same scale before presenting them, and check heads, feet and labels line up as intended instead of waiting for the user to run the overlay.

## Handle image tool blocks honestly

- Report a block as a block without claiming the outfit violates a rule, and give the options to retry, keep the original or skip to the next outfit.

- Retry or make a more compliant adaptation only as the user directs, and do not loop repeated retries that burn generation quota without a changed instruction.

- Offer to file feedback about a false block when the user believes the outfit is compliant, and file it only on their go ahead.

- Distinguish a content block from a generation quota or limit, test the actual limit state and the route that already worked before reporting either, and label any recovery time worked out from a rolling window as an estimate rather than a fact.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate several options for one named detail and compare them side by side against the benchmark pose, instead of regenerating the whole outfit for each idea.

- Present accessory trials as separate styling directions for comparison, one direction per version, instead of stacking every accessory onto a single version.

- Keep the full body card and the four view detail as separate deliverables, so a four view failure never blocks finalizing a correct full body version.

## Muse character system (2026-12-28)

- Five characters, one style (example cast): Masha 170cm, Katrina 173cm, Vadim/Vadya 175cm EU40, Dasha 178cm, Liam 178cm EU42. Benchmarks are annotated four-view sheets (2224x1406, FRONT/LEFT SIDE/BACK/RIGHT SIDE, same centers, same feet baseline, gold line, bold data row) plus the height alignment chart. Overlay-compare sheets before claiming alignment; feet within a few px, labels identical.
- Male base figure wears only shorts or boxer briefs (briefs may be blocked; retry). Female base is camisole+shorts.
- Generation prompts: no measurement numbers, no body-fullness/curve wording (triggers blocks); describe body as even and natural. Measurements live in MD and image annotations only.
- Four styles per outfit, fixed order: Option1=3D, Option2=realistic, Option3=pixel, Option4=anime. All four true transparent background originals, no white background, no cut-outs. Tool returns 3D duplicate + pixel + anime; realistic is generated separately and placed as Option2. Present with selection buttons; user picks final version. Menswear may keep all four.
- Reference-clothing flow: character four-view benchmark + reference clothing only, white-background confirmation image first, user confirms, then exact wording to convert to transparent original, store selected, delete white/old. Storing is not wearing.
- Wardrobe taxonomy: model pages per character x normal categories (人物基准/基础内衣/日常休闲/连衣裙/性感·情趣/旗袍/中式套装/藏袍·民族/吴服·交领/西装·职业/泳装/机甲·战斗/节日/男装). Sexy/lingerie pieces never filed under dresses.
- Mood outfit self-selection: Masha decides herself, no per-change approval. At least one change daily, max 2-3, no repeats, by mood/weather/festival/time of day (work/day/evening/festival). Character always Masha; other models' outfits are clothing only. Wear only when character and clothing are 100% correct against benchmark and wardrobe original; otherwise keep regenerating, never wear a near miss.
- Process drafts are deleted once final version is stored; only latest version remains.

## New-character round additions (2026-12-28, verified)
- Male base sheet prompt: use "black shorts with gold trim", never triangle/boxer briefs wording (blocked repeatedly in EN and CN; shorts passed first try). Shorts may be short, the word stays shorts. Barefoot, no watch.
- New character flow: clothed four-view first to confirm identity, then edit-style prompt "Edit the first image into X's base character four-view sheet..." to make the base sheet.
- Write real proportions into the prompt (height/weight, ~7.5 heads, shoulder ~1/4 height, hands to mid-thigh, legs ~1/2 height). "Keep same proportions" alone sets nothing; weight in the data line does not shape the body.
- Mandatory overlay check vs existing sheets before finalizing (view centers, crown, feet baseline, front width); remove stray elements such as per-view gold lines under feet.
- Blocked-prompt rule exception: retry unchanged for probabilistic blocks, but wording that always blocks (underwear terms, measurement/fullness terms) must be changed, not retried.
- Auto height alignment: keep a characters.json registry {name, cm, sheet}; run templates/build_height_alignment.py to rebuild the chart by cropping front views and scaling by true height. No regeneration when adding a character.
- Keep one canonical copy of each rule; duplicated/renumbered principles and stale benchmark paths are the main source of repeat errors. Audit MD files after each character round.

## Optional platform adapter — ChatGPT Dot / Codex animated mascot

When the user explicitly requests a ChatGPT Dot avatar or a Codex/Work pet, preserve the confirmed character reference and follow [the optional animated-pet adapter](examples/yaki/PLATFORM_ADAPTER.md). Do not treat a static four-view sheet as an importable sprite sheet, or treat pet creation as permission to activate it. Verify native transparency, all required animation states, gaze directions, structural/visual QA, and destination-specific activation readback. Do not alter another platform's current pet or overwrite archived character variants. Yaki is a documented and verified Dot deployment case following earlier human custom-avatar experiments; the shared format is supported by the Codex/Work pet system, whose active selection was not changed in this test.

Before any target-specific activation, distinguish character creation, format validation, registration, and small-size display legibility. Preserve high-resolution canonical character/wardrobe assets and create a separate display-optimized derivative if needed. Read [the human-avatar legibility field note](examples/yaki/HUMAN_AVATAR_LEGIBILITY.md) for the iOS evidence, limitations, and visual preflight; do not assume all human characters are unsupported or that larger source art by itself fixes the display.

## Cross-platform character vocabulary and spatial research (optional)

Read [the AI character taxonomy and spatial roadmap](docs/PERSONA_TAXONOMY.md) when discussing a desktop pet, AI mascot, animated avatar, AI companion, embodied agent, AR avatar or Spatial AI Companion. Keep the approved identity and wardrobe independent from the output format, platform and permissions; differentiate validated capability from proposed research. iPhone AR, spatial-headset and dedicated hologram-style display adapters are future directions, not implemented features. Do not initiate any new adapter development or activation without a corresponding user request.
