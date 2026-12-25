# breadbox build

```text
breadbox build [OPTIONS]
```

Builds the app for the selected formats and writes artifacts to `--out-dir`, which defaults to
`<project-root>/dist`.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `-f`, `--format <FORMAT>...` | Required | Formats to build. Repeatable or comma-separated. |
| `--out-dir <PATH>` | `<project-root>/dist` | Output directory. |
| `--profile <NAME>` | `release` | Cargo profile used for the application binary. |
| `--no-locked` | Off | Build without `--locked`. |
| `--tests <MODE>` | From config, otherwise `off` | Override the test gate: `off`, `warn` or `block`. |
| `--clippy <MODE>` | From config, otherwise `off` | Override the clippy gate: `off`, `warn` or `block`. |
| `--keep-temp` | Off | Keep the temporary build directory. |
| `--dry-run` | Off | Print the resolved summary without building. |

Cargo runs with `--locked` by default. Use `--no-locked` when the build needs to update
`Cargo.lock`, for example after changing dependencies.

This command accepts [Project options](project-options.md). Put them after the command name.

## Format selection

At least one format is required. `-f` and `--format` accept comma-separated values, several values
after one flag or repeated flags. Repeated names are used once. Unknown formats, host-unsupported
formats and formats disallowed by config are errors.

```text
breadbox build --format raw,deb
breadbox build -f raw -f rpm
```

See [Format guides](../formats/index.md) for supported formats and naming.

## Tests and clippy

By default, `build` does not run tests or clippy. Add `[tests]` and/or `[clippy]` and set `mode` in
`breadbox.toml` to run `cargo test` and/or `cargo clippy --all-targets -- -D warnings` before the
binary build. `off` skips the step, `warn` continues after a failure and `block` stops the build.
`--tests` and `--clippy` override the configured modes. See
[Root keys](../configuration/root.md).

## Summary

Before a build, Breadbox prints the resolved summary:

```text
My App build config
  formats    raw, deb
  root       /home/me/projects/my-app
  out-dir    /home/me/projects/my-app/dist
  version    0.1.0
  profile    release
  locked     yes
  tests      off
  clippy     off
  keep-temp  no
```

`--dry-run` resolves the project and validates its configuration, prints the same fields under a
`dry run` heading and exits. It still runs `cargo metadata`, but it does not stage files, check
staging collisions, check format-specific tools, compile the app or build packages.

## Failures

Breadbox exits with `0` on success, `1` after a runtime error and `130` if you interrupt a running
build. Usage errors, including an omitted `--format`, exit with `2`.
If one format fails, Breadbox continues with the rest. It lists each failed format as
`<format>: <error>` with the underlying cause at the end. Missing host dependencies tell you to run
`breadbox doctor --format <formats>` with the same selected formats.

Temporary files are removed after a clean build. They are kept after a format failure or after any
build when you pass `--keep-temp`.