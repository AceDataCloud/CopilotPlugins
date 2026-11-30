# GitHub Copilot 的 Google Search (SERP) by Ace Data Cloud 插件

![Google Search (SERP) 服务图标](assets/icon.png)

[English](README.md)

在审查依赖升级前查找公开迁移文档，并记录可核验来源。 此插件由 Ace Data Cloud 维护。正式目录审核和云端运行需各自验收。

发布后使用包含此插件的公开 tag 安装。每个产品都有独立安装 ID。

```sh
copilot plugin marketplace add AceDataCloud/CopilotPlugins#v0.1.2
copilot plugin install google-search-by-ace-data-cloud@ace-data-cloud
```

需要 Python 3.10+ 和 `uvx`。在私有环境设置 `ACEDATACLOUD_SERP_API_TOKEN`，可用时将 API 权限限制在 `/serp/google`。公开依赖为 `mcp-serp==2026.11.29.0`。

示例：先读本地依赖清单，如果我批准一次计费搜索，再用公开包名与版本查迁移文档，指出受影响调用和测试。

Google 查询会计费，须明确批准。搜索词只使用公开包名、版本及文档信息。 可先用 `serp_list_search_types` 查看能力。应用 Key 只交给工具进程。
