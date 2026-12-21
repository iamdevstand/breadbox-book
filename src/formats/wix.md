# wix

`wix` builds an MSI installer with the WiX toolset. It is available only on Windows. See the
[format overview](index.md) for tools and architecture names.

## Project requirements

- One buildable binary or `package.default-run` in your `Cargo.toml`.
- `[windows] app-id` must be set to a GUID.
- `[windows] icon` must point to an existing `.ico` file.
- The WiX CLI and `WixToolset.UI.wixext` must be available. `breadbox doctor` reports both.
- The package version must fit WiX MSI version limits: major and minor at most `255`, patch at most
  `65535`.
- WiX supports 32-bit x86 (`x86`), 64-bit x86 (`x86_64`) and 64-bit ARM (`aarch64`). 32-bit ARM (`arm`) is not supported.

## Config

Set `[windows] app-id` and `[windows] icon` as shown in
[Windows settings](../configuration/windows.md). `[windows] install-scope` controls whether the MSI
is per-user, per-machine or lets the user choose. See [Install scope](#install-scope).

Add options under `[formats.wix]`:

| Option | Default | Description |
| --- | --- | --- |
| `license-file` | Unset | Path to a `.rtf` license shown in the installer license page. An empty or zero-byte file is treated as no license. |
| `banner-image` | Unset | Image shown in the installer banner. |
| `dialog-image` | Unset | Image shown on installer dialogs. |

```toml
[formats.wix]
license-file = "LICENSE.rtf"
banner-image = "assets/wix-banner.bmp"
dialog-image = "assets/wix-dialog.bmp"
```

Relative paths use the project root. Absolute paths are used as written.

## Install scope

| `[windows] install-scope` | MSI package scope | Installer behavior |
| --- | --- | --- |
| `choose` | `perUserOrMachine` | Shows a scope dialog after the Welcome page. |
| `user` | `perUser` | Always targets the current user. |
| `machine` | `perMachine` | Always targets all users. |

With `choose`, MSI defaults to per-user until the scope dialog applies an explicit choice. The selected
choice sets `ALLUSERS` and the application folder. Breadbox uses `WIXUI_INSTALLDIR` with
`APPLICATIONFOLDER` so the selected folder is reused by the rest of the wizard.

## License page

When `license-file` is unset, empty, or zero bytes, Breadbox omits `WixUILicenseRtf` and skips WiX's
stock license dialog. This avoids showing WiX's placeholder license text. With a usable `.rtf`, the
flow is Welcome → scope → license for `choose` installs. Without one, it is Welcome → scope →
Customize.

For fixed `user` and `machine` installs, the flow starts at Welcome and goes to the license page only
when a usable license exists.

## Install content

Windows install files and registry entries are included in the installer. See
[Install files](../configuration/install.md). Components that support Windows packages are also
applied.

WiX supports `string`, `expand-string`, `dword` and `binary` registry values. `qword` and `none` are
errors. Supported registry flags are `delete-key`, `delete-value`, `unins-delete-key` and
`unins-delete-value`; unsupported flags are errors.

## Output

```text
<package-name>_<version>_setup.msi
```

Breadbox writes the installer to `--out-dir` (default: `<project-root>/dist`). It also writes a
generated `setup.wxs` in the build temp directory.
