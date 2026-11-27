# deb

`deb` builds a Debian package with `dpkg-deb` and uses `dpkg-shlibdeps` to find dependencies for ELF
files. It is available only on Linux.

## Host tools

| Tool | Install hint |
| --- | --- |
| `dpkg-shlibdeps` | Install `dpkg-dev` on a dpkg-based system. |
| `dpkg-deb` | Install `dpkg` on a dpkg-based system. |

Common install commands:

| Distro | Command |
| --- | --- |
| Debian/Ubuntu | `sudo apt install dpkg-dev dpkg` |
| Arch | `sudo pacman -S dpkg` |
| Fedora/RHEL | `sudo dnf install dpkg dpkg-devel` |

Check with:

```text
breadbox doctor --format deb
```

## `Cargo.toml` requirements

| Field | Requirement |
| --- | --- |
| `package.name` | Must convert to a Debian package name. ASCII letters are lowercased and `_` becomes `-`. Use letters, digits, `.`, `+` and `-`. The first character is a letter or digit. At least two characters. |
| `package.description` | Required and single-line. |
| `package.authors[0]` | Required. Used as maintainer. |
| `package.repository` | Optional single-line homepage. |

## Config

`deb` requires the root keys `identifier`, `description-long` and `categories`. You can also set:

```toml
identifier = "com.example.myapp"
description-long = "Example desktop application"
categories = "Utility"

[linux.icons]
scalable = "icons/myapp.svg"

[formats.deb]
extra-depends = ["ca-certificates", "libc6 (>= 2.34)"]
```

Breadbox trims `extra-depends` entries and ignores blanks. It rejects line feeds and carriage returns
in the remaining values. It appends the entries to the generated `Depends:` field after the
`dpkg-shlibdeps` results.

Install files with `role = "config"` are listed in `DEBIAN/conffiles`. See
[Install files](../configuration/install.md).

## Package layout and output

Breadbox places the binary at `usr/bin/<binary-name>`, the desktop file at
`usr/share/applications/<identifier>.desktop`, icons under `usr/share/icons/hicolor/`, the configured
license component at `usr/share/doc/<deb-package-name>/copyright` and any configured install files.
It then runs `dpkg-deb` on the staged tree to make the package.

Breadbox converts the Cargo version to a Debian version by replacing `-` with `~`. The artifact is
named:

```text
<deb-package-name>_<debian-version>_<deb-arch>.deb
```

Breadbox copies the finished package to `--out-dir`, which defaults to `<project-root>/dist`.

Architecture mapping:

| Breadbox arch | Debian arch |
| --- | --- |
| `x86` | `i386` |
| `x86_64` | `amd64` |
| `arm` | `armhf` |
| `aarch64` | `arm64` |
