# Developer workflows for the new plugins

Veo, Seedream, and Wan expose metadata and original-task lookup only. Check an existing task you own, then compare its output with the fixture contract in your test. Prefer a saved response when reviewing changes in CI or offline.

| Plugin | Repository check | What to keep out of the committed fixture |
| --- | --- | --- |
| Veo | Review a video playback regression and its original clip | A preview URL or a result from a different task |
| Seedream | Check expected image count and recorded dimensions for a visual regression | Partial, pending, or undocumented outputs |
| Wan | Check a media-pipeline fixture against the returned video and metadata | Assertions about audio or resolution the result did not report |

After saving a task record locally, the offline checker can validate its identity, terminal status, and HTTPS result shape.

```sh
python3 examples/validate_media_fixture.py veo EXISTING_TASK_ID ./local-fixture.json
```

Use the corresponding `seedream` or `wan` argument for those records. The checker reads the saved record and returns a status and count. Your test can then verify the local file's media type and dimensions. Review the saved data before adding anything to version control.

The separate Google Search (SERP) plugin helps check a dependency upgrade against public vendor documentation. Read the local version change first. If you have approval for a metered search, query only the public package name and version, cite authoritative release notes, and list the impacted call sites and tests. The metadata-only first-run check is `serp_list_search_types`.
