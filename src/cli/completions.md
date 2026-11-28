# breadbox completions

```text
breadbox completions <SHELL> [OPTIONS]
```

Prints a shell completion script for `breadbox` to stdout or writes it to a standard user location
with `--install`. The script is generated from the current CLI definition, so it stays in sync with
commands and options.

| Shell | Value |
| --- | --- |
| Bash | `bash` |
| Zsh | `zsh` |
| Fish | `fish` |
| Elvish | `elvish` |
| PowerShell | `powershell` |

| Option | Description |
| --- | --- |
| `--install` | Write the script instead of printing it. |
| `--path <PATH>` | Install to `PATH` instead of the standard location. Requires `--install`. |
| `--force` | Overwrite an existing completion script. Requires `--install`. |
| `--dry-run` | Print the target and action without writing. Requires `--install`. |

`--install` never edits shell startup files. It prints any extra setup you need to enable the
installed script.

## Standard install locations

| Shell | Location |
| --- | --- |
| Bash | `$XDG_DATA_HOME/bash-completion/completions/breadbox`, otherwise `~/.local/share/bash-completion/completions/breadbox` |
| Zsh | `$XDG_DATA_HOME/zsh/site-functions/_breadbox`, otherwise `~/.local/share/zsh/site-functions/_breadbox` |
| Fish | `$XDG_CONFIG_HOME/fish/completions/breadbox.fish`, otherwise `~/.config/fish/completions/breadbox.fish` |
| Windows PowerShell | `%USERPROFILE%\Documents\PowerShell\completions\breadbox.ps1` |

The standard Bash, Zsh and Fish locations are Unix locatior user account. The examples in this book call that installed command.

## Create the config

Run `init` from your project root:

```text
breadbox init
```

`init` creates `breadbox.toml` ns. On Windows, only PowerShell has a
standard install location.

## Bash

```text
breadbox completions bash --install
```

On Unix, Bash loads the file automatically when `bash-completion` is enabled. Restart Bash or source
your completion setup after installing.

## Zsh

```text
breadbox completions zsh --install
```

Add the `fpath` line printed by the command to `~/.zshrc` before `compinit`, then run:

```text
autoload -Uz compinit && compinit
```

Restart Zsh after updating `~/.zshrc`.

## Fish

```text
breadbox completions fish --install
```

Fish loads the installed file automatically. Restart Fish or run `fish_update_completions`.

## PowerShell on Windows

```text
breadbox completions powershell --install
```

The command prints a `$PROFILE` dot-source line. Add it to your PowerShell profile and restart
PowerShell. On systems without a standard PowerShell target, use `--path`.

## Custom locations and other shells

Use `--path` when your shell reads completions from a custom directory:

```text
breadbox completions zsh --install --path ~/.zfunc/_breadbox
```

Elvish has no standard install location. PowerShell has one only on Windows. Generate their scripts
on stdout or pass `--path` for a location you manage:

```text
breadbox completions elvish
breadbox completions powershell
```

Re-run the install command after upgrading Breadbox to refresh the generated script.
