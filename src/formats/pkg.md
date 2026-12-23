# pkg

`pkg` builds an Arch Linux package with `makepkg`. See [Format overview](index.md) for host/tools
and architecture mapping.

## Requirements

| Field | Requirement |
| --- | --- |
| `package.name` | Convertible to an Arch package name: ASCII letters lowercased, `_` becomes `-`; allowed chars are letters, digits, `@`, `.`, `+`, `-`; first char is a letter or digit. |
| `package.version` | Allowed chars: ASCII letters, digits, `.`, `_`, `-`, `+` (`-`/`+` become `_`); first char is a letter or digit. |
| Config | `description-short`, `license-name`, `publisher` are required. `homepage` is also required when `namcap = true`. |

## Config

Set `[linux] identifier` as shown in [Linux settings](../configuration/linux.md), then add options
under `[formats.pkg]`.

| Option | Default | Description |
| --- | --- | --- |
| `extra-depends` | `[]` | Extra package dependencies. Allowed chars: letters, digits and `@ . _ + - < = > :`. |
| `optdepends` | `[]` | Optional dependencies (PKGBUILD `optdepends` strings, e.g. `ffmpeg: media support`). |
| `provides` | `[]` | Provided package names/capabilities. |
| `conflicts` | `[]` | Conflicting packages. |
| `replaces` | `[]` | Replaced packages. |
| `pkgrel` | `"1"` | Package release (positive integer release like `1` or `1.1`, no leading zeros). |
| `namcap` | `false` | Run `namcap` on the built package. When enabled, `breadbox doctor` checks for `namcap`. |

```toml
[formats.pkg]
extra-depends = ["glibc", "bash"]
optdepends = ["ffmpeg: media support"]
pkgrel = "1"
namcap = true
```

## Behavior

- Breadbox runs `makepkg --skipinteg --nodeps` (no integrity checks, no dependency resolution).
  Declare runtime dependencies with `extra-depends`.
- Relation entries are trimmed, empty values removed, duplicates removed; only non-empty arrays are
  emitted.
- When `namcap = true`, `namcap` runs on the built package: errors fail the build, warnings are
  printed.
- `linux.epoch` is written as `epoch=` in the PKGBUILD and included in the artifact name.
- Install-file role handling is documented in [Linux files](../install/linux/files.md).
- License placement is defined by the [License component](../components/license.md).

## Output

```text
<name>-<version>-<pkgrel>-<pkg-arch>.pkg.tar.zst
```

When `linux.epoch` is set:

```text
<name>-<epoch>:<version>-<pkgrel>-<pkg-arch>.pkg.tar.zst
```
