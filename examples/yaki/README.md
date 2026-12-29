# Yaki · White Yak / 白牦牛

**2026-12-29｜ChatGPT Dot 动态头像实测案例**

Yaki 是独立的非人毛绒角色，不计入原有五位人物的身高对位。本次在用户确认的短腿四视图基础上修正了尾根、尾长与地面阴影：低臀部连接的短而蓬松、全长覆有长毛的牦牛尾；保留圆润身体、米色牛角、粉色腮红、黑眼睛、银色鼻环和短蹄。

![最终四视图](yaki-four-view.png)

## 启用证据

<img src="evidence/dot-profile.png" alt="启用后实际读取的 Yaki Dot 头像" width="200">

上图是启用后从 Dot 个人资料重新读取的头像图像（512 × 512），不是重制的界面截图，也不包含聊天记录。名称 Yaki 同样已回读确认。真实动画预览由最终精灵图逐帧渲染，不是另外生成的视频。

- [完整动作 MP4](evidence/motion-preview.mp4)
- [动作接触表](evidence/animation-sheet.png)
- [十六方向视线验收图](evidence/gaze-sheet.png)
- [精确最终 PNG 动态素材](dot-avatar-v2.png)
- [验收报告（JSON）](evidence/validation.json)
- [可复用跨平台适配流程](PLATFORM_ADAPTER.md)

![动作与视线接触表](evidence/animation-sheet.png)

## 实测结果

| 项目 | 验证结果 |
|---|---|
| 静态角色 | 用户确认短腿、低尾根、无地面阴影四视图 |
| 精灵图 | 1536 × 2288 RGBA PNG，8 × 11 网格，192 × 208 单帧 |
| 动作 | 9 种，57 帧 |
| 视线 | 16 个方向 |
| 中立帧 | 1 帧，另 14 个空单元保持透明 |
| 本地验收 | 结构通过、质量门通过；部分中间视线微小偏差有记录 |
| 服务端验收 | valid: true，v2，3,034,494 bytes |
| Dot | 已创建并启用；个人资料回读确认 |
| Codex/Work | 相同素材规范，已出现在自定义宠物库；本次未切换其当前宠物 |

最终 PNG SHA-256: `753fa1dc7d0e3c8ef8d783364b13703f40c45ed5603c54f77e31b0582fda9c01`。

这是本案例的实际平台验证，不等于 Meta Avatar、Muse 或所有第三方平台可以直接互相导入。其它平台须独立适配并验收。

## 从人形到 Yaki：平台显示适配

此前人形动态头像也已创建并使用；并非只有 Yaki 能在 Dot 使用。新增 [iOS 实际设置截图与完整人形小尺寸辨识度分析](HUMAN_AVATAR_LEGIBILITY.md)，区分生成/注册成功、显示清晰度和实际运行验收。截图展示的是头像选择器，不是 Codex 动画运行录屏。
