# Project options

These options set project and config paths for commands that use them. Put them after the command
name:

```text
breadbox build --project-root ..
breadbox info --manifest-path ../my-app/Cargo.toml
breadbox init --config config/breadbox.toml
```

| Option | Default | Available on | Description |
| --- | --- | --- | --- |
| `-p`, `--project-root <PATH>` | Current directory | `build`, `doctor`, `info`, `init` | Your project root. |
| `--manifest-path <PATH>` | `Cargo.toml` in the project root | `build`, `doctor`, `info`, `init` | Your `Cargo.toml`. |
| `--config <PATH>` | `breadbox.toml` in the project root | `build`, `doctor`, `info`, `init` | Config file to read or create. |

`init` reads `Cargo.toml` when it exists. An explicit `--manifest-path` must exist. `completions` does
not load a project and accepts none of these options.

## Path resolution

| Path | Resolution |
| --- | --- |
| Project root | `--project-root` or the current directory. Resolved to a full path. |
| Cargo manifest | `--manifest-path` or `Cargo.toml` in the project root. Relative paths use the project root. Resolved to a full path. |
| Config | `--config` or `breadbox.toml` in the project root. Relative paths use the project root. Resolved to a full path. |

For `build`, `doctor` and `info`, an explicit `--config` path must exist. If you pass no config option
and `breadbox.toml` is absent, those commands use built-in defaults. `init` can target a new path,
creates parent directories as needed and writes a starter config when the target is absent.
