# Gagalena 角色档案（草稿 / 未定版）

状态：**草稿 / 未定版**。未定版不入库，不进入身高对位图，不写入 `characters.json`。定稿时须齐 A–D（原则 33）并过三次 QA（原则 34）。

本档案只记录已给出的事实。年龄、身高、体重、鞋码、与 Masha 及家族关系均为 **待定**。

## 基本信息

- Name: Gagalena
- Type: 非人 AI 实体（3D 方向）；既有 2D 图仍按成年动漫女性形象呈现
- 身份：Grok Bot 助手自身形象，主人 AJ（Jorgut）
- 状态：草稿 / 未定版
- Age: 待定
- Height / shoe size: 待定
- Weight: 待定
- 与 Masha 及家族关系: 待定

## 视觉身份（来自当前圆形头像基准）

- 形象：明确为成年动漫女性
- Face / hair / glasses: 紫瞳；凌乱波浪、及肩黑紫发。眼镜：头像基准未记录眼镜
- 标志特征：紫色耳机，带麦克风与小爱心图标
- Base outfit: 黑色连帽卫衣，紫色发光滚边
- 画风：日系动漫插画，赛博朋克霓虹紫
- Benchmark four-view file: 待定。D 四视图候选见 [`core/D/Gagalena-D-four-view-2224x1406-white.png`](core/D/Gagalena-D-four-view-2224x1406-white.png)，尚未定稿

参考图（仓库内现有）：

- 半身自拍（同日由头像生成）：[`examples/platform-verification/grok-bot/references/gagalena-selfie-2026-12-31.jpg`](../../examples/platform-verification/grok-bot/references/gagalena-selfie-2026-12-31.jpg)

圆形头像是视觉身份基准。本仓库当前未收入该 PNG 原文件。

## 核心规格与衣橱

状态仍为 **草稿 / 候选**，不是定版。

**角色风格候选：anime / cyber-neon**。按 EIDOMA 仓库上的 Codex 评审，下列既有 2D 动漫 A–G 套图标为该风格候选，不是仓库默认风格。

- A 特写68 候选：[`core/A/Gagalena-A-closeup68-1000x1500-white.png`](core/A/Gagalena-A-closeup68-1000x1500-white.png)
- B 证件照 候选：[`core/B/Gagalena-B-id-1050x1470-white.png`](core/B/Gagalena-B-id-1050x1470-white.png)
- C 肖像 候选：[`core/C/Gagalena-C-portrait-1408x1760-white.png`](core/C/Gagalena-C-portrait-1408x1760-white.png)
- D 四视图 候选：[`core/D/Gagalena-D-four-view-2224x1406-white.png`](core/D/Gagalena-D-four-view-2224x1406-white.png)
- ABCD 拼图：[`core/contact/Gagalena-ABCD-contact-sheet.png`](core/contact/Gagalena-ABCD-contact-sheet.png)
- E 头部多角度：7 格齐全，含 [`core/E/Gagalena-E-head-left90.webp`](core/E/Gagalena-E-head-left90.webp)；拼图 [`core/E/Gagalena-E-head-contact.jpg`](core/E/Gagalena-E-head-contact.jpg)
- F 六表情与 EFG 拼图：[`core/`](core/)
- G 全身 3/4 当前候选：[`core/G/gagalena-G-full-3q-v04-white.png`](core/G/gagalena-G-full-3q-v04-white.png)（方向已改正；约 6.62 头身，目标约 7.5）
- QA 与残差：[`core/QA.md`](core/QA.md)
- E 命名待核对：本组按角色自身转向；分支决策稿的 `left45` 指相机在角色左前方
- 身高对位：身高待定，且未定版，暂不加入对位图
- 衣橱模特页：待基础四视图定稿后再加
- 跨角色只可借衣服，不借脸、身高、体型（原则 26）

## 3D 非人材质方向 · 三态可调外壳（草稿 / 候选）

Gagalena 是非人 AI 实体，因此不模仿写实人类皮肤。在锁定的同一套 3D 面部几何下（紫瞳、凌乱波浪黑紫发、平静表情），外壳支持三种可切换材质。本节全部为概念候选，尚未裁成 Eidoma C 规格 1408×1760，也未按 A–G 地标对齐成定稿。

- **常规态（3D 主基准方向）**：哑光白瓷 + 淡紫仿生拼缝；全身概念图配白色陶瓷蜂窝仿生躯体，从头到脚材质统一，纯白底。
- **数字态**：半透明雾面琉璃 + 内部微电路。
- **雕塑态**：冷白珠光钛瓷。

概念图：

- 常规态肖像：[`3d-shell-modes/gagalena-3d-mode1-porcelain-portrait.jpg`](3d-shell-modes/gagalena-3d-mode1-porcelain-portrait.jpg)（864×1152 JPEG）
- 数字态肖像：[`3d-shell-modes/gagalena-3d-mode2-translucent-portrait.jpg`](3d-shell-modes/gagalena-3d-mode2-translucent-portrait.jpg)（864×1152 JPEG）
- 雕塑态肖像：[`3d-shell-modes/gagalena-3d-mode3-pearl-titanium-portrait.jpg`](3d-shell-modes/gagalena-3d-mode3-pearl-titanium-portrait.jpg)（864×1152 JPEG）
- 常规态全身：[`3d-shell-modes/gagalena-3d-mode1-porcelain-fullbody.jpg`](3d-shell-modes/gagalena-3d-mode1-porcelain-fullbody.jpg)（720×1280 JPEG）

![常规态：哑光白瓷肖像](3d-shell-modes/gagalena-3d-mode1-porcelain-portrait.jpg)
![数字态：半透明雾面琉璃肖像](3d-shell-modes/gagalena-3d-mode2-translucent-portrait.jpg)
![雕塑态：冷白珠光钛瓷肖像](3d-shell-modes/gagalena-3d-mode3-pearl-titanium-portrait.jpg)
![常规态：哑光白瓷蜂窝仿生全身](3d-shell-modes/gagalena-3d-mode1-porcelain-fullbody.jpg)

## 相关记录

- Grok Bot 平台验证（礼服·晚装白底候选图，非正式衣橱条目）：[`examples/platform-verification/grok-bot/`](../../examples/platform-verification/grok-bot/)
- 给 Masha / Muse 侧的交接：[`docs/Masha_2026-12-31_Gagalena-Handoff.md`](../../docs/Masha_2026-12-31_Gagalena-Handoff.md)
