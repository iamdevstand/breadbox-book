# Format sections

Per-format options live under `[formats.<name>]`. Use only the options documented in the individual
format guide. Empty sections are valid.

Breadbox parses every `[formats.<name>]` section when it loads the config, even when you did not
select that format. Unknown keys or wrong value types in any section are errors.

| Format | Guide |
| --- | --- |
| [`raw`](../formats/raw.md) | No options. |
| [`deb`](../formats/deb.md) | Debian options. |
| [`pkg`](../formats/pkg.md) | Arch package options. |
| [`rpm`](../formats/rpm.md) | RPM options. |
| [`appimage`](../formats/appimage.md) | No options. |

```toml
[formats.raw]
[formats.appimage]
```

See the [format guides](../formats/index.md) for host tools, project requirements and artifact names.
