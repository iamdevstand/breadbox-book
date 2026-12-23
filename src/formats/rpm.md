# rpm

`rpm` builds an RPM package with `rpmbuild`. See [Format overview](index.md) for host/tools and
architecture mapping.

## Requirements

| Field | Requirement |
| --- | --- |
| `package.name` | Convertible to an RPM package name: ASCII letters lowercased, `_` becomes `-`; allowed chars are letters, digits, `.`, `+`, `-`; first char is a letter or digit. |
| `package.version` | Used as RPM version; a suffix after the first `-` becomes the release. |
| Config | `description-short`, `description-long`, `license-name` are required. |

## Config

Set `[linux] identifier` as shown in [Linux settings](../configuration/linux.md), then add options
under `[formats.rpm]`.

| Option | Default | Description |
| --- | --- | --- |
| `extra-requires` | `[]` | Extra `Requires:` lines. |
| `provides` | `[]` | `Provides:` lines. |
| `conflicts` | `[]` | `Conflicts:` lines. |
| `obsoletes` | `[]` | `Obsoletes:` lines. |
| `recommends` | `[]` | `Recommends:` lines. |
| `suggests` | `[]` | `Suggests:` lines. |
| `supplements` | `[]` | `Supplements:` lines. |
| `enhances` | `[]` | `Enhances:` lines. |
| `vendor` | Unset | Optional `Vendor:` value (single-line). |

```toml
[formats.rpm]
extra-requires = ["bash", "ca-certificates"]
vendor = "Example Dev"
```

## Behavior

- Relation clauses are kept one per line and passed through to `rpmbuild` as-is (RPM macros can
  expand; malformed clauses fail the build). `rpmbuild` also auto-generates `Requires:` from ELF
  files; use `extra-requires` only for manual additions.
- Root `publisher` is emitted as `Packager:`.
- `linux.epoch` is emitted as `Epoch:` (value `0` counts as unset) and is not included in the
  filename.
- Install-file role handling is documented in [Linux files](../install/linux/files.md).
- RPM file lists contain only files (no `%dir` entries), so packages do not claim directory
  ownership.
- License placement is defined by the [License component](../components/license.md).

## Output

The Cargo version becomes RPM version/release: `0.1.0-beta.1` -> version `0.1.0`, release
`0.beta.1`. Without a suffix, release is `1`. `rpmbuild` chooses the final filename, with an optional `%{?dist}` suffix from the build host (for example `.fc44`):

```text
<name>-<version>-<release><dist?>.<rpm-arch>.rpm
```
