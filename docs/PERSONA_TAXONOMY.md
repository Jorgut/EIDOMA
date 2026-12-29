# Muse Persona — AI character taxonomy and spatial roadmap

**Status:** research / product direction · 2026-12-29. This document does not introduce a new implementation or imply that untested platforms are supported. The existing character identity and wardrobe principles remain the canonical rules.

## 1. Vocabulary / 术语体系

| Concept | 中文 | What it describes |
|---|---|---|
| Digital Persona | 数字人格 / 角色身份 | A durable identity: character appearance, name, voice, personality, behavior and preferences. An identity need not have a visual representation. |
| Animated Avatar | 动态虚拟形象 | A visual representation with motion or expressions, whether a human, animal or abstract figure. Can be a sprite, Live2D model or real-time 3D rig. |
| Desktop Pet | 桌面宠物 | A small persistent character in a desktop workspace, typically with idle, movement and touch reactions. May be scripted or AI-powered. |
| AI Mascot | AI 吉祥物 | A deliberately recognizable character representing an AI product or agent, such as Yaki, often optimized for small UI sizes and task-state feedback. |
| AI Companion | AI 数字伙伴 | A conversational character or assistant with a continuing interaction experience; may have voice, memory and emotional or behavioral responses. |
| Embodied AI Agent | 具象化 AI 智能体 | An agent whose actions are represented in a body or situated interface. In academic contexts, embodied AI often refers to agents that perceive and act in physical or simulated environments; the visual avatar alone does not make an AI embodied or autonomous. |
| AR Avatar | 增强现实角色 | A virtual character anchored in the user's observed physical surroundings through a tracked camera or display. |
| Spatial AI Companion | 空间 AI 伙伴 | A proposed product direction: a persistent AI character situated in a 3D environment, with spatial presence and interaction, distinct from a decorative model or overlay. |
| Embodied AI Persona | 具象化 AI 人格角色 | Suggested **project-level umbrella term**, not an established industry standard: consistent persona identity, visual embodiment, interaction, and optional authorized agent execution across surfaces. |

These concepts are overlapping dimensions, not mutually exclusive product categories. Yaki can be an animated avatar, mascot, and desktop pet; a human character like Dasha can be an animated avatar and potentially a companion. An AI mascot that shows work states need not execute work itself.

## 2. Separate the identity from the embodiment

Use a shared identity/reference layer (canonical four views, approved outfits, voice/personality metadata where authorized, and provenance) plus a target-specific presentation adapter:

- **2D dynamic sprite:** compact identity, transparent frames, actions and gaze, small-size visual QA (e.g. ChatGPT Dot).
- **2D deformable model:** layered character with rig/deformation, expressive eyes, gestures, lip sync (e.g. Live2D-compatible pipelines).
- **Real-time 3D avatar:** a genuine mesh, materials, rig, animation and expressions; e.g. VRM or glTF-compatible delivery where supported. Likeness, wardrobe accuracy and behavior are separate acceptance gates.
- **Spatial interface:** real-world surface placement, 3D scale, camera-relative perspective, occlusion and interaction (see below).
- **Agent integration:** tool access, planning, state feedback, permission and progress reporting. Keep identity, surface selection, voice, memory and action authorization independently verifiable. No visual format grants tool access.

Maintain one high-fidelity canonical character identity, not one compulsory format. Use derivatives with documented mappings and acceptance tests. Do not overwrite an approved source with a smaller display derivative or assume that all platforms import the same file.

## 3. Reference landscape (public product documentation)

| Product | Relevant direction | Evidence / boundary |
|---|---|---|
| ChatGPT Dot / Codex Work | Animated avatar, mascot, pet | [Yaki case](../examples/yaki/README.md) verifies Dot activation; Codex/Work library visibility, not active selection. [Human-avatar legibility test](../examples/yaki/HUMAN_AVATAR_LEGIBILITY.md). |
| Meta Muse / Grok | Character or companion presentation | Relevant comparison platforms based on project discussion; no new import or runtime capability verified here. |
| Replika | 3D companion and wardrobe | [Official update](https://replika.com/blog/replika-2-0-on-the-web). |
| Project AIRI | Open-source companion, Live2D and VRM research | [Official repository](https://github.com/moeru-ai/airi). |
| Utsuwa | VRM companion with voice, expressions and tools | [Official documentation](https://docs.utsuwa.ai/docs/overview/introduction). |
| Masko Agent | Desktop mascot linked to agent states | [Official site](https://masko.ai/agent). Third-party adapter, not native custom-avatar support in every connected agent. |
| Claude Code Buddy | Native virtual pet in Code | [Official documentation](https://code.claude.com/docs/en/buddy). Seasonal feature; arbitrary user asset import not established. |
| Razer AVA | Desktop / hologram-style physical companion display | [Official product page](https://www.razer.com/ai/razer-ava-holo). Hardware/display integration and final feature availability require independent verification. |

These are research candidates; the links are public-source evidence, not a compatibility certification or permission to upload any character externally.

## 4. Future direction: Spatial AI Companion / 空间 AI 伙伴

**Goal:** move beyond an avatar that only occupies a small 2D tile, toward a recognizable character that appears situated in the user's surroundings. For example, Yaki appears on a desk and can be viewed from different angles while retaining its identity, or an approved 3D Dasha appears in a room at a chosen scale.

Distinguish three display modes:

| Surface | Approach | Actual capability versus future intent |
|---|---|---|
| iPhone / iPad AR | ARKit + RealityKit, or initial USDZ AR Quick Look | Device camera and tracked surfaces can place and render virtual models in the real environment on the screen. This is AR, not a naked-eye hologram. |
| Spatial headsets (e.g. Apple Vision Pro) | visionOS / RealityKit spatial rendering | A virtual character can occupy a 3D place in a mixed-reality view. Evaluate device-specific anchoring, occlusion and interaction; no implementation yet. |
| Dedicated hologram-style or volumetric hardware | Separate display adapter; optical/display constraints specific to hardware | A character might appear within an external display or volume. Do not conflate marketing use of "hologram" with true free-space volumetric projection, or assume an ordinary iPhone projects an image into mid-air. |

### Proposed validation stages — not committed development

1. **AR visual feasibility:** start with an approved character, build a separate genuine 3D asset (e.g. a Yaki mesh) and export USDZ; test scale, ground anchoring, 360° model inspection and identity in an iPhone AR Quick Look session. An existing 2D sprite atlas or four-view picture is not a 3D model.
2. **Real-time spatial presence:** use ARKit/RealityKit for idle, gaze, turn, wave and reaction states, spatially coherent shadows and appropriate occlusion. Keep animation and physical anchoring independent.
3. **Spatial companion interaction:** add authorized conversational voice, gaze and gestures, user control, and safe permission boundaries for any agent actions. Do not claim a real conversation or persistence without runtime testing.
4. **Additional displays:** investigate visionOS and external hologram-style hardware only after portable 3D model and animation acceptance. Publish device-specific results, not a universal interoperability claim.

Sources: [Apple RealityKit](https://developer.apple.com/documentation/RealityKit), [ARKit 3D placement](https://developer.apple.com/documentation/arkit/placing-objects-and-handling-3d-interaction), [Apple Quick Look gallery](https://developer.apple.com/quick-look-gallery/), [Apple augmented-reality design guidance](https://developer.apple.com/design/human-interface-guidelines/augmented-reality).

## 5. Instructions for Muse and other agents

When reading this branch, use the vocabulary to classify the request and choose a platform adapter. First apply the canonical SKILL.md and PRINCIPLES.md: preserve identity, user selections, wardrobe provenance and consent boundaries. Distinguish static design, asset creation, validation, actual registration, activation and live interaction. Treat future directions as optional research, not work to execute without the user's request. Ask only when a target platform or consequential next step needs clarification. Do not auto-change an existing role, deploy to a new surface, or upload user reference images to an external service merely because this document describes an option.

**中文总结：** Muse Persona 不只是一套衣橱，也可以是跨平台数字人格与角色适配体系。保留高保真的身份基准；桌面宠物、吉祥物、动态头像、三维伴侣及空间 AI 伙伴是不同的呈现与交互方向。当前明确验证的是 Dot 的 Yaki 及人形头像试验；AR、visionOS、全息显示是未来研究方向，并非已有功能。
