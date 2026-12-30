# EIDOMA — Brand foundation v0.2

**Name:** EIDOMA (E-I-D-O-M-A). Previously known as Muse Persona.

**Pronunciation:** eye-DOH-ma (working English pronunciation). A coined name inspired by Greek *eidos* (form) and *soma* (body); it is not an original Greek word.

**Positioning:** A cross-platform design system for consistent, embodied AI characters.

**中文定位：** 面向跨平台的 AI 角色形象与具身交互设计体系。

**Working tagline:** Give intelligence a form.

## What EIDOMA is

EIDOMA is the character identity, asset and design layer, not a replacement for the underlying AI assistant. It separates a stable character identity from how an assistant is rendered in different environments. Masha, Dasha and the other established characters keep their own canonical visual identities; Yaki and other mascots remain independent character identities.

| Layer | Scope | Status |
| --- | --- | --- |
| Identity / Persona Canon | Canonical reference images, character registry, portrait standards and consistency QA | Existing workflow; follow [PRINCIPLES.md](../PRINCIPLES.md) |
| Wardrobe and appearance | Outfit assets, controlled changes, transparent outputs, version history | Existing Muse workflow |
| Animated avatars | Action sets, gaze directions, transparent sprites, mascot legibility | Dot proof-of-concept documented in [Yaki branch](https://github.com/Jorgut/muse-persona/tree/feat/yaki-dot-avatar) |
| Desktop companions | Desktop pets and AI mascots; platform-specific adapters | Research / roadmap; do not imply Codex deployment |
| Spatial companions | Mobile AR, spatial headsets, future display hardware | Research / roadmap; true holographic hardware is distinct from phone AR |

The existing [persona taxonomy research](https://github.com/Jorgut/muse-persona/blob/feat/yaki-dot-avatar/docs/PERSONA_TAXONOMY.md) is an independent branch; neither assets nor release status should be inferred from this brand document.

## Verbal and visual identity

- Display name: **EIDOMA**, uppercase. In prose: EIDOMA.
- Repository and install compatibility: retain `Jorgut/muse-persona` and the existing skill identifier `muse_persona` until a deliberate migration with the receiving agents.
- Wordmark direction: geometric, contemporary, approachable; test the six letters as a balanced text-only mark before developing an icon. Avoid making the letters read as the generic word AI or a specific platform name.
- Approved character-mark direction: **Dasha C · GRAPHIC** (original three-quarter over-the-shoulder black-and-white mark), selected on 2026-12-30. See [editable artwork, transparent PNGs and size proof](../assets/brand/eidoma/dasha-c-graphic/README.md). Do not confuse it with the later ultra-minimal frontal C concept, which was not selected.
- Wordmark typography, final palette, typography system and any platform-specific launcher packaging remain unapproved. The character mark may represent EIDOMA, but is separate from the switchable in-app avatars and animated companion runtime; no Dasha canon or Yaki avatar changes.
- Use the EIDOMA name consistently on new brand-facing documentation and demos while preserving historical release notes, original artwork, source references and the old installation path.
- This is an approved project name direction, not a claim of trademark registration or a commercial-use clearance.

## Migration checklist

1. Update brand-facing README and skill introduction on this branch; retain the existing executable skill name and installation instructions.
2. Have Muse and Codex review the change and confirm their compatibility before changing repository URLs or identifiers.
3. Preserve the approved C character mark, develop a small-size optical variant for 16–24 px, then review wordmark, lockups and design tokens separately.
4. Synchronize approved materials to the existing character and adapter workflows without rewriting or deleting canonical source assets.
5. Verify public-facing pages and installation paths when an actual release or migration is scheduled.

This document does not change the character creation rules in `PRINCIPLES.md`, nor authorize a new model, asset regeneration, deployment or platform migration.
