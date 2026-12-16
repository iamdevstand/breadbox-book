# deb

`deb` builds a Debian package. It is available only on Linux and needs `dpkg-deb`. By default it also
uses `dpkg-shlibdeps` to find dependencies. See the [format overview](index.md) for tools and
architecture names.

## Project requirements

| Field | Requirement |
| --- | --- |
| `package.name` | ASCII letters are lowercased. `_` becomes `-`. Use letters, digits, `.`, `+` and `-`. The first character is a letter or digit. The name needs at least two characters. |
| `package.version` | Used as the Debian version. `-` becomes `~`. |

## Config

Required root keys:

| Key | Description |
| --- | --- |
| `description-short` | Package summary. Used as the first `Description:` line. |
| `description-long` | Long description. May contain several lines. |
| `publisher` | Used as `Maintainer:`. Single-line. |

The optional `linux.epoch` is prefixed to the control file `Version:` as `<epoch>:<version>`. It does
not appear in the artifact filename.

Set `[linux] identifier` as shown in [Linux settings](../configuration/linux.md), then add options
under `[formats.deb]`.

| Option | Default | Description |
| --- | --- | --- |
| `extra-depends` | `[]` | Extra `Depends:` clauses. Entries are added after the results from `dpkg-shlibdeps`. Keep entries on one line. |
| `pre-depends` | `[]` | `Pre-Depends:` clauses. Keep entries on one line. |
| `recommends` | `[]` | `Recommends:` clauses. Keep entries on one line. |
| `suggests` | `[]` | `Suggests:` clauses. Keep entries on one line. |
| `enhances` | `[]` | `Enhances:` clauses. Keep entries on one line. |
| `conflicts` | `[]` | `Conflicts:` clauses. Keep entries on one line. |
| `breaks` | `[]` | `Breaks:` clauses. Keep entries on one line. |
| `provides` | `[]` | `Provides:` clauses. Keep entries on one line. |
| `replaces` | `[]` | `Replaces:` clauses. Keep entries on one line. |
| `section` | Unset | Control `Section`. Use lowercase letters, digits and hyphens, optionally as `area/section`. Blank values count as unset. |
| `priority` | Unset | Control `Priority:`. One of `required`, `important`, `standard`, `optional`. Blank values count as unset. |
| `shlibdeps` | `true` | Run `dpkg-shlibdeps`. Set `false` to supply all dependencies yourself. This also removes the tool from [`breadbox doctor`](../cli/doctor.md). |

When `section` or `priority` is unset or blank, Breadbox omits that field from the package control
file. Relation fields are passed to the control file as-is after trimming and removing empty
entries. Breadbox does not validate Debian dependency syntax beyond rejecting newlines. Duplicate
`Depends` entries are removed after merging `dpkg-shlibdeps` output with `extra-depends`.

```toml
[formats.deb]
extra-depends = ["ca-certificates", "libc6 (>= 2.34)"]
recommends = ["fonts-noto-color-emoji"]
section = "utils"
priority = "optional"
```

Install files with `role = "config"` are listed in `DEBIAN/conffiles`. See
[Install files](../configuration/install.md).

## Output

Breadbox converts `-` in the Cargo version to `~` for Debian. When `linux.epoch` is set, the control
file `Version:` becomes `<epoch>:<version>`. The artifact filename omits the epoch and is named:

```text
<deb-package-name>_<debian-version>_<deb-arch>.deb
```
