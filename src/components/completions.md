# Completions component

`[components.completions]` generates shell completion scripts by running the built binary and
installs them into supported packages.

| Property | Value |
| --- | --- |
| Supported formats | Linux formats and Windows formats (PowerShell only on Windows) |

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `shells` | array of strings | `[]` | Shells to generate: `bash`, `zsh`, `fish`, `elvish`, `nushell` (`nu`), `powershell` (`pwsh`). |
| `command` | array of strings | `["completions"]` | Command args passed to the built binary. `{shell}` is replaced with the shell name. If absent, the shell name is appended. |
| `name` | string | Binary name | Completion file/module name. Must be a plain file name. |

```toml
[components.completions]
shells = ["bash", "zsh", "fish"]
# command = ["completions", "{shell}"]
# name = "myapp"
```

The component is enabled when `[components.completions]` sets `shells`, `command` or `name`. An empty
table disables it. `command` and `name` require `shells`.

## Generation

Breadbox runs the built binary from the project root with the configured command to produce each
completion script. The command must write the completion script to stdout and exit successfully.

## Linux install locations

| Shell | Destination |
| --- | --- |
| `bash` | `usr/share/bash-completion/completions/<name>` |
| `zsh` | `usr/share/zsh/vendor-completions/_<name>` for `deb`, otherwise `usr/share/zsh/site-functions/_<name>` |
| `fish` | `usr/share/fish/vendor_completions.d/<name>.fish` |
| `elvish` | `usr/share/elvish/lib/<name>.elv` |
| `nushell` | `usr/share/nushell/vendor/autoload/<name>.nu` |
| `powershell` | `usr/local/share/powershell/Modules/<name>/<name>.psm1` |

## Windows install locations (PowerShell)

Only `powershell`/`pwsh` is installed into Windows packages. When selected, Breadbox creates a
`powershell_completion` Windows feature (default enabled) and installs the module file to
scope-appropriate locations:

| Install scope | Location |
| --- | --- |
| `user` / `choose` (user) | `Documents\PowerShell\Modules\<name>\<name>.psm1` and `Documents\WindowsPowerShell\Modules\<name>\<name>.psm1` (user documents root) |
| `machine` / `choose` (admin) | `Program Files\PowerShell\Modules\<name>\<name>.psm1` and `Program Files\WindowsPowerShell\Modules\<name>\<name>.psm1` |

For `choose` scope, user and admin locations are included with the matching install condition.
