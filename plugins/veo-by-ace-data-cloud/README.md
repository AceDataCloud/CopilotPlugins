# Veo by Ace Data Cloud for GitHub Copilot

![Veo service icon](assets/icon.png)

[简体中文](README.zh-CN.md)

Audit owned Veo video fixtures used by playback regression tests and their original task IDs. Maintained by Ace Data Cloud. This source candidate uses the publisher marketplace. An official Awesome Copilot listing and a cloud session require separate verification.

## Install this plugin

Register a public tag that contains this plugin once released. The publisher marketplace supports independent installation for each product. [GitHub plugin installation guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)

```sh
copilot plugin marketplace add AceDataCloud/CopilotPlugins#v0.1.3
copilot plugin install veo-by-ace-data-cloud@ace-data-cloud
```

The plugin needs Python 3.10+, `uvx`, and `ACEDATACLOUD_VEO_API_TOKEN` in your private shell. Limit the application key to `/veo/tasks` where supported. The bridge pins [`mcp-veo==2026.11.29.0`](https://pypi.org/project/mcp-veo/2026.11.29.0/). Set the key through a secret manager or private shell configuration.

## Example review

```text
Review the playback regression test and check fixture identity for the Veo task I supply. Return a proposed manifest diff only when the original task has a finished video.
```

This plugin only exposes inspection and original-task lookup. You can validate saved responses locally with [the offline media fixture checker](https://github.com/AceDataCloud/CopilotPlugins/blob/main/examples/validate_media_fixture.py) after the release.

First verify metadata with `veo_list_actions`. The bridge allowlist in [`service.json`](service.json) describes the exact registered tools. The plugin starts no model session or background task during installation.
