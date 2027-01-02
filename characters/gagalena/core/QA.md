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

文件检查：A/B/C/D 与 G 为 RGB PNG，无 alpha。E/F 单格为 1050×1470 WebP，无 alpha。E 现为 7 格齐全，均未镜像。

## E left90（已补齐）

- 文件：[`E/Gagalena-E-head-left90.webp`](E/Gagalena-E-head-left90.webp)，1050×1470
- 量测：发顶 11.97%，下巴约 60%，头高约 48%
- 画面：纯侧面，面向画面右侧，即角色自身左侧
- 残差：为保住完整头发，按发丝外轮廓居中，颈部略偏画幅中心右侧
- 拼图：[`E/Gagalena-E-head-contact.jpg`](E/Gagalena-E-head-contact.jpg)

命名待核对：分支决策稿把 `left45` 定义为相机在角色左前方；本组 E 格按角色自身转向命名，组内一致。两套命名尚未统一。

## G v04（当前候选）

- 文件：[`G/gagalena-G-full-3q-v04-white.png`](G/gagalena-G-full-3q-v04-white.png)，1152×2048
- 方向已改正：躯干、髋、膝、脚尖朝画面右下，即角色自身左侧；脸正对镜头，表情中性
- 量测：头顶 4.98%，底边留白 5.03%
- 残差：约 6.62 头身，目标约 7.5；与 D 正面约 6.6 头身一致
- v01 / v02 / v03 已否决并归档，本目录只保留当前 G
- 换装测试与视频导出测试仍未跑

## 残差（如实记录）

- C：吊带被拉长到底边；脸和头发未被拉伸。
- A：两侧头发在画幅边缘被裁切。
- D：正面约 6.6 头身，目标约 7.5 头身。
- 无真透明版本。生成器不返回 alpha；未做假抠图。
- E/F：由小头源图放大，画面偏软。left90 源图较大，比其余 E 格更清晰。
- E：left90 颈部略偏右，见上。
- E 命名：角色转向约定与决策稿的相机方位约定尚未统一。
- G：v04 方向已改正；头身比仍约 6.62，未达约 7.5。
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
- E 拼图：[E/Gagalena-E-head-contact.jpg](E/Gagalena-E-head-contact.jpg)
- EFG 拼图：[contact/Gagalena-EFG-contact-sheet.png](contact/Gagalena-EFG-contact-sheet.png)
- G：[G/gagalena-G-full-3q-v04-white.png](G/gagalena-G-full-3q-v04-white.png)
