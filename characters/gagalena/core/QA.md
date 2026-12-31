# Gagalena 核心规格 QA（草稿 / 候选）

日期：2026-12-31  
状态：**草稿 / 候选**，不是定版。角色仍为未定版，不入库为定稿，不进入身高对位图。

本目录收入 A–D 白底候选、E/F/G 扩展候选，以及拼图。全部为候选，待确认。

## A–D 量测摘要

A–D 本轮生成 2 次，无拦截。

| 项 | 实测 | 目标 / 说明 |
| --- | --- | --- |
| C 肖像 | 1408×1760；下巴 y≈940；中心 x≈704 | 下巴目标 945，偏差 −0.28% |
| A 特写68 | 头顶 3.53% / 下巴 71.07% / 头高 67.53% | 目标 3.5% / 71.5% / 68% |
| B 证件照 | 头顶 12.04% / 下巴 59.66% / 头高 47.62% | 目标 12% / 60% / 48% |
| D 四视图 | 视图中心 278.5 / 834 / 1389.5 / 1945.5；脚底基线 y≈1139–1140 | 画幅 2224×1406 |

文件检查：A/B/C/D 与 G 为 RGB PNG，无 alpha。E/F 单格为 1050×1470 WebP，无 alpha。

## 残差（如实记录）

- C：吊带被拉长到底边；脸和头发未被拉伸。
- A：两侧头发在画幅边缘被裁切。
- D：正面约 6.6 头身，目标约 7.5 头身。
- 无真透明版本。生成器不返回 alpha；未做假抠图。
- E/F：由小头源图放大，画面偏软。
- E：`left90` 缺失，未用镜像补齐。现有格为 front、right45、right90、right135、left45、left135。
- G：身体转向角色自身右侧，规格要求转向自身左侧。v02 重试出现同一错误，已否决；当前仍保留 v01。
- G：规格中的换装测试与视频导出测试未跑。
- 脸部光线与霓虹头像基准不同。

## E / F / G 规格来源

E/F/G 按分支 `feat/eidoma-explore-site` 的 `docs/EIDOMA-EFG-DECISION.md` 执行。该文件不在 `main` 上。详细英文过程记录见 [EFG-QA-REPORT.md](EFG-QA-REPORT.md)。

## 附图

- A：[A/Gagalena-A-closeup68-1000x1500-white.png](A/Gagalena-A-closeup68-1000x1500-white.png)
- B：[B/Gagalena-B-id-1050x1470-white.png](B/Gagalena-B-id-1050x1470-white.png)
- C：[C/Gagalena-C-portrait-1408x1760-white.png](C/Gagalena-C-portrait-1408x1760-white.png)
- D：[D/Gagalena-D-four-view-2224x1406-white.png](D/Gagalena-D-four-view-2224x1406-white.png)
- ABCD 拼图：[contact/Gagalena-ABCD-contact-sheet.png](contact/Gagalena-ABCD-contact-sheet.png)
- EFG 拼图：[contact/Gagalena-EFG-contact-sheet.png](contact/Gagalena-EFG-contact-sheet.png)
- G：[G/gagalena-G-full-3q-v01-white.png](G/gagalena-G-full-3q-v01-white.png)
