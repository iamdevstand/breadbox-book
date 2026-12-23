# Getting started

This chapter adds Breadbox to an existing Rust project. You will create a config and build a first
`raw` artifact. By the end you have `breadbox.toml` and a file in `dist/`.

Breadbox `0.0.x` is alpha software. The CLI and config format can change between releases.

## Requirements

| Requirement | Notes |
| --- | --- |
| Rust 1.88 or newer | Install with [rustup](https://rustup.rs). Cargo comes with Rust. |
| Installed Breadbox CLI | Install it with Cargo in the next step. It must be on your `PATH`. |
| One buildable binary | If your package has several buildable binaries, set `package.default-run` in your `Cargo.toml`. See [`breadbox info`](cli/info.md). |
| No extra tools for `raw` | `cargo` is enough for the first artifact. Other formats may need host tools. |

## Install Breadbox

```text
cargo install breadbox --version 0.0.1-alpha.3 --locked
```

Check that the command is available:

```text
breadbox --version
```

If your shell cannot find `breadbox`, add Cargo's bin directory to your `PATH`. Shell completions are
optional. See [breadbox completions](cli/completions.md).

## Create the config

Run `init` from your project root:

```text
breadbox init
```

`init` creates a starter `breadbox.toml` from `Cargo.toml` when none exists. It fills package metadata
and lists missing Cargo fields in comments. Existing files are left unchanged and reported as skipped.
Use `--force-config` to replace the file. Review the generated settings before building. See
[Root keys](configuration/root.md).

## Build a raw artifact

`--format` is required for `build` and `doctor`. Run these commands from the project root:

```text
breadbox info
breadbox doctor --format raw
breadbox build --format raw --dry-run
breadbox build --format raw
```

`info` prints resolved app data and paths. `doctor` checks host tools for the selected formats.
`build --dry-run` resolves and validates the project, prints the summary and exits without building.
The final command compiles the app with the `release` profile and writes the artifact.

## Check the result

On an x86_64 Unix host, you should see a file like this:

```text
dist/
└── myapp_0.1.0_x86_64
```

The exact name follows your package name, version and architecture. On Windows, a `raw` artifact ends
in `.exe`. At this point your setup works:

```text
my-app/
├── breadbox.toml
├── dist/
│   └── myapp_0.1.0_x86_64
├── Cargo.toml
└── src/
    └── main.rs
```

If `breadbox` is not found, check that `cargo install` finished and that Cargo's bin directory is on
your `PATH`. If `doctor` says `cargo` is missing, check the `PATH` in the shell where you run Breadbox.

## Next steps

Package metadata lives in `breadbox.toml`. `Cargo.toml` supplies the package name, version and
optional interpolation values. Start with the [worked example](worked-example.md),
[Root keys](configuration/root.md), [Linux settings](configuration/linux.md) and
[Windows settings](configuration/windows.md).