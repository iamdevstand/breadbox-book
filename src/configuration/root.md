# Root keys

Most root keys in `breadbox.toml` are optional. Linux package formats need `identifier` in
`[linux]`. Windows package formats need `app-id` in `[windows]`. The `deb`, `pkg` and `rpm` formats
also need packaging metadata at the root. The exact metadata keys depend on the formats you select.
See [Linux settings](linux.md), [Windows settings](windows.md) and the
[format guides](../formats/index.md).

| Key | Type | Default | Required | Description |
| --- | --- | --- | --- | --- |
| `app-name` | string | Package name | No | Application name in the desktop file, summaries and `info` output. |
| `description-short` | string | None | For `deb`, `pkg`, `rpm` | Short package summary. Single-line. |
| `description-long` | string | None | For `deb`, `rpm` | Long package description. May contain several lines. |
| `homepage` | string | None | For `pkg` with `namcap` | Project URL used by package formats. Single-line. |
| `license-name` | string | None | For `pkg`, `rpm` | License name used by package formats. Single-line. |
| `publisher` | string | None | For `deb`, `pkg` | Maintainer or packager. Single-line. |
| `components` | table | Empty | No | Optional components. See [Components](components.md). |
| `linux` | table | Empty | For Linux package formats | Identifier, epoch, icons, desktop entries and actions. See [Linux settings](linux.md). |
| `windows` | table | Empty | For Windows package formats | App ID, icon, install scope and shortcuts. See [Windows settings](windows.md). |
| `install` | table | Empty | No | Extra files and registry entries. See [Install files](install.md). |
| `formats` | table | Empty | No | Allowed formats and per-format options. See [Format sections](formats.md). |
| `tests` | table | Off | No | Cargo test gate. See [Tests](#tests). |

Blank metadata values count as unset. `description-short`, `homepage`, `license-name` and
`publisher` must be single-line. `description-long` can contain several lines.

## `app-name`

`app-name` overrides the package name from `Cargo.toml` in user-facing output. A blank value counts as
unset.

## Packaging metadata

Package formats read their metadata from root keys. They do not read it from `Cargo.toml`
automatically. Use [interpolation](interpolation.md) when you want to copy values from Cargo.

```toml
app-name = "Example App"
description-short = "Example desktop application"
description-long = "Example desktop application with a small settings window"
homepage = "https://example.com/myapp"
license-name = "MIT"
publisher = "Example Dev <dev@example.com>"
```

- `description-short` is the package summary. It also supplies the default desktop `Comment`.
- `description-long` is the long description used by `deb` and `rpm`.
- `homepage` is used as `Homepage:` in deb, `url=` in pkg and `URL:` in rpm.
- `license-name` is used by `pkg` and `rpm`.
- `publisher` is used as the deb maintainer, the pkg packager and the rpm `Packager:` value.

Each format requires a different subset. See the [format guides](../formats/index.md).

## Linux fields

The `[linux]` table holds the identifier, package epoch, icons, desktop entries and actions. See
[Linux settings](linux.md).

```toml
[linux]
identifier = "com.example.myapp"
epoch = 1

[linux.desktop]
Categories = ["Utility"]
```

- `identifier` becomes the `.desktop` filename and icon basename. Use one safe filename component:
  ASCII letters, digits, `.`, `_` or `-`, not `.` or `..`.
- `epoch` is the optional positive package epoch for `deb`, `pkg` and `rpm`. A value of `0` counts as
  unset.
- There is no `linux.categories` key. Set `Categories` under `[linux.desktop]` when you need it.

## Windows fields

The `[windows]` table holds the Windows app ID, installer icon, install scope and shortcut toggles.
See [Windows settings](windows.md).

```toml
[windows]
app-id = "1f6d5a18-040d-4f35-a8c1-5aca9cb928ea"
icon = "assets/app-icon.ico"
install-scope = "choose"
allow-desktop-shortcut = true
```

## Tests

By default, `build` does not run tests. Add `[tests]` and set `mode` to run `cargo test` before the
binary build:

```toml
[tests]
mode = "warn"
```

| Mode | Behavior |
| --- | --- |
| `off` | Do not run tests. |
| `warn` | Run tests and continue after a failure. |
| `block` | Run tests and stop the build on failure. |

With no `[tests]` table or with an empty `[tests]` table, the mode is `off`. Set `mode = "warn"` or
`mode = "block"` to enable the test gate. Use `breadbox build --tests <MODE>` to override the config
for one build.

## Minimal example

```toml
app-name = "Example App"
description-short = "Example desktop application"
description-long = "Example desktop application with a small settings window"
homepage = "https://example.com/myapp"
license-name = "MIT"
publisher = "Example Dev <dev@example.com>"

[linux]
identifier = "com.example.myapp"

[linux.desktop]
Categories = ["Utility"]
```

This supplies the metadata needed by `deb`, `pkg` and `rpm`. `Cargo.toml` still needs a convertible
package name, and `pkg` also needs a convertible version. `appimage` also needs at least one icon and
a non-empty `Icon=` value in the final desktop entry.