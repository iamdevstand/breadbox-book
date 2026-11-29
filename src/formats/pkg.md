# pkg

`pkg` builds an Arch Linux package with `makepkg` and needs `fakeroot`. It is available only on Linux.
Breadbox runs `makepkg --skipinteg --nodeps`. It skips integrity checks for the generated `PKGBUILD`
and does not resolve dependencies. Declare runtime dependencies with `extra-depends`. See the
[format overview](index.md) for tools and architecture names.

When `namcap = true`, Breadbox runs `namcap` on the built package. Errors fail the build. Warnings
are printed but do not fail it.

## `Cargo.toml` requirements

| Field | Requirement |
| --- | --- |
| `package.name` | Converts to an Arch package name. Use letters, digits, `@`, `.`, `+` and `-`. `_` becomes `-`. The first character is a letter or digit. |
| `package.version` | Use ASCII letters, digits, `.`, `_`, `-` and `+`. `-` and `+` become `_`. The first character is a letter or digit. |
| `package.description` | Required and single-line. |
| `package.license` | Required and single-line. |
| `package.authors[0]` | Required and single-line. |
| `package.repository` | Optional and single-line. |

## Config

Set the shared Linux fields in `[linux]` as shown in
[Linux settings](../configuration/linux.md), then add options under `[formats.pkg]`.

| Option | Default | Description |
| --- | --- | --- |
| `extra-depends` | `[]` | Extra package dependencies. Keep entries on one line and use only ASCII letters, digits and `@ . _ + - < = > :`. |
| `namcap` | `false` | Analyze the built package with `namcap`. [`breadbox doctor`](../cli/doctor.md) also checks for `namcap` when this is enabled. |

```toml
[linux]
identifier = "com.example.myapp"
description-long = "Example desktop application"
categories = "Utility"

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
