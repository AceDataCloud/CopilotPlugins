# Independent service plugins for GitHub Copilot

Google Search and Suno now publish independently from their MCP repositories. The other eight services continue to use this marketplace. The two legacy plugins remain available at tag `v0.1.3`.

## Migrate Google Search or Suno

Register the new catalog once with `copilot plugin marketplace add AceDataCloud/MCPs`. In `copilot plugin list`, find the old service ID and uninstall that exact entry before installing the current ID. Keep the existing application key in your private environment.

| Service | Previous IDs | Install |
| --- | --- | --- |
| Google Search | `google-search-by-ace-data-cloud@ace-data-cloud` or `google-search-by-ace-data-cloud@acedatacloud-serp-copilot` | `copilot plugin install google-search@acedatacloud` |
| Suno | `suno-by-ace-data-cloud@ace-data-cloud` or `suno-by-ace-data-cloud@acedatacloud-suno-copilot` | `copilot plugin install suno@acedatacloud` |

Check `copilot mcp list` for one connection per selected service. [Google Search release](https://github.com/AceDataCloud/SerpMCP/releases/tag/github-copilot-v2026.1208.1) · [Suno release](https://github.com/AceDataCloud/SunoMCP/releases/tag/github-copilot-v2026.1208.1)

## Service catalog

| Plugin | Use | Setup |
| --- | --- | --- |
| ACE Music by Ace Data Cloud | Songs, lyrics, reference upload, covers, mashups and original-task lookup | [English](plugins/ace-music-by-ace-data-cloud/README.md) / [中文](plugins/ace-music-by-ace-data-cloud/README.zh-CN.md) |
| Suno | Music generation and existing audio-task lookup | [English](https://github.com/AceDataCloud/SunoMCP/blob/main/github-copilot/README.md) / [中文](https://github.com/AceDataCloud/SunoMCP/blob/main/github-copilot/README.zh-CN.md) |
| Seedance by Ace Data Cloud | Video generation and same-task lookup | [English](plugins/seedance-by-ace-data-cloud/README.md) / [中文](plugins/seedance-by-ace-data-cloud/README.zh-CN.md) |
| HappyHorse by Ace Data Cloud | Video generation and same-task lookup | [English](plugins/happyhorse-by-ace-data-cloud/README.md) / [中文](plugins/happyhorse-by-ace-data-cloud/README.zh-CN.md) |
| GPT Image by Ace Data Cloud | Image generation/editing and same-task lookup | [English](plugins/gpt-image-by-ace-data-cloud/README.md) / [中文](plugins/gpt-image-by-ace-data-cloud/README.zh-CN.md) |
| Nano Banana by Ace Data Cloud | Image generation/editing and same-task lookup | [English](plugins/nano-banana-by-ace-data-cloud/README.md) / [中文](plugins/nano-banana-by-ace-data-cloud/README.zh-CN.md) |
| Veo by Ace Data Cloud | Playback regression fixture review with original task lookup | [English](plugins/veo-by-ace-data-cloud/README.md) / [中文](plugins/veo-by-ace-data-cloud/README.zh-CN.md) |
| Seedream by Ace Data Cloud | Visual regression fixture review with original task lookup | [English](plugins/seedream-by-ace-data-cloud/README.md) / [中文](plugins/seedream-by-ace-data-cloud/README.zh-CN.md) |
| Wan by Ace Data Cloud | Media pipeline fixture review with original task lookup | [English](plugins/wan-by-ace-data-cloud/README.md) / [中文](plugins/wan-by-ace-data-cloud/README.zh-CN.md) |
| Google Search | Public dependency migration and release-note evidence | [English](https://github.com/AceDataCloud/SerpMCP/blob/main/github-copilot/README.md) / [中文](https://github.com/AceDataCloud/SerpMCP/blob/main/github-copilot/README.zh-CN.md) |

Ace Data Cloud maintains this publisher marketplace for GitHub Copilot CLI.

## Install another service

```sh
copilot plugin marketplace add AceDataCloud/CopilotPlugins
copilot plugin install seedance-by-ace-data-cloud@ace-data-cloud
```

To pin a release, register `AceDataCloud/CopilotPlugins#<tag>` and choose a tag
that includes your plugin. Use the default branch for ACE Music. The earlier
`v0.1.0` tag contains Suno, Seedance, HappyHorse, GPT Image and Nano Banana.

Every plugin has an Agent Plugins 1.0 manifest, a bundled Skill, one
stdio MCP connection and a narrow tool filter; API behavior is provided by pinned
published [Ace MCP packages](https://github.com/AceDataCloud/MCPs), not duplicated
API clients. Requires Python 3.10+, `uvx`, and Copilot with Agent Plugins support.
The public-release verification workflow uses Copilot CLI 1.0.98.

For the cloud route see [repository configuration](examples/README.md). No sample
configuration is activated here; secrets, access policies and budgets must be
reviewed independently. Key setup uses real redacted Ace Console screenshots in
each English/Chinese guide. No generated interface or fake terminal image is used.

## Development

```sh
python3 scripts/build_plugins.py
python3 -m unittest discover -s tests -v
git diff --check
```

For a repository workflow with existing task IDs, see [Review media fixtures in Copilot](examples/media-fixture-review.md).
The new fixture candidates can also check saved task responses without access to
an API key or the network. [Offline developer workflows](examples/developer-candidates.md)

Catalog, bridge and builder are the sources of the materialized packages. All
checks are local, use a fake MCP process where needed and submit no paid requests.
Use an isolated `COPILOT_HOME`/`COPILOT_CACHE_HOME` for install verification so
testing does not alter a user's real plugin setup. Do not start inference for an
installation-only check.
