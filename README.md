# GitHub Copilot plugins — historical marketplace

Ace Data Cloud publishes its current Copilot plugins from the [MCPs marketplace](https://github.com/AceDataCloud/MCPs#github-copilot-plugins). Each service repository hosts its own source and versioned release. The original [v0.1.3 release](https://github.com/AceDataCloud/CopilotPlugins/releases/tag/v0.1.3) remains available for existing installations.

## Migrate an installation

Run `copilot plugin list`. Uninstall the old service using its exact installed ID, keep the existing application key, then register the current marketplace once.

```sh
copilot plugin marketplace add AceDataCloud/MCPs
```

| Historical ID in `ace-data-cloud` | Install from the new marketplace | Service releases |
| --- | --- | --- |
| `ace-music-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install ace-music@acedatacloud` | [ACE Music](https://github.com/AceDataCloud/AceMusicMCP/releases) |
| `google-search-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install google-search@acedatacloud` | [Google Search](https://github.com/AceDataCloud/SerpMCP/releases) |
| `gpt-image-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install gpt-image@acedatacloud` | [GPT Image](https://github.com/AceDataCloud/OpenAIMCP/releases) |
| `happyhorse-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install happyhorse@acedatacloud` | [HappyHorse](https://github.com/AceDataCloud/HappyHorseMCP/releases) |
| `nano-banana-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install nano-banana@acedatacloud` | [Nano Banana](https://github.com/AceDataCloud/NanoBananaMCP/releases) |
| `seedance-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install seedance@acedatacloud` | [Seedance](https://github.com/AceDataCloud/SeedanceMCP/releases) |
| `seedream-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install seedream@acedatacloud` | [Seedream](https://github.com/AceDataCloud/SeedreamMCP/releases) |
| `suno-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install suno@acedatacloud` | [Suno](https://github.com/AceDataCloud/SunoMCP/releases) |
| `veo-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install veo@acedatacloud` | [Veo](https://github.com/AceDataCloud/VeoMCP/releases) |
| `wan-by-ace-data-cloud@ace-data-cloud` | `copilot plugin install wan@acedatacloud` | [Wan](https://github.com/AceDataCloud/WanMCP/releases) |

Earlier independent builds of Google Search and Suno used `google-search-by-ace-data-cloud@acedatacloud-serp-copilot` and `suno-by-ace-data-cloud@acedatacloud-suno-copilot`. Remove those exact IDs if they appear in your profile. `copilot mcp list` shows the connection registered by each replacement.

For example, to move a Seedance installation:

```sh
copilot plugin uninstall seedance-by-ace-data-cloud@ace-data-cloud
copilot plugin install seedance@acedatacloud
```

Veo, Seedream and Wan retain the saved-task fixture review workflows. Their new service packages also include generation tools. The remaining services and their install IDs are listed in the [current catalog](https://github.com/AceDataCloud/MCPs/blob/main/.github/plugin/marketplace.json).
