# pkg

`pkg` builds an Arch Linux package with `makepkg` and needs `fakeroot`. It is available only on Linux.

## Host tools

| Tool | Install hint |
| --- | --- |
| `makepkg` | Usually provided by `pacman` on Arch-based systems. |
| `fakeroot` | Usually provided by `base-devel` on Arch-based systems. |

Common install commands:

| Distro | Command |
| --- | --- |
| Arch-based | `sudo pacman -S base-devel` |
| Other distros | Install `makepkg` and `fakeroot` equivalents from your package manager. |

`makepkg` is an Arch tool, so other distributions may not package it under the same name.

Check with:

```text
breadbox doctor --format pkg
```

## `Cargo.toml` requirements

| Field | Requirement |
| --- | --- |
| `package.name` | Must convert to an Arch package name. ASCII letters are lowercased and `_` becomes `-`. Use letters, digits, `@`, `.`, `+` and `-`. The first character is a letter or digit. |
| `package.version` | Must convert. Use ASCII letters, digits, `.`, `_`, `-` and `+` only. `-` and `+` become `_`. The first character is a letter or digit. |
| `package.description` | Required and single-line. |
| `package.license` | Required and single-line. |
| `package.authors[0]` | Required and single-line. |
| `package.repository` | Optional and single-line. |

## Config

`pkg` requires the root keys `identifier`, `description-long` and `categories`. You can also set:

```toml
identifier = "com.example.myapp"
description-long = "Example desktop application"
categories = "Utility"

[formats.pkg]
extra-depends = ["glibc", "bash"]
```

Breadbox trims `extra-depends` entries, ignores blanks and writes them into the PKGBUILD `depends=()`
array. Each entry may contain only ASCII letters, digits and `@ . _ + - < = > :`.

Install files with `role = "config"` are added to the PKGBUILD `backup=()` array. See
[Install files](../configuration/install.md).

## Package layout and output

Breadbox writes a PKGBUILD in the temporary build directory and sets `PKGEXT=.pkg.tar.zst`,
`PKGDEST` and `PACKAGER` for `makepkg`. It places the binary at `usr/bin/<binary-name>` along with
the desktop file, icons, the configured license component and any configured install files.

The artifact is named:

```text
<name>-<version>-1-<pkg-arch>.pkg.tar.zst
```

Breadbox copies the finished package to `--out-dir`, which defaults to `<project-root>/dist`.

Architecture mapping:

| Breadbox arch | Arch package arch |
| --- | --- |
| `x86` | `i686` |
| `x86_64` | `x86_64` |
| `arm` | `armv7h` |
| `aarch64` | `aarch64` |
