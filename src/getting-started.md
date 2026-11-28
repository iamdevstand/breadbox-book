# Getting started

This chapter adds Breadbox to an existing Rust project. You will create the config, then build a
first raw artifact. By the end you have `breadbox.toml` and a file in `dist/`.

## Requirements

| Requirement | Notes |
| --- | --- |
| Rust 1.88 or newer | Install with [rustup](https://rustup.rs). Cargo comes with Rust. Breadbox uses Cargo to build your app. |
| Installed Breadbox CLI | Install it with Cargo in the next step. It must be on your `PATH`. |
| One buildable binary | If your package has several buildable binaries, set `package.default-run` in your `Cargo.toml`. |
| No extra tools for `raw` | `cargo` is enough for the first artifact. Other formats need host tools. |

## Install Breadbox

Install the CLI with Cargo:

```text
cargo install breadbox --locked
```

`--locked` uses the tested dependency versions. Check that the command is available:

```text
breadbox --version
```

If your shell cannot find `breadbox`, add Cargo's bin directory to your `PATH`. It is usually
`~/.cargo/bin` on Unix and `%USERPROFILE%\.cargo\bin` on Windows.

Shell completions are optional. For example, run `breadbox completions bash --install` for Bash. See
[breadbox completions](cli/completions.md) for other shells and custom locations.

This installs Breadbox for your user account. The examples in this book call that installed command.

## Create the config

Run `init` from your project root:

```text
breadbox init
```

`init` creates `breadbox.toml` at your project root when none exists and records the installed CLI
version in the config. Use `--force-config` to replace an existing file.

A raw build needs no more keys. Breadbox checks that version when it loads the config. A config from
an older Breadbox prints a warning and keeps going. A config from a newer Breadbox stops with an
error. A missing or blank version prints a warning that compatibility is unverified. An invalid value
stops with an error.

## Use the installed CLI

Run these commands from the project root:

```text
breadbox info
breadbox doctor --format raw
breadbox build --format raw --dry-run
breadbox build --format raw
```

`info` prints resolved app data and paths. The [info reference](cli/info.md) lists every field.

`doctor --format raw` checks `cargo`. It does not ask for packaging tools. Omit `--format` to check
every format supported by this host.

`build --format raw --dry-run` checks that `cargo` is available, resolves the project and config,
prints the summary and exits. It does not build or package anything.

`build --format raw` compiles your app with the `release` profile and a locked Cargo build. It writes
the first artifact.

## Check the result

On an x86_64 Unix host, you should see a file like this:

```text
dist/
└── myapp_0.1.0_x86_64
```

The exact name follows your package name, version and architecture. On Windows, the artifact ends in
`.exe`. At this point your setup works:

```text
my-app/
├── breadbox.toml
├── dist/
│   └── myapp_0.1.0_x86_64
├── Cargo.toml
└── src/
    └── main.rs
```

If a command says `breadbox` is not found, check that `cargo install` finished and that Cargo's bin
directory is on your `PATH`. If `doctor` says `cargo` is missing, check the `PATH` in the shell where
you run Breadbox.

## Optional project launchers

Launchers are small files you can check into a project. They give teammates, scripts and CI one
command that starts from the project root. They call the installed `breadbox` CLI. They do not install
Breadbox or pin its version. You can create them in the same `init` run that creates the config.

Use one of these commands after the config exists:

```text
breadbox init --sh
breadbox init --bat
breadbox init --sh --bat
```

`--sh` creates `build.sh` for POSIX shells. On Unix, `build.sh` is made executable. `--bat` creates
`build.bat` for Windows CMD. Each launcher forwards arguments to Breadbox and keeps any `--config` or
`--manifest-path` values from the same `init` command. A launcher with no arguments runs `build`. Use
`--no-default-build` to require an explicit command. Use `--force-launchers` to overwrite an existing
launcher.

## Next steps

The generated config is enough for `raw`. Linux packages need more settings in `breadbox.toml` and
`Cargo.toml`. Start with [Root keys](configuration/root.md),
[Linux desktop and icons](configuration/linux.md) and the [worked example](worked-example.md).
