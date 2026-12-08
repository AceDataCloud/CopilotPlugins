# Review existing media fixtures in Copilot

Use this workflow when reviewing a repository's asset references or test fixtures. Start Copilot in the repository after installing the service plugin. Supply a task ID for an asset you already own and a service key allowed to read that task. Use the same ID when checking again.

| Repository task | Plugin | Tool |
| --- | --- | --- |
| Verify the reference audio for an audio-player example | `suno-by-ace-data-cloud@acedatacloud-suno-copilot` | `suno_get_task` |
| Check the clip used by a motion-layout regression test | `seedance-by-ace-data-cloud@ace-data-cloud` | `seedance_get_task` |
| Check the source clip referenced in a video-pipeline integration test | `happyhorse-by-ace-data-cloud@ace-data-cloud` | `happyhorse_get_task` |
| Review the image referenced in a component screenshot test | `gpt-image-by-ace-data-cloud@ace-data-cloud` | `openai_get_task` |
| Verify the existing reference image for a UI test fixture | `nano-banana-by-ace-data-cloud@ace-data-cloud` | `nanobanana_get_task` |
| Verify the audio ID and result referenced in a documentation sample | `ace-music-by-ace-data-cloud@ace-data-cloud` | `acemusic_get_task` |

Example Copilot prompt:

```text
Inspect the test and its fixture manifest in this repository. Use only the task lookup tool for the installed service to check my original task ID. Report its status and finished media URL. Compare its media type with the fixture manifest, and propose the smallest test or documentation change. Do not generate any new media or edit files before showing the proposed diff.
```

Keep pending or failed results out of bundled fixtures. Review any suggested file changes separately and follow your repository's rules for storing externally generated assets. The plugin installation and tool registration are tested locally. A model-driven prompt and a lookup with an authorized account need their own runtime evidence.
