# wix

`wix` builds an MSI installer with the WiX toolset. See [Format overview](index.md) for host/tools
and architecture mapping.

## Requirements

- One buildable binary, or `package.default-run` in `Cargo.toml`.
- `[windows] app-id` must be set to a GUID.
- `[windows] icon` must point to an existing `.ico` file. Breadbox checks this during config
  validation, before building.
- WiX CLI and `WixToolset.UI.wixext` must be available (`breadbox doctor` reports both).
- Package version must fit MSI limits: major and minor <= 255, patch <= 65535.
- 32-bit ARM (`arm`) is not supported by WiX (see architecture mapping).

## Config

Set `[windows] app-id` and `[windows] icon` as shown in [Windows settings](../configuration/windows.md).
`[windows] install-scope` controls install scope.

Add options under `[formats.wix]`:

| Option | Default | Description |
| --- | --- | --- |
| `license-file` | Unset | `.rtf` license shown in the installer license page. An empty or zero-byte file is treated as no license. |
| `banner-image` | Unset | Installer banner image. |
| `dialog-image` | Unset | Installer dialog image. |

```toml
[formats.wix]
license-file = "LICENSE.rtf"
```

Relative paths use the project root. Absolute paths are used as written.

## Behavior

- Install scope follows `[windows] install-scope`:

  | Value | MSI package scope | Installer behavior |
  | --- | --- | --- |
  | `choose` | `perUserOrMachine` | Scope dialog after Welcome; selection sets `ALLUSERS` and app folder. |
  | `user` | `perUser` | Current user only. |
  | `machine` | `perMachine` | All users. |

  With `choose`, MSI defaults to per-user until the scope dialog applies a choice. Breadbox uses
  `WIXUI_INSTALLDIR` with `APPLICATIONFOLDER`.

- License page: when `license-file` is unset/empty/zero-byte, `WixUILicenseRtf` is omitted (no
  placeholder license). With a usable `.rtf`: Welcome -> scope -> license for `choose`; fixed scope
  starts at Welcome and shows license only when present. Without a usable license, `choose` flow is
  Welcome -> scope -> Customize.
- Windows install files, features, registry entries, environment entries and supported components
  are included. See [Install](../install/index.md) and
  [Components](../components/index.md). Runtime dependency checks can block installer start when
  required runtime dependencies are missing.
- Files can target any Windows install root (`root`) and be scoped by `condition` when
  `install-scope = "choose"`. Install roots map to WiX standard directories such as
  `APPLICATIONFOLDER`, `PersonalFolder`, `BREADBOX_USERPROFILE` (`[%USERPROFILE]`),
  `LocalAppDataFolder`, `AppDataFolder`, `ProgramFiles6432Folder`, `CommonFiles6432Folder` and
  `CommonAppDataFolder`. Features become child `<Feature>` elements; support `default` selects the
  initial install level.
- Registry kinds supported: `string`, `expand-string`, `dword`, `binary` (`qword`/`none` are
  errors). Supported flags: `delete-key`, `delete-value`, `unins-delete-key`, `unins-delete-value`.
  Other registry flags are rejected for WiX.
- Environment entries emit WiX `<Environment>` elements; `PATH` uses `Part="first"` or
  `Part="last"` and other names use `Part="all"`.
- `license-file` here controls the installer license page. The [License component](../components/license.md)
  controls installing the license file into `APPLICATIONFOLDER`.

## Output

```text
<package-name>_<version>_setup.msi
```

Breadbox writes the installer to `--out-dir` and a generated `setup.wxs` in the build temp
directory.
