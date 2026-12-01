# deb

`deb` builds a Debian package. It is available only on Linux and needs `dpkg-deb`. By default it also
uses `dpkg-shlibdeps` to find dependencies. See the [format overview](index.md) for tools and
architecture names.

## `Cargo.toml` requirements

| Field | Requirement |
| --- | --- |
| `package.name` | ASCII letters are lowercased. `_` becomes `-`. Use letters, digits, `.`, `+` and `-`. The first character is a letter or digit. The name needs at least two characters. |
| `package.description` | Required and single-line. |
| `package.authors[0]` | Required. Used as maintainer. |
| `package.repository` | Optional single-line homepage. |

## Config

Set the shared Linux fields in `[linux]` as shown in
[Linux settings](../configuration/linux.md), then add options under `[formats.deb]`.

| Option | Default | Description |
| --- | --- | --- |
| `extra-depends` | `[]` | Extra `Depends:` clauses. Entries are added after the results from `dpkg-shlibdeps`. Keep entries on one line. |
| `section` | Unset | Control `Section`. Use lowercase letters, digits and hyphens, optionally as `area/section`. Blank values count as unset. |
| `shlibdeps` | `true` | Run `dpkg-shlibdeps`. Set `false` to supply all dependencies yourself. This also removes the tool from [`breadbox doctor`](../cli/doctor.md). |

When `section` is unset or blank, Breadbox omits `Section:` from the package control file.

```toml
[linux]
identifier = "com.example.myapp"
description-long = "Example desktop application"
categories = "Utility"

[formats.deb]
extra-depends = ["ca-certificates", "libc6 (>= 2.34)"]
section = "utils"
```

Install files with `role = "config"` are listed in `DEBIAN/conffiles`. See
[Install files](../configuration/install.md).

## Output

Breadbox converts `-` in the Cargo version to `~` for Debian. The artifact is named:

```text
<deb-package-name>_<debian-version>_<deb-arch>.deb
```
