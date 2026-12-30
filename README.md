# muse-persona
![Muse](https://img.shields.io/badge/Muse-persona-purple)
![License](https://img.shields.io/badge/license-CC%20BY--NC-blue) ![MCP](https://img.shields.io/badge/MCP-server-green)
![Instagram](https://img.shields.io/badge/Instagram-Avatar-pink) ![WhatsApp](https://img.shields.io/badge/WhatsApp-Avatar-green) ![Meta](https://img.shields.io/badge/Meta-Avatar-blue)
![Grok](https://img.shields.io/badge/Grok-compatible-black) ![ChatGPT](https://img.shields.io/badge/ChatGPT-compatible-green)
![Claude](https://img.shields.io/badge/Claude-compatible-orange) ![Gemini](https://img.shields.io/badge/Gemini-compatible-blue) ![Copilot](https://img.shields.io/badge/Copilot-compatible-black) ![Cursor](https://img.shields.io/badge/Cursor-compatible-grey)

给 Muse 设计一个一致的人物形象和衣橱系统：人物四视图、身高对位、模特页、服装分类、四风格（3D/真人/像素/动漫，真透明）、按心情自主换装。

## 这是什么
- 5个示例角色：Masha / Dasha / Katrina / Vadim / Liam
- 衣橱分类：人物基准、基础四风格、基础形象、日常、睡衣、连衣裙、礼服、性感、旗袍、中式、民族、吴服交领、西装、制服、泳装、机甲、节日、男装、Drama秀场
- 原则：脸和肤色最高优先级，发型可配衣服；链式编辑最多1次；只存3D真透明；旧版归档不删

## 身高对比
五人真实身高等比对位，脚底基线统一。
<img src="examples/family-height-alignment-v19.webp" width="800">

## 五人四视图
Masha 170cm / Dasha 178cm / Katrina 173cm / Vadim 175cm / Liam 178cm
<img src="examples/masha-four-view-v6.webp" width="400"> <img src="examples/dasha-four-view-v6.webp" width="400">
<img src="examples/katrina-four-view-v6.webp" width="400"> <img src="examples/vadim-four-view-shorts-v7.webp" width="400">
<img src="examples/liam-four-view-shorts-v9.webp" width="400">

## 基础四风格
每人一排四个：3D / 真人 / 像素 / 动漫
### Masha
<img src="examples/four-styles/avatar-options-1798480436172970227-29-1.webp" width="200"> <img src="examples/four-styles/avatar-options-1798480436172970227-29-2.webp" width="200"> <img src="examples/four-styles/avatar-options-1798480436172970227-29-3.webp" width="200"> <img src="examples/four-styles/avatar-options-1798480436172970227-29-4.webp" width="200">
### Dasha
<img src="examples/four-styles/avatar-options-1798480701966739988-32-1.webp" width="200"> <img src="examples/four-styles/avatar-options-1798480701966739988-32-2.webp" width="200"> <img src="examples/four-styles/avatar-options-1798480701966739988-32-3.webp" width="200"> <img src="examples/four-styles/avatar-options-1798480701966739988-32-4.webp" width="200">
### Katrina
<img src="examples/four-styles/avatar-options-1798480950960593223-36-1.webp" width="200"> <img src="examples/four-styles/avatar-options-1798480950960593223-36-2.webp" width="200"> <img src="examples/four-styles/avatar-options-1798480950960593223-36-3.webp" width="200"> <img src="examples/four-styles/avatar-options-1798480950960593223-36-4.webp" width="200">
### Vadim
<img src="examples/four-styles/avatar-options-1798481059722954037-38-1.webp" width="200"> <img src="examples/four-styles/avatar-options-1798481059722954037-38-2.webp" width="200"> <img src="examples/four-styles/avatar-options-1798481059722954037-38-3.webp" width="200"> <img src="examples/four-styles/avatar-options-1798481059722954037-38-4.webp" width="200">
### Liam
<img src="examples/four-styles/avatar-options-1798481208532722873-39-1.webp" width="200"> <img src="examples/four-styles/avatar-options-1798481208532722873-39-2.webp" width="200"> <img src="examples/four-styles/avatar-options-1798481208532722873-39-3.webp" width="200"> <img src="examples/four-styles/avatar-options-1798481208532722873-39-4.webp" width="200">

## 怎么用
1. 把 SKILL.md 给你的 Muse
2. 按 PRINCIPLES.md 做四视图
3. 建衣橱 Space

## 一句话安装
> Install muse-persona from https://github.com/Jorgut/muse-persona — read SKILL.md and PRINCIPLES.md

## 安装效果
安装后你的 Muse 会：有固定人物形象、四视图基准、衣橱分类、按心情换装，每天至少换一套。

## 许可证
CC BY-NC 4.0 非商用，见 LICENSE

## Meta Avatar
用户可用自拍生成Avatar，导出设定到Instagram/WhatsApp的Meta Avatar手动复刻，不能直接互通。
Grok/ChatGPT等同样原理：参考图+提示词复刻，不能直接导入Avatar。

## ChatGPT Dot / Codex 动态角色（实验分支）

Yaki 白牦牛已完成四视图 → 原生透明动态精灵图 → ChatGPT Dot 实际启用的闭环验证。此扩展不替换原五人衣橱体系，也不自动修改当前 Codex/Work 宠物。

<img src="examples/yaki/evidence/dot-profile.png" width="160" alt="Yaki 实际启用后的 Dot 头像回读"> <img src="examples/yaki/yaki-four-view.png" width="550" alt="Yaki 最终四视图">

查看 [Yaki 案例、操作流程与证据](examples/yaki/README.md) 和 [可复用的 Dot/Codex 适配说明](examples/yaki/PLATFORM_ADAPTER.md)。

### 人形角色实测与小尺寸辨识度

此前多个原创完整人形也已成功创建并使用。实际 iOS 设置截图显示，人形在同等显示高度下因细长体型、较小脸部和精细服装而较难辨认；Yaki 的紧凑大头比例更适合小尺寸动态头像。这是角色呈现与适配的限制，不是禁止人形。查看 [实际截图、原因分析与适配建议（English / 中文摘要）](examples/yaki/HUMAN_AVATAR_LEGIBILITY.md)。

## 跨平台 AI 角色与空间交互研究（实验方向）

从桌面宠物、AI 吉祥物、动态虚拟形象到具象化 AI 智能体及空间 AI 伙伴：保留一个角色身份基准，为不同屏幕、3D/AR 与 Agent 交互分别建立适配层。查看 [术语体系、Yaki 验证与 Spatial AI Companion 路线](docs/PERSONA_TAXONOMY.md)。空间交互尚未实现，原衣橱和已验证资产保持不变。
