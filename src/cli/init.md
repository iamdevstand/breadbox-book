# breadbox init

```text
breadbox init [OPTIONS]
```

By default, creates an empty `breadbox.toml` in the project root when none exists. Add the settings
your formats need before building. For `raw`, no settings are needed.

| Option | Description |
| --- | --- |
| `-p`, `--project-root <PATH>` | Project root. Defaults to the current directory. |
| `--config <PATH>` | Config file to create. Defaults to `breadbox.toml` in the project root. |
| `--force-config` | Replace an existing config with an empty file. |

Without `--force-config`, an existing file is left unchanged, reported as skipped, and followed by a
note explaining how to replace it. `init` does not read `Cargo.toml`, so it does not accept
`--manifest-path`. See [Project options](project-options.md), [Root keys](../configuration/root.md)
and the [worked example](../worked-example.md).
