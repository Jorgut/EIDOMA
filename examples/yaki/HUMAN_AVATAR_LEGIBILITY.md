# Human avatars in ChatGPT Dot: creation succeeds, small-size legibility is a separate challenge

**Field note · 2026-12-29 · ChatGPT for iOS avatar settings**

## What we observed

Earlier Muse Persona experiments successfully created and used several original, full-body human character variants as custom Dot avatars. The following authentic, owner-supplied screenshot shows the iOS avatar selector populated with the previous human designs and the Yaki white-yak mascot. The rose-haired human is selected in the preview; the screenshot does not establish whether the confirmation button was subsequently pressed or how every animation performs in the live conversation.

<img src="evidence/ios-custom-avatar-selector.png" width="370" alt="Actual iOS ChatGPT avatar settings showing four human custom avatars and Yaki in the same selector">

[Original screenshot (942 × 2048 PNG)](evidence/ios-custom-avatar-selector.png). The image is unchanged; its SHA-256 is `c0f9091fa3db23478795c2c02cf2d5911234f0dacdb18f6c699b3470aae576df`.

The human silhouettes are visible and the custom entries exist. However, at the small display scale the face, glasses, hair texture, costume construction and other fine features are difficult to distinguish. Yaki's larger face, broader silhouette and simple high-contrast facial landmarks are much easier to recognize at approximately the same displayed figure height. This is a **presentation/legibility limitation**, not a failure to create human avatars, and not evidence that ChatGPT prohibits human characters.

### An illustrative measurement from the screenshot

A simple background-contrast pixel mask, restricted to the interiors of the five visible custom cards, gives these approximate character bounding boxes. Numbers refer to the original screenshot's raster pixels, not iOS points or an official UI size specification. Faint antialiased edges may be excluded by the mask.

| Visible custom variant | Approx. silhouette width | Approx. silhouette height |
|---|---:|---:|
| Yaki | 142 px | 200 px |
| Rose-haired resort outfit (selected preview) | 70 px | 212 px |
| Rose Noir Evening | 66 px | 212 px |
| Rose Noir Couture | 59 px | 212 px |
| Classic secretary | 64 px | 211 px |

The measured mascot is roughly twice as wide as the human silhouettes while of similar height. Width alone does not measure image sharpness, but it illustrates why the compact mascot can allocate more of its limited screen area to recognizable features.

## Why this happens

1. **Fixed raster budget.** In the validated v2 adapter, a single sprite cell is 192 × 208 pixels (8 × 11 atlas, 1536 × 2288). This is the tested asset format, not a claim about the app's on-screen rendering size. The client shows a much smaller representation in some contexts; increasing the resolution of the four-view source alone cannot restore details lost during sprite conversion or display scaling.
2. **Full-body proportion and fit.** A natural adult human is often about 7–8 heads tall. If the figure fills 180 pixels of a sprite cell, for illustration the entire head would be only about 23–26 pixels high before any further client scaling. Eyes, frames and expressions occupy only a fraction of those pixels. A narrow standing figure also leaves more lateral space unused. Animation margin and consistent baseline requirements further limit usable area.
3. **Character design and visual hierarchy.** Fine realistic textures, thin accessories, subtle gradients and layered clothing are more vulnerable to downsampling. A compact mascot with a relatively large head, strong silhouette and clear eye/nose landmarks remains identifiable at a distance, even though detail quality at the original size may be comparable.

We observed the result in the iOS selector; exact runtime render size, sampling/filtering, other device layouts and the relative contribution of app-side processing are not independently established. This is not a claim that every human avatar will be unclear or that the underlying service has a universal rendering bug.

## Design recommendations for platform adapters

- Preserve the original character and wardrobe in high-resolution canonical assets. Create an explicitly labeled, separate **small-display variant** instead of changing the identity or garment record.
- For a full-body variant, maximize the safe silhouette area while preserving the agreed proportions, motion clearance and shared baseline. Use a readable hairstyle/glasses outline, stronger major color separation, simplified micro-detail and consistent expressive landmarks.
- Consider a stylized compact human character with a larger head, or a knee-up / portrait variant only if the target surface and requested motion support it. A tighter crop trades away visible clothing, legs and full-body animation. Do not silently replace an approved full-body look.
- For mascots such as Yaki, prioritize the silhouette, proportion and a few distinctive features. Keep the same character across all action and gaze states.
- Review at actual target scale, not only at an enlarged source preview. As a repeatable preflight, simulate 48, 64, 96 and 128 pixel figure heights without changing the canonical art, then verify in the real iOS/desktop UI. These test sizes are recommendations, not documented product dimensions. Check identity, eye direction, silhouette, recognizability, clipping and animation; record both file validation and real surface readback separately.
- If the UI offers no larger avatar mode, the useful solution is a display-optimized derivative, not simply pushing a higher-resolution source through the same fixed sprite format. A native platform option to enlarge the role or offer a portrait-focused mode would be a useful product improvement, if supported in a future version.

## 中文摘要

我们之前已成功制作并使用多个真人比例的动态角色，这张实际 iOS 设置界面证明这些自定义角色可以显示。问题不是「不能制作人形」，而是**完整人形的头身比与当前小尺寸动态头像的显示空间不匹配**：相同身高下，人形约 59–70 px 宽，Yaki 约 142 px 宽；人形的脸、眼镜与服装细节被分配到更少的像素，缩小后辨识度自然降低。Yaki 的大头比例、宽轮廓、高对比五官更适合宠物尺寸。建议保留原角色与衣橱的高保真版本，独立制作小尺寸适配版本并实际验收；不要把尺寸与辨识度问题误判为模型不能生成真人，也不应借此更改原角色身份。

Related: [Yaki verified deployment case](README.md) · [Optional platform adapter](PLATFORM_ADAPTER.md).
