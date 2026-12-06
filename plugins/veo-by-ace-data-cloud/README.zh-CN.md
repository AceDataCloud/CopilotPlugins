# GitHub Copilot 的 Veo by Ace Data Cloud 插件

![Veo 服务图标](assets/icon.png)

[English](README.md)

核对播放回归测试引用的 Veo 视频和原任务 ID。 此插件由 Ace Data Cloud 维护。正式目录审核和云端运行需各自验收。

发布后使用包含此插件的公开 tag 安装。每个产品都有独立安装 ID。

```sh
copilot plugin marketplace add AceDataCloud/CopilotPlugins#v0.1.3
copilot plugin install veo-by-ace-data-cloud@ace-data-cloud
```

需要 Python 3.10+ 和 `uvx`。在私有环境设置 `ACEDATACLOUD_VEO_API_TOKEN`，可用时将 API 权限限制在 `/veo/tasks`。公开依赖为 `mcp-veo==2026.11.29.0`。

示例：检查播放回归测试及我提供的 Veo 原任务 ID，只有终态视频可用时才给出 fixture 清单 diff。

只提供元数据和原任务读取。已有回执可在本地检查，无需提交新媒体。 可先用 `veo_list_actions` 查看能力。应用 Key 只交给工具进程。
