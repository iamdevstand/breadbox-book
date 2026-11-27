# breadbox doctor

```text
breadbox doctor [OPTIONS]
```

Checks `cargo` and the host tools required by the selected formats. Its only command option is
`--format`. Global path options also work. `--format` works the same way as it does for `build`.

```text
breadbox doctor
breadbox doctor --format deb,rpm
breadbox doctor -f appimage
```

## Output

```text
breadbox dependency check
  ok       cargo
  ok       dpkg-shlibdeps
  ok       dpkg-deb
  missing  rpmbuild (Install rpmbuild (usually provided by rpm-build/rpm-tools))
error: missing host dependencies
```

## What is checked

| Format | Required host tools |
| --- | --- |
| `raw` | None beyond `cargo`. |
| `deb` | `dpkg-shlibdeps`, `dpkg-deb` |
| `pkg` | `makepkg`, `fakeroot` |
| `rpm` | `rpmbuild` |
| `appimage` | `wget`, `sha256sum` |

Breadbox looks for tools on `PATH`. On Windows, it also checks `PATHEXT`.

`doctor` uses the project root and selected formats. It does not read your `Cargo.toml` or
`breadbox.toml` and it ignores `--manifest-path` and `--config`.

## Exit codes

`doctor` exits with `0` when all required tools are present and `1` when any are missing. Usage
errors exit with `2`.
