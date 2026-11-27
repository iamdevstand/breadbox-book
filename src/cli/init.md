# breadbox init

```text
breadbox init [OPTIONS]
```

Creates `breadbox.toml`. It can also create project launchers when you ask for them. Existing files
are left alone and reported as `skipped <path>` unless you set the matching force flag. New files are
reported as `created <path>`.

`init` does not install breadbox. Install the CLI first with
`cargo install breadbox --locked`.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `--sh` | Off | Generate `build.sh`. |
| `--bat` | Off | Generate `build.bat`. |
| `--no-default-build` | Off | Skip the default build when a launcher runs without arguments. |
| `--force-config` | Off | Overwrite an existing `breadbox.toml` with a versioned config. |
| `--force-launchers` | Off | Overwrite existing launchers. |

## Generated config

`init` records the installed CLI version in `breadbox.toml` as `breadbox-version`.

Breadbox checks this key whenever it loads a config. A config from an older breadbox prints a warning
and keeps going. A config from a newer breadbox stops with an error. A missing or blank value prints a
warning that compatibility is unverified. An invalid value stops with an error.

## Project launchers

By default, `init` writes only `breadbox.toml`. Add `--sh` to generate `build.sh` for POSIX shells.
Add `--bat` to generate `build.bat` for Windows CMD. Use both flags to generate both files.

Launchers are optional project files. Use them when you want one checked in command for contributors,
scripts or CI. Each launcher changes to the project root and forwards all arguments to the installed
`breadbox` command. When `init` gets `--config` or `--manifest-path`, the launcher keeps those values.
Launchers do not install breadbox or pin its version.

With the default settings, a launcher run with no arguments adds `build`. `--no-default-build` removes
that behavior. `build.sh` is made executable on Unix. Use `--force-launchers` to overwrite an existing
launcher.

If `breadbox` is not on `PATH`, the launcher prints the exact `cargo install` command and exits.
