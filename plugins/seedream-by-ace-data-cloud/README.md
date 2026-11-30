# Seedream by Ace Data Cloud for GitHub Copilot

![Seedream service icon](assets/icon.png)

[简体中文](README.zh-CN.md)

Verify owned Seedream task outputs before using them as image fixtures in visual regression tests. Maintained by Ace Data Cloud. This source candidate uses the publisher marketplace. An official Awesome Copilot listing and a cloud session require separate verification.

## Install this plugin

Register a public tag that contains this plugin once released. The publisher marketplace supports independent installation for each product. [GitHub plugin installation guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)

```sh
copilot plugin marketplace add AceDataCloud/CopilotPlugins#v0.1.2
copilot plugin install seedream-by-ace-data-cloud@ace-data-cloud
```

The plugin needs Python 3.10+, `uvx`, and `ACEDATACLOUD_SEEDREAM_API_TOKEN` in your private shell. Limit the application key to `/seedream/tasks` where supported. The bridge pins [`mcp-seedream-pro==2026.11.29.0`](https://pypi.org/project/mcp-seedream-pro/2026.11.29.0/). Set the key through a secret manager or private shell configuration.

## Example review

```text
Inspect the visual regression fixture manifests. Check the Seedream task I provide, enumerate finished images, and report differences from the expected count and dimensions. Show the proposed change for review.
```

This plugin only exposes inspection and original-task lookup. You can validate saved responses locally with [the offline media fixture checker](https://github.com/AceDataCloud/CopilotPlugins/blob/main/examples/validate_media_fixture.py) after the release.

First verify metadata with `seedream_list_sizes`. The bridge allowlist in [`service.json`](service.json) describes the exact registered tools. The plugin starts no model session or background task during installation.
