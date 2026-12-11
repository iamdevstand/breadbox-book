# pkg

`pkg` builds an Arch Linux package with `makepkg` and needs `fakeroot`. It is available only on Linux.
Breadbox runs `makepkg --skipinteg --nodeps`. It skips integrity checks for the generated `PKGBUILD`
and does not resolve dependencies. Declare runtime dependencies with `extra-depends`. See the
[format overview](index.md) for tools and architecture names.

When `namcap = true`, Breadbox runs `namcap` on the built package. Errors fail the build. Warnings
are printed but do not fail it.

## Project requirements

| Field | Requirement |
| --- | --- |
| `package.name` | ASCII letters are lowercased. `_` becomes `-`. Use letters, digits, `@`, `.`, `+` and `-`. The first character is a letter or digit. |
| `package.version` | Use ASCII letters, digits, `.`, `_`, `-` and `+`. `-` and `+` become `_`. The first character is a letter or digit. |

## Config

Required root keys:

| Key | Description |
| --- | --- |
| `description-short` | Package summary. Used as `pkgdesc`. |
| `license-name` | Used as the package `license` list. Single-line. |
| `publisher` | Used as `PACKAGER`. Single-line. |

`homepage` is also required when `namcap = true`.

The optional `linux.epoch` is written as `epoch=` in the generated `PKGBUILD` and included in the
artifact filename.

Set `[linux] identifier` as shown in [Linux settings](../configuration/linux.md), then add options
under `[formats.pkg]`.

| Option | Default | Description |
| --- | --- | --- |
| `extra-depends` | `[]` | Extra package dependencies. Keep entries on one line and use only ASCII letters, digits and `@ . _ + - < = > :`. |
| `namcap` | `false` | Analyze the built package with `namcap`. [`breadbox doctor`](../cli/doctor.md) also checks for `namcap` when this is enabled. |

```toml
[formats.pkg]
extra-depends = ["glibc", "bash"]
namcap = true
```

Install files with `role = "config"` are added to the package backup list. See
[Install files](../configuration/install.md).

## Output

```text
<name>-<version>-1-<pkg-arch>.pkg.tar.zst
```

When `linux.epoch` is set, it appears in the filename after the package name:

```text
<name>-<epoch>:<version>-1-<pkg-arch>.pkg.tar.zst
```
