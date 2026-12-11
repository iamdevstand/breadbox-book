# rpm

`rpm` builds an RPM package with `rpmbuild`. It is available only on Linux. See the
[format overview](index.md) for tools and architecture names.

## Project requirements

| Field | Requirement |
| --- | --- |
| `package.name` | ASCII letters are lowercased. `_` becomes `-`. Use letters, digits, `.`, `+` and `-`. The first character is a letter or digit. |
| `package.version` | Used as the RPM version. A suffix after the first `-` becomes the release. |

## Config

Required root keys:

| Key | Description |
| --- | --- |
| `description-short` | Package summary. Used as `Summary:`. |
| `description-long` | Long description. May contain several lines. |
| `license-name` | Used as `License:`. Single-line. |

The optional `linux.epoch` value is emitted as `Epoch:`. A value of `0` counts as unset.

Set `[linux] identifier` as shown in [Linux settings](../configuration/linux.md), then add options
under `[formats.rpm]`.

| Option | Default | Description |
| --- | --- | --- |
| `extra-requires` | `[]` | Extra `Requires:` lines. Keep entries on one line. |

```toml
[formats.rpm]
extra-requires = ["bash", "ca-certificates"]
```

Install-file roles control the generated file list. See [Install files](../configuration/install.md).

## Version and output

The Cargo version becomes the RPM version. A suffix after the first `-` becomes the release:
`0.1.0-beta.1` produces version `0.1.0` and release `0.beta.1`. Without a suffix, the release is `1`.
`rpmbuild` chooses the exact filename, including any `.<dist>.` part:

```text
myapp-0.1.0-1.<dist>.x86_64.rpm
```

When `linux.epoch` is set, it is included in the package metadata but not in the filename.
