# Configuration reference

Breadbox configuration is optional. If `<project-root>/breadbox.toml` does not exist and you do not
pass `--config`, Breadbox uses defaults. `init` creates a starter config from `Cargo.toml`.

The file is TOML. Use the keys shown in the reference. Unsupported keys are errors.
`[linux.desktop]` accepts your own entry keys and `[linux.desktop.actions]` adds desktop actions.
`[linux.icons]` uses size keys that you choose.
Strings can contain `${namespace:key}` tokens with optional type conversions. See
[Interpolation](interpolation.md).

Which keys you need depends on the formats you select. A `raw`-only build needs no extra config.
Linux package formats need `identifier` in `[linux]`. Windows package formats need `app-id` in
`[windows]`. The `deb`, `pkg` and `rpm` formats also need packaging metadata at the root. Some of
that metadata is required only by specific formats. See the [format guides](../formats/index.md).

## Path rules

Absolute paths are used as written. Relative paths are joined to the absolute project root, even when
the config file is elsewhere. Linux install destinations are absolute virtual paths inside the
package. Breadbox removes the leading `/` when it places Linux files. Windows install destinations
are relative paths under the app install directory.

## Chapters

- [Root keys](root.md): top-level fields and test settings.
- [Components](components.md): license files and browser registration.
- [Linux settings](linux.md): shared fields, icons, desktop entries and actions.
- [Windows settings](windows.md): Windows app ID, icon, install scope and shortcuts.
- [Install files](install.md): extra files, Windows features and registry entries.
- [Format sections](formats.md): allowed formats and `[formats.<name>]` options.
- [Interpolation](interpolation.md): `${config:}`, `${manifest:}`, `${build:}` and `${var:}` tokens.

## Complete default configuration

This is the full default structure. Empty tables are optional and can be omitted. Keys shown as
comments have no built-in value and are omitted unless you set them. `app-name` falls back to the
package name when unset.

```toml
# app-name = "My App"
# description-short = "Example desktop application"
# description-long = "Example desktop application with a small settings window"
# homepage = "https://example.com/myapp"
# license-name = "MIT"
# publisher = "Example Dev <dev@example.com>"

[components.browser-registration]
enabled = false

[components.license]
# license-file = "LICENSE"

[linux]
# identifier = "com.example.myapp"
# epoch = 1

[linux.icons]

[linux.desktop]

[linux.desktop.actions]

[windows]
# app-id = "00000000-0000-0000-0000-000000000000"
# icon = "assets/app-icon.ico"
install-scope = "choose"
allow-desktop-shortcut = false
allow-start-menu-shortcut = true

[install]

[formats]
# allowed = ["deb", "rpm"]

[formats.deb]
extra-depends = []
pre-depends = []
recommends = []
suggests = []
enhances = []
conflicts = []
breaks = []
provides = []
replaces = []
shlibdeps = true
# section = "utils"
# priority = "optional"

[formats.pkg]
extra-depends = []
optdepends = []
provides = []
conflicts = []
replaces = []
pkgrel = "1"
namcap = false

[formats.rpm]
extra-requires = []
provides = []
conflicts = []
obsoletes = []
recommends = []
suggests = []
supplements = []
enhances = []
# vendor = "Example Dev"

[formats.raw]

[formats.appimage]
libraries = []
exclude-libraries = []

[formats.inno]
# license-file = "LICENSE"
# wizard-image = "assets/wizard-image.bmp"
# wizard-small-image = "assets/wizard-small.bmp"
changes-environment = false

[formats.wix]
# license-file = "LICENSE.rtf"
# banner-image = "assets/wix-banner.png"
# dialog-image = "assets/wix-dialog.png"

[tests]
mode = "off"
```