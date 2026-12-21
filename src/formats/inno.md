# inno

`inno` builds a Windows installer with Inno Setup. It is available only on Windows. See the
[format overview](index.md) for tools and architecture names.

## Project requirements

- One buildable binary or `package.default-run` in your `Cargo.toml`.
- `[windows] app-id` must be set to a GUID.

## Config

Set `[windows] app-id` as shown in [Windows settings](../configuration/windows.md). `windows.icon`
is optional.

Add options under `[formats.inno]`:

| Option | Default | Description |
| --- | --- | --- |
| `license-file` | Unset | Path to a license file shown on the installer license page. The file must exist. |
| `wizard-image` | Unset | Wizard image file passed to Inno Setup (`WizardImageFile`). |
| `wizard-small-image` | Unset | Small wizard image file passed to Inno Setup (`WizardSmallImageFile`). |
| `changes-environment` | `false` | Emit `ChangesEnvironment=yes`. |

```toml
[formats.inno]
license-file = "LICENSE"
wizard-image = "assets/wizard-image.bmp"
wizard-small-image = "assets/wizard-small.bmp"
changes-environment = true
```

Relative paths use the project root. Absolute paths are used as written.

## Install scope

Set `[windows] install-scope` as shown in [Windows settings](../configuration/windows.md).

| Value | Default folder | Privileges |
| --- | --- | --- |
| `choose` | `{autopf}` | Lowest by default. Users may elevate in the installer. |
| `user` | `{userpf}` | Lowest. |
| `machine` | `{autopf}` | Administrator. |

With `choose`, Inno Setup emits `PrivilegesRequiredOverridesAllowed=dialog`. Fixed `user` and
`machine` installs do not offer that override.

Windows install files and registry entries are included in the installer. See
[Install files](../configuration/install.md). Components that support Windows packages are also
applied.

## Output

```text
<package-name>_<version>_setup.exe
```

Breadbox writes the installer to `--out-dir` (default: `<project-root>/dist`). It also writes a
generated `setup.iss` in the build temp directory.