# Windows settings

The `[windows]` table configures Windows package formats.

| Key | Type | Default | Required | Description |
| --- | --- | --- | --- | --- |
| `app-id` | string | None | For Windows package formats | Application GUID in `8-4-4-4-12` form. |
| `icon` | string | None | No | Path to a `.ico` file used by the installer. See the format guides for requirements. |
| `install-scope` | enum | `choose` | No | `choose`, `user`, or `machine`. |
| `allow-desktop-shortcut` | bool | `false` | No | Create a desktop shortcut. |
| `allow-start-menu-shortcut` | bool | `true` | No | Create a Start menu shortcut. |

```toml
[windows]
app-id = "1f6d5a18-040d-4f35-a8c1-5aca9cb928ea"
icon = "assets/app-icon.ico"
install-scope = "choose"
allow-desktop-shortcut = true
```

`app-id` must be a GUID with 8, 4, 4, 4 and 12 hexadecimal digits separated by hyphens. Breadbox
requires it when you select a Windows package format.

When set, `icon` must point to an existing `.ico` file. Relative paths use the project root.
Absolute paths are used as written. Each Windows format guide says whether an icon is required.

## Install scope

`install-scope` controls whether an installer targets the current user, all users or lets the user
choose during setup.

| Value | Behavior |
| --- | --- |
| `choose` | Default. Let the installer present the scope choice during setup. |
| `user` | Always install for the current user. |
| `machine` | Always install for all users. |

The exact dialog, privilege behavior and install folder depend on the selected format. See the
[Inno Setup](../formats/inno.md) and [WiX](../formats/wix.md) guides for format-specific behavior.

## Shortcuts

`allow-start-menu-shortcut` and `allow-desktop-shortcut` control whether the installer creates
shortcuts. Start menu shortcuts are enabled by default; desktop shortcuts are disabled by default.
Each Windows format guide describes where shortcuts are placed.
