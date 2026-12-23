# License component

`[components.license]` adds a license file to packages.

| Property | Value |
| --- | --- |
| Supported targets | Linux formats and Windows formats |

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `license-file` | string | None | Path to a license file. Setting it enables the component. |

```toml
[components.license]
license-file = "LICENSE"
```

When a supported package format is selected, the path must be non-blank and name an existing file.
Relative paths use the project root. Absolute paths are used as written.

## Install locations

Breadbox places the license file at the format-specific location below. `raw` does not include this
component.

| Format | Destination |
| --- | --- |
| `raw` | Not included |
| `deb` | `usr/share/doc/<deb-package-name>/copyright` |
| `pkg` | `usr/share/licenses/<pkg-package-name>/<filename>` |
| `rpm` | `usr/share/licenses/<rpm-package-name>/<filename>` |
| `appimage` | `<filename>` at the AppDir root |
| `inno` | `<filename>` in the app install directory (`{app}`) |
| `wix` | `<filename>` in the app install directory (`APPLICATIONFOLDER`) |

For Inno Setup, this installs the license file. To show a license page in the installer wizard,
also set `[formats.inno] license-file` (or the same path). See [inno](../formats/inno.md).

For WiX, this installs the license file. To show a license page in the MSI wizard, also set
`[formats.wix] license-file` (or the same path). See [wix](../formats/wix.md).
