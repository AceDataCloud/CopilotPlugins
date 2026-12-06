# GitHub Copilot 的 Seedream by Ace Data Cloud 插件

![Seedream 服务图标](assets/icon.png)

[English](README.md)

确认已有 Seedream 图片可用作视觉回归测试素材。 此插件由 Ace Data Cloud 维护。正式目录审核和云端运行需各自验收。

发布后使用包含此插件的公开 tag 安装。每个产品都有独立安装 ID。

```sh
copilot plugin marketplace add AceDataCloud/CopilotPlugins#v0.1.3
copilot plugin install seedream-by-ace-data-cloud@ace-data-cloud
```

需要 Python 3.10+ 和 `uvx`。在私有环境设置 `ACEDATACLOUD_SEEDREAM_API_TOKEN`，可用时将 API 权限限制在 `/seedream/tasks`。公开依赖为 `mcp-seedream-pro==2026.11.29.0`。

示例：核对我提供的 Seedream 原任务，列出终态图片，并检查与视觉测试清单预期的数量和尺寸是否一致。

只提供元数据和原任务读取。已有回执可在本地检查，无需提交新媒体。 可先用 `seedream_list_sizes` 查看能力。应用 Key 只交给工具进程。
