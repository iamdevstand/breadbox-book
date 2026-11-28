# Linux desktop and icons

The `[linux]` table holds the shared fields and files used by Linux package formats. Breadbox checks
them when you select `deb`, `pkg`, `rpm` or `appimage`.

## Shared fields

| Key | Description |
| --- | --- |
| `identifier` | Safe filename component used for the desktop file and icon names. |
| `description-long` | Long description used by `deb` and `rpm`. |
| `categories` | Default desktop `Categories=` value. |

See [Root keys](root.md).

## `[linux.icons]`

Keys are icon sizes and values are file paths.

| Key | Value |
| --- | --- |
| `scalable` | Path to an `.svg` file. |
| `WxH` | Path to a `.png` or `.xpm` file, with numeric width and height. |

Each path must name an existing file. Relative paths use the project root. Absolute paths are used as
written. Icons are installed under `usr/share/icons/hicolor/<size>/apps/<identifier>.<ext>`.

```toml
[linux.icons]
scalable = "icons/app.svg"
64x64 = "icons/app-64.png"
128x128 = "icons/app-128.png"
```

Without a template, Breadbox adds `Icon=<identifier>` when you configure at least one icon.
`appimage` needs at least one icon and a non-empty `Icon=` value in the final desktop entry. If no
`scalable` icon is set, Breadbox uses the largest configured icon.

## `[linux.desktop]`

`template` is an optional path to your own desktop template. Other string keys become entries in the
generated `[Desktop Entry]` section.

```toml
[linux.desktop]
template = "assets/app.desktop"
StartupWMClass = "myapp"
Comment = "Example desktop application"
```

Without a template, Breadbox writes these entries:

| Key | Value |
| --- | --- |
| `Name` | `app-name` or the package name. |
| `Exec` | Binary name. |
| `Type` | `Application`. |
| `Categories` | `linux.categories`. |
| `Comment` | Package description. |
| `StartupWMClass` | Binary name. |
| `Icon` | `linux.identifier`, when icons are configured. |

Component entries are applied first. Valid `[linux.desktop]` keys can override them. See
[Browser registration](components/browser-registration.md).
