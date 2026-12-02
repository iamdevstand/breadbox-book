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
the `[formats]` table, so options such as `[formats.deb] shlibdeps` can change the tool list. It does
not validate the other config sections.

`[formats]` values can contain interpolation tokens. If they use `${manifest:...}` or `${build:...}`,
`doctor` needs Cargo metadata to resolve them. When `cargo` is unavailable, `doctor` stops with an
error instead of printing the normal dependency report.

```text
error: cargo is required to interpolate [formats] in the breadbox config
```

`doctor` only uses interpolation to read `[formats]` options. Build profile and output directory
values do not affect the dependency check.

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

`doctor` exits with `0` when all required tools are present and `1` when any are missing or config
interpolation fails. Usage errors exit with `2`.
