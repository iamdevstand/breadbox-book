# CLI reference

```text
breadbox <COMMAND> [COMMAND OPTIONS]
breadbox help [COMMAND]
```

| Command | Description |
| --- | --- |
| `build` | Build the app for selected formats. |
| `doctor` | Check host tools for selected formats. |
| `info` | Print resolved project metadata and paths. |
| `init` | Create or replace `breadbox.toml`. |
| `completions` | Generate shell completion scripts. |

Use `-h`/`--help` for command help, `-V`/`--version` for the version and `help [COMMAND]` for help
with a specific command.

Commands that use project paths accept [Project options](project-options.md). Put those options after
the command name. `init` accepts only the path options it needs, and `completions` accepts none.

## Exit behavior

Runtime errors print `error: <message>` and exit with status `1`. Usage errors exit with status `2`.
If you interrupt a `build` with Ctrl+C, Breadbox prints an interrupted summary and exits with status
`130`.
