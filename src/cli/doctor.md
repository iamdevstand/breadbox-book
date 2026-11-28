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

## What is checked

`doctor` checks `cargo` and the tools listed in the [format overview](../formats/index.md). It loads
the selected `[formats]` config, so options such as `[formats.deb] shlibdeps` can change the tool
list. It does not validate your `Cargo.toml` or other config sections.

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

`doctor` exits with `0` when all required tools are present and `1` when any are missing. Usage
errors exit with `2`.
