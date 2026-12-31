# Pose Library — EIDOMA

EIDOMA 自有姿势库规范。品牌、数据与图片均为项目自有内容；不包含第三方图片或原始数据。

## 权利说明

- 本库的分类、命名、提示词与线稿均为项目自有创作，生成记录写入每条数据的 `provenance`。
- 未经授权的第三方图片与数据不打包进本仓库、不经 MCP 再分发。

## 规模与进度（2026-12-31 核对）

- 分类体系：12 类（全身 9 类：坐/站/跪/侧坐/躺/蹲/前倾/后仰/扭转；上半身 3 类：可爱手势/曲线强调/大胆性感）。
- 目标规模：153 组（全身 73 + 上半身 80），每组 5 视角（front / three_quarter / side / back / high_angle）。
- 种子数据：36 组，覆盖全部 12 类（`data/poses/poses.seed.json`）。
- 线稿：36 组种子已有 1 张 36 格 contact 拼图（`data/poses/pose36-contact.jpg`，P001–P036）；单张线稿 180 个视角（36×5）状态均为 `pending_generation`，尚无单张文件登记。
- 深度图：0，`depth` 字段全为 null。
- 扩展预留：性感/双人组预留 `system` 字段，默认 `safe_mode: true` 隐藏 `rating: "adult"`。

## 目录

```
data/poses/taxonomy.json     分类体系（12 类，计数=153）
data/poses/schema.json       单条 pose 的 JSON Schema
data/poses/poses.seed.json   首批种子数据（自有命名/提示词，图待生成）
data/poses/pose36-contact.jpg 36 组种子线稿 contact 拼图
assets/poses/lineart/        自生成线稿（白底黑线，4:5，待生成）
assets/poses/depth/          可选深度图（黑底灰模，ControlNet 用，待生成）
scripts/validate_poses.py    数据校验
```

## 线稿规格（自有标准）

- 黑色细轮廓线、纯白底、无脸无发无衣无阴影无道具场景；通用人偶不分性别。
- 4:5 竖版（目标 1122×1402 或等比），人物居中、四周留白。
- 每组 5 视角：front / three_quarter / side / back / high_angle。
- Depth 为可选机读版：黑底灰度，近亮远暗；UI 默认只展示线稿。
- 生成顺序：先 front 定稿，再以 front 为参考出其余视角；逐个动作做，汇总后入库。

## Recipe 槽位

持久托盘 4 槽：`character`（四视图角色卡）+ `portrait`（肖像/发型）+ `outfit`（整套衣服）+ `pose`（动作，可切 depth）。
任一库卡片「加入 Recipe」填对应槽；Recipe 页输出：有序参考图清单 + 中/英合成提示词 + 拼图导出。
与衣橱的关系：outfit 槽直接引用衣橱套装 id，character 槽引用角色基准，pose 槽引用本库。

## 生产计划

1. 首批种子 36 组（每类 2–4 组）→ 逐个生成 front 线稿确认风格。
2. 扩到 153 组 front → 补 4 视角 → 生成缩略图与索引。
3. MCP 只读服务上线，再接衣橱 UI 的 Pose 页与 Recipe 托盘。

## 校验

```
python3 scripts/validate_poses.py
# OK taxonomy=153 seed=36 categories=12
```
