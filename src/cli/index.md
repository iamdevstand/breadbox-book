# CLI reference

```text
breadbox [OPTIONS] <COMMAND>
breadbox help [COMMAND]
```

| Command | Description |
| --- | --- |
| `build` | Build the project. |
| `doctor` | Check host dependencies for selected formats. |
| `info` | Print resolved project metadata and paths. |
| `init` | Create `breadbox.toml`. |
| `completions` | Generate shell completion scripts. |

Use `-h`/`--help` for command help, `-V`/`--version` for the version and `help [COMMAND]` for help
with a specific command.

Global options work with every command. See [Global options](global-options.md).

## Exit behavior

Runtime errors print `error: <message>` and exit with status `1`. Usage errors exit with status `2`.
If you interrupt a `build` with Ctrl+C, breadbox prints `interrupted: stopped` and exits with status
`130`.

## Command map

- [Global options](global-options.md) work with every command.
- [breadbox build](build.md) checks the config, compiles your app and writes artifacts.
- [breadbox doctor](doctor.md) checks host tools.
- [breadbox info](info.md) prints resolved project metadata and paths.
- [breadbox init](init.md) writes the versioned config and can add optional launchers.
- [breadbox completions](completions.md) prints completion scripts for common shells.
