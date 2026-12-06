# Google Search (SERP) by Ace Data Cloud for GitHub Copilot

![Google Search (SERP) service icon](assets/icon.png)

[简体中文](README.zh-CN.md)

Find public package migration documentation and release notes before proposing repository changes. Maintained by Ace Data Cloud. This source candidate uses the publisher marketplace. An official Awesome Copilot listing and a cloud session require separate verification.

## Install this plugin

Register a public tag that contains this plugin once released. The publisher marketplace supports independent installation for each product. [GitHub plugin installation guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)

```sh
copilot plugin marketplace add AceDataCloud/CopilotPlugins#v0.1.3
copilot plugin install google-search-by-ace-data-cloud@ace-data-cloud
```

The plugin needs Python 3.10+, `uvx`, and `ACEDATACLOUD_SERP_API_TOKEN` in your private shell. Limit the application key to `/serp/google` where supported. The bridge pins [`mcp-serp==2026.11.29.0`](https://pypi.org/project/mcp-serp/2026.11.29.0/). Set the key through a secret manager or private shell configuration.

## Example review

```text
Review the dependency/version change in this diff. If I approve one metered search, look up the public migration documentation. Cite authoritative URLs and describe which tests or call sites need changes.
```

Live Google Search is metered by the service. Start with local manifests and known documentation URLs. Use the search tool only after approval. Keep the query free of secrets, private code and internal identifiers.

First verify metadata with `serp_list_search_types`. The bridge allowlist in [`service.json`](service.json) describes the exact registered tools. The plugin starts no model session or background task during installation.
