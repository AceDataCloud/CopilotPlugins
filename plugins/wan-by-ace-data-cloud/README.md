# Wan by Ace Data Cloud for GitHub Copilot

![Wan service icon](assets/icon.png)

[简体中文](README.zh-CN.md)

Review the original Wan video task and available resolution metadata for media pipeline fixtures. Maintained by Ace Data Cloud. This source candidate uses the publisher marketplace. An official Awesome Copilot listing and a cloud session require separate verification.

## Install this plugin

Register a public tag that contains this plugin once released. The publisher marketplace supports independent installation for each product. [GitHub plugin installation guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)

```sh
copilot plugin marketplace add AceDataCloud/CopilotPlugins#v0.1.3
copilot plugin install wan-by-ace-data-cloud@ace-data-cloud
```

The plugin needs Python 3.10+, `uvx`, and `ACEDATACLOUD_WAN_API_TOKEN` in your private shell. Limit the application key to `/wan/tasks` where supported. The bridge pins [`mcp-wan==2026.11.29.0`](https://pypi.org/project/mcp-wan/2026.11.29.0/). Set the key through a secret manager or private shell configuration.

## Example review

```text
Check the Wan fixture used by this media pipeline test. Read the original task ID I supply, report the final URL and available video metadata, and show changes to the test fixture for review.
```

This plugin only exposes inspection and original-task lookup. You can validate saved responses locally with [the offline media fixture checker](https://github.com/AceDataCloud/CopilotPlugins/blob/main/examples/validate_media_fixture.py) after the release.

First verify metadata with `wan_list_resolutions`. The bridge allowlist in [`service.json`](service.json) describes the exact registered tools. The plugin starts no model session or background task during installation.
