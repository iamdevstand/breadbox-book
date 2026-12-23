# deb

`deb` builds a Debian package. See [Format overview](index.md) for host/tools and architecture
mapping.

## Requirements

| Field | Requirement |
| --- | --- |
| `package.name` | Convertible to a Debian package name: ASCII letters lowercased, `_` becomes `-`; allowed chars are letters, digits, `.`, `+`, `-`; first char is a letter or digit; length >= 2. |
| `package.version` | Used as the Debian version (`-` becomes `~`). |
| Config | `description-short`, `description-long`, `publisher` are required. |

## Config

Set `[linux] identifier` as shown in [Linux settings](../configuration/linux.md), then add options
under `[formats.deb]`.

| Option | Default | Description |
| --- | --- | --- |
| `extra-depends` | `[]` | Extra `Depends:` clauses, appended after `dpkg-shlibdeps` results. |
| `pre-depends` | `[]` | `Pre-Depends:` clauses. |
| `recommends` | `[]` | `Recommends:` clauses. |
| `suggests` | `[]` | `Suggests:` clauses. |
| `enhances` | `[]` | `Enhances:` clauses. |
| `conflicts` | `[]` | `Conflicts:` clauses. |
| `breaks` | `[]` | `Breaks:` clauses. |
| `provides` | `[]` | `Provides:` clauses. |
| `replaces` | `[]` | `Replaces:` clauses. |
| `section` | Unset | Control `Section:` (`area/section` allowed). Blank counts as unset. |
| `priority` | Unset | Control `Priority:` (`required`, `important`, `standard`, `optional`). Blank counts as unset. |
| `shlibdeps` | `true` | Run `dpkg-shlibdeps`. Set `false` to supply all dependencies yourself (also removes the tool from `breadbox doctor`). |

```toml
[formats.deb]
extra-depends = ["ca-certificates", "libc6 (>= 2.34)"]
recommends = ["fonts-noto-color-emoji"]
section = "utils"
priority = "optional"
```

## Behavior

- Relation clauses are trimmed, empty entries removed, and passed through as-is after newline
  checks (Breadbox does not validate Debian dependency syntax). Duplicate `Depends` entries are
  removed after merging `dpkg-shlibdeps` output with `extra-depends`.
- When `section` or `priority` is unset/blank, the field is omitted from control.
- `linux.epoch` is prefixed to control `Version:` as `<epoch>:<version>` (not in filename).
- Install-file role handling is documented in [Linux files](../install/linux/files.md).
- License placement is defined by the [License component](../components/license.md).

## Output

```text
<deb-package-name>_<debian-version>_<deb-arch>.deb
```

The Cargo version has `-` converted to `~` for Debian.
