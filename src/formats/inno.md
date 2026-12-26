# inno

`inno` builds a Windows installer with Inno Setup. See [Format overview](index.md) for host/tools
and architecture mapping.

## Requirements

- One buildable binary, or `package.default-run` in `Cargo.toml`.
- `[windows] app-id` must be set to a GUID.

## Config

Set `[windows] app-id` as shown in [Windows settings](../configuration/windows.md). `windows.icon`
is optional.

Add options under `[formats.inno]`:

| Option | Default | Description |
| --- | --- | --- |
| `license-file` | Unset | License file shown on the installer license page. The file must exist when set. |
| `wizard-image` | Unset | Wizard image file (`WizardImageFile`). |
| `wizard-small-image` | Unset | Small wizard image file (`WizardSmallImageFile`). |
| `changes-environment` | `false` | Emit `ChangesEnvironment=yes`. |

```toml
[formats.inno]
license-file = "LICENSE"
changes-environment = true
```

Relative paths use the project root. Absolute paths are used as written.

## Behavior

- Install scope follows `[windows] install-scope`:

  | Value | Default folder | Privileges |
  | --- | --- | --- |
  | `choose` | `{autopf}` | Lowest by default; user may elevate. Emits `PrivilegesRequiredOverridesAllowed=dialog`. |
  | `user` | `{userpf}` | Lowest. |
  | `machine` | `{autopf}` | Administrator. |

- Windows install files, features, registry entries, environment entries and supported components
  are included. See [Install](../install/index.md) and
  [Components](../components/index.md). Runtime dependency checks can block installer start when
  required runtime dependencies are missing.
- Files can target any Windows install root (`root`) and be scoped by `condition` when
  `install-scope = "choose"`. Install roots map to Inno Setup constants such as `{app}`, `{userdocs}`,
  `{userprofile}`, `{localappdata}`, `{userappdata}`, `{autopf}`, `{autocf}` and `{commonappdata}`.
  Features become Inno Setup `[Components]` entries. Files and registry entries reference them with
  `Components:`.
- Registry kinds supported: `string`, `expand-string`, `dword`, `qword`, `binary` and `none`. All
  registry flags are supported.
- Environment entries emit custom Pascal code and set `ChangesEnvironment=yes` automatically.
  `changes-environment` is still available to set it explicitly.
- `license-file` here controls the installer license page. The [License component](../components/license.md)
  controls installing the license file into `{app}`.

## Output

```text
<package-name>_<version>_setup.exe
```

Breadbox writes the installer to `--out-dir` and a generated `setup.iss` in the build temp
directory.
