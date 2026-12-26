# Configuration reference

Breadbox configuration is optional. If `<project-root>/breadbox.toml` does not exist and you do not
pass `--config`, Breadbox uses defaults. `init` creates a starter config from `Cargo.toml`.

The file is TOML. Unsupported keys are errors. `[linux.desktop]` accepts desktop entry keys and
`[linux.desktop.actions]` adds actions. `[linux.icons]` uses size keys that you choose.
Strings can contain `${namespace:key}` tokens with optional type conversions. See
[Interpolation](interpolation.md).

Which keys you need depends on the selected format. See the
[format matrix](../formats/index.md) and each format page for required config.

## Path rules

Absolute paths are used as written. Relative paths are joined to the absolute project root, even when
the config file is elsewhere. Linux install destinations are absolute virtual paths inside the
package. Breadbox removes the leading `/` when it places Linux files. Windows install destinations
are relative paths under the selected Windows install root (`app` by default).

## Chapters

- [Root keys](root.md): top-level fields and test settings.
- [Linux settings](linux.md): shared fields, icons, desktop entries and actions.
- [Windows settings](windows.md): Windows app ID, icon, install scope and shortcuts.
- [Format sections](formats.md): `formats.allowed` and per-format option sections.
- [Interpolation](interpolation.md): `${config:}`, `${manifest:}`, `${build:}` and `${var:}` tokens.

For extra files and Windows installer entries, see [Install](../install/index.md). For optional
extras, see [Components](../components/index.md).

## Minimal skeleton

This shows the structure. Omit sections you don't need. For per-format options and defaults, see the
[format matrix](../formats/index.md) and its per-format pages. For a generated starter, run
`breadbox init`.

```toml
# app-name = "My App"
# description-short = "Example desktop application"
# description-long = "Longer description"
# homepage = "https://example.com/myapp"
# license-name = "MIT"
# publisher = "Example Dev <dev@example.com>"

[components.license]
# license-file = "LICENSE"

[components.browser-registration]
enabled = false

# [components.completions] / [components.third-party-licenses] / [components.add-to-path] / [components.runtime-dependencies]

[linux]
# identifier = "com.example.myapp"
# epoch = 1

[linux.icons]
# 64x64 = "icons/app-64.png"

[linux.desktop]
# Categories = ["Utility"]

[windows]
# app-id = "00000000-0000-0000-0000-000000000000"
# icon = "assets/app-icon.ico"
install-scope = "choose"
allow-desktop-shortcut = false
allow-start-menu-shortcut = true

[install]
# [install.linux.files.<id>] / [install.windows.files.<id>]
# [install.windows.features.<id>] / [install.windows.registry.<id>] / [install.windows.environment.<id>]

[formats]
# allowed = ["deb", "rpm"]

[formats.deb]
# per-format options (see ../formats/deb.md)

[tests]
mode = "off"

[clippy]
mode = "off"
```
