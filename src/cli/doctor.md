# breadbox doctor

```text
breadbox doctor [OPTIONS]
```

Checks whether `cargo` and the host tools for the selected formats are available. `--format` is
required and works the same way as it does for `build`.

```text
breadbox doctor --format raw
breadbox doctor --format deb,rpm
breadbox doctor -f appimage
```

This command accepts [Project options](project-options.md). Put them after the command name.

## What is checked

`doctor` checks `cargo` and the host tools required by the selected formats (see the
[format overview](../formats/index.md)). When a config file is selected, either with `--config` or
as `<project-root>/breadbox.toml`, it loads and interpolates the full config the same way as
`build`. This means it runs `cargo metadata`, so `cargo` and a valid Cargo project are required.
Invalid config values or interpolation errors stop the dependency report.

```text
error: cargo is required to load the breadbox config: Install Rust with rustup: https://rustup.rs
```

When no config file is selected, `doctor` uses defaults and does not run `cargo metadata`, so it can
still report `cargo` itself as missing. Loading the config does not run the build's format-specific
validation or additional file checks. `doctor` only uses the resolved config to decide which host
tools are required. Format options can change the tool list (for example, disabling `dpkg-shlibdeps`
or enabling `namcap`).

## Output

```text
breadbox dependency check
  ok         cargo
  ok         dpkg-shlibdeps
  ok         dpkg-deb
  missing    rpmbuild (Install rpmbuild (usually provided by rpm-build/rpm-tools))
error: missing host dependencies
```

## Exit codes

`doctor` exits with `0` when all required tools are present and `1` when any are missing or the config
cannot be loaded. Usage errors exit with `2`.
