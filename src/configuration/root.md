# Root keys

Most root keys in `breadbox.toml` are optional. Required keys depend on the selected format:
Linux formats need `linux.identifier`, Windows formats need `windows.app-id`, and some formats need
packaging metadata at the root. See [Linux settings](linux.md),
[Windows settings](windows.md) and the [format matrix](../formats/index.md).

| Key | Type | Default | Required | Description |
| --- | --- | --- | --- | --- |
| `app-name` | string | Package name | No | Application name in the desktop file, summaries and `info` output. |
| `description-short` | string | None | Format-dependent | Short package summary. Single-line. |
| `description-long` | string | None | Format-dependent | Long package description. May contain several lines. |
| `homepage` | string | None | Format-dependent | Project URL used by package formats. Single-line. |
| `license-name` | string | None | Format-dependent | License name used by package formats. Single-line. |
| `publisher` | string | None | Format-dependent | Maintainer or packager. Single-line. |
| `components` | table | Empty | No | Optional components. See [Components](../components/index.md). |
| `linux` | table | Empty | For Linux formats | Identifier, epoch, icons, desktop entries and actions. See [Linux settings](linux.md). |
| `windows` | table | Empty | For Windows formats | App ID, icon, install scope and shortcuts. See [Windows settings](windows.md). |
| `install` | table | Empty | No | Extra files, Windows features, registry and environment entries. See [Install](../install/index.md). |
| `formats` | table | Empty | No | Allowed formats and per-format options. See [Format sections](formats.md). |
| `tests` | table | Off | No | Cargo test gate. See [Tests and clippy](#tests-and-clippy). |
| `clippy` | table | Off | No | Cargo clippy gate. See [Tests and clippy](#tests-and-clippy). |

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
- `homepage`, `license-name` and `publisher` are used by formats that need package metadata.

Each format requires a different subset. See the [format matrix](../formats/index.md) and format pages.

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

## Tests and clippy

By default, `build` does not run tests or clippy. Add `[tests]` and/or `[clippy]` and set `mode` to
run gates before the binary build:

```toml
[tests]
mode = "warn"

[clippy]
mode = "block"
```

| Mode | Behavior |
| --- | --- |
| `off` | Do not run the step. |
| `warn` | Run the step and continue after a failure. |
| `block` | Run the step and stop the build on failure. |

`[tests]` runs `cargo test`. `[clippy]` runs `cargo clippy --all-targets -- -D warnings`.

With no `[tests]`/`[clippy]` table or with an empty table, the mode is `off`. Set `mode = "warn"` or
`mode = "block"` to enable a gate. Use `breadbox build --tests <MODE>` / `--clippy <MODE>` to
override the config for one build.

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

This example covers common Linux package metadata. Format-specific requirements (for example icon or
version constraints) are documented in the [format matrix](../formats/index.md) and its per-format
pages.