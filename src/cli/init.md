# breadbox init

```text
breadbox init [OPTIONS]
```

By default, creates a starter `breadbox.toml` in the project root when none exists. It reads
`Cargo.toml` and fills package metadata with `${manifest:...}` interpolation. Missing Cargo fields are
listed in comments.

For `raw`, no settings are needed. Review the generated settings before building other formats.

| Option | Description |
| --- | --- |
| `-p`, `--project-root <PATH>` | Project root. Defaults to the current directory. |
| `--manifest-path <PATH>` | Cargo manifest to read. Defaults to `Cargo.toml` in the project root. |
| `--config <PATH>` | Config file to create. Defaults to `breadbox.toml` in the project root. |
| `--force-config` | Replace an existing config with a generated file. |

Without `--force-config`, an existing file is left unchanged and reported as skipped.

If `Cargo.toml` is missing, `init` creates an empty config. An explicit `--manifest-path` must exist.
When `Cargo.toml` exists, it must resolve to a package. For a virtual workspace, pass
`--manifest-path` pointing at a workspace member. Metadata errors are reported instead of writing a
partial config.

See [Project options](project-options.md), [Root keys](../configuration/root.md) and the
[worked example](../worked-example.md).
