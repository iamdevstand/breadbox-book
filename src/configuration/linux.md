# Linux desktop and icons

The `[linux]` table controls the `.desktop` file and icons used by Linux package formats. Breadbox
checks it when you select one of those formats.

## `[linux.icons]`

Keys are icon sizes and values are file paths.

| Key | Value requirement |
| --- | --- |
| `scalable` | The path must end in `.svg`. |
| `WxH` | Both parts must parse as `u32`. The path must end in `.png` or `.xpm`. |

Breadbox lowercases the extension before it checks it. It does not inspect file contents. Each path
must name an existing file. Relative paths use the project root. Absolute paths are used as written.
Breadbox places icons at:

```text
usr/share/icons/hicolor/<size>/apps/<identifier>.<ext>
```

Without a template, breadbox adds `Icon=<identifier>` when you configure at least one icon. With a
template, add `Icon=` to the template or to `[linux.desktop]` yourself. `appimage` needs at least one
icon and a non-empty `Icon=` value in the final desktop entry. It prefers `scalable` and otherwise
picks the largest icon by `width * height`. The final icon filename must omit the extension or use
the preferred icon extension.

```toml
[linux.icons]
scalable = "icons/app.svg"
64x64 = "icons/app-64.png"
128x128 = "icons/app-128.png"
```

## `[linux.desktop]`

`template` is an optional path to a desktop template file. A blank value is treated as unset. If you
set it, the file must exist. Relative paths use the project root. Absolute paths are used as written.
Any other valid string key becomes an entry in the generated `[Desktop Entry]` section.

```toml
[linux.desktop]
template = "assets/app.desktop"
StartupWMClass = "myapp"
Comment = "Example desktop application"
```

Breadbox ignores keys named `template` and keys containing `=`, `[`, `]` or line breaks. It replaces
carriage returns and line feeds in every emitted value with spaces.

Without a template, breadbox writes these entries:

| Key | Value |
| --- | --- |
| `Name` | `app-name` or the package name. |
| `Exec` | Binary name. |
| `Type` | `Application`. |
| `Categories` | `categories` from the root config. |
| `Comment` | Package description. |
| `StartupWMClass` | Binary name. |
| `Icon` | `identifier`, when icons are configured. |

Component entries are applied first. Valid `[linux.desktop]` keys can override component entries.
