# Format sections

Per-format options live under `[formats.<name>]`. Use only the options documented in the individual
format guide. Empty sections are valid.

## Allowed formats

Set `formats.allowed` to restrict which formats the project can build or check.

```toml
[formats]
allowed = ["rpm"]
```

Omit `allowed` to allow every format supported by the host. When set, `breadbox build` and
`breadbox doctor` reject selected formats outside the list. The list must contain at least one
format and cannot contain empty, unknown or duplicate entries. Matching is case-sensitive, so use
the names listed in the [format guides](../formats/index.md).

Breadbox parses every `[formats.<name>]` section when it loads the config, even when you did not
select that format. Unknown keys or wrong value types in any section are errors.

| Format | Guide |
| --- | --- |
| [`raw`](../formats/raw.md) | No options. |
| [`deb`](../formats/deb.md) | Debian options. |
| [`pkg`](../formats/pkg.md) | Arch package options. |
| [`rpm`](../formats/rpm.md) | RPM options. |
| [`appimage`](../formats/appimage.md) | AppImage options. |
| [`inno`](../formats/inno.md) | Inno Setup options. |
| [`wix`](../formats/wix.md) | WiX MSI options. |

```toml
[formats.raw]
[formats.appimage]
```

See the [format guides](../formats/index.md) for host tools, project requirements and artifact names.