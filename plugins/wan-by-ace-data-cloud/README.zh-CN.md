# GitHub Copilot 的 Wan by Ace Data Cloud 插件

![Wan 服务图标](assets/icon.png)

[English](README.md)

用 Wan 原任务查看媒体流水线测试的视频结果和可用元数据。 此插件由 Ace Data Cloud 维护。正式目录审核和云端运行需各自验收。

发布后使用包含此插件的公开 tag 安装。每个产品都有独立安装 ID。

```sh
copilot plugin marketplace add AceDataCloud/CopilotPlugins#v0.1.3
copilot plugin install wan-by-ace-data-cloud@ace-data-cloud
```

需要 Python 3.10+ 和 `uvx`。在私有环境设置 `ACEDATACLOUD_WAN_API_TOKEN`，可用时将 API 权限限制在 `/wan/tasks`。公开依赖为 `mcp-wan==2026.11.29.0`。

示例：用我提供的 Wan 原任务 ID 核对流水线测试素材，只记录返回明确给出的终态视频链接和元数据。

只提供元数据和原任务读取。已有回执可在本地检查，无需提交新媒体。 可先用 `wan_list_resolutions` 查看能力。应用 Key 只交给工具进程。
