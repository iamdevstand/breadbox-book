# breadbox build

```text
breadbox build [OPTIONS]
```

Builds the app for the selected formats and writes artifacts to `<out-dir>`.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `-f`, `--format <FORMAT>...` | All formats supported on this host | Formats to build. |
| `--out-dir <PATH>` | `<project-root>/dist` | Output directory. |
| `--profile <NAME>` | `release` | Cargo profile used for your application binary. |
| `--no-locked` | Off | Build without `--locked`. |
| `--keep-temp` | Off | Keep the temporary build directory. |
| `--dry-run` | Off | Print the resolved summary without building. |

Global options work with this command. See [Global options](global-options.md).

## Format selection

`-f` and `--format` accept lowercase format names as comma-separated values, several values after
one flag, or repeated flags. Repeated names are used once. The order you give is kept.

```text
breadbox build --format raw,deb
breadbox build -f raw -f rpm
```

Breadbox supports `raw`, `deb`, `pkg`, `rpm` and `appimage`. With no `--format`, breadbox builds every
format supported by this host. Formats unsupported by this host cannot be selected.

## Resolved paths

`--out-dir` defaults to `<project-root>/dist`. Relative paths are resolved against the project root.

The application binary path is `<target-directory>/<folder>/<binary-name>[.exe]`. The `.exe` suffix is
added on Windows.

Breadbox prints each artifact as `<LABEL>: <path>`. Exact filenames depend on the format.

## Application profile

`--profile` selects the Cargo profile for your application binary. It defaults to `release`.
Breadbox uses `cargo build --release` for `release` and `cargo build --profile <NAME>` for other
names.

## Cargo lockfile

Cargo builds with `--locked` by default. `--no-locked` drops that flag.

## Resolved summary

Before a normal build, breadbox prints the resolved project summary:

```text
My App bundle build config
  formats  raw deb rpm
  root     /home/me/projects/my-app
  version  0.1.0
```

`--dry-run` checks that Cargo is available, resolves and validates the project and config, prints
this summary and exits. It does not check format specific tools, run `cargo build`, create output
directories or build packages.

## Temporary files

Breadbox uses a system temp directory during packaging. It is removed after a successful build.
`--keep-temp` keeps it after a successful build. A format failure keeps it automatically. Other
failures and cancellation keep it only with `--keep-temp`.

## Failures and exit codes

Breadbox exits with `0` on success, `1` after other runtime errors and `130` if you interrupt a running
build with Ctrl+C. Usage errors exit with `2`.

If one format fails, breadbox continues with the rest. It prints `notice: 1 format failed:` or
`notice: N formats failed:` and ends with `error: format build failed: <names>`.

Missing tool errors list the missing tools and include the doctor command.
