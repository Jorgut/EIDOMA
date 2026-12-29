# MCP

本地运行（仅标准库，无需安装依赖）：

```bash
python3 mcp/server.py
```

工具：

- `list_characters`：列出仓库里有示例视频素材包的角色
- `get_principles`：返回 PRINCIPLES.md
- `list_categories`：列出 SKILL.md 里的衣橱分类
- `validate_video_pack`：按 docs/video-pack.md 检查素材包目录（必备 9 图 + 4 文本）
- `export_video_pack`：导出角色视频素材包 ZIP。`{"character":"masha"}` 导出示例包；传 `source_dir` 导出自己的包（先校验，缺文件不打包，`force=true` 可强制）

在支持 MCP 的客户端里把 command 设为 `python3 /path/to/muse-persona/mcp/server.py` 即可。
