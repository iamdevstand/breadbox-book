# Root keys

Most root keys in `breadbox.toml` are optional. Linux package formats (`deb`, `pkg`, `rpm` and
`appimage`) need `identifier`, `description-long` and `categories` in the `[linux]` table. See
[Linux settings](linux.md).

| Key | Type | Default | Required | Description |
| --- | --- | --- | --- | --- |
| `app-name` | string | Package name | No | Application name in the desktop file, summaries and `info` output. |
| `components` | table | Empty | No | Optional components. See [Components](components.md). |
| `linux` | table | Empty | For Linux package formats | Shared fields, icons, desktop entries and actions. See [Linux settings](linux.md). |
| `install` | table | Empty | No | Extra files. See [Install files](install.md). |
| `formats` | table | Empty | No | Per-format options. See [Format sections](formats.md). |
| `tests` | table | Off | No | Cargo test gate. See [Tests](#tests). |

## `app-name`

`app-name` overrides the package name from `Cargo.toml` in user-facing output. A blank value counts as
unset.

## Linux fields

The shared Linux fields live in `[linux]`:

```toml
[linux]
identifier = "com.example.myapp"
description-long = "Example desktop application with a small settings window"
categories = "Utility;Development;"
```

- `identifier` becomes the `.desktop` filename and icon basename. Use one safe filename component:
  ASCII letters, digits, `.`, `_` or `-`, not `.` or `..`.
- `description-long` is used by `deb` and `rpm`.
- `categories` is the default `Categories=` value in generated desktop files.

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

[linux]
identifier = "com.example.myapp"
description-long = "Example desktop application"
categories = "Utility"
```

This is enough for `deb`, `pkg` and `rpm`, as long as your `Cargo.toml` contains the fields those
formats need. `appimage` also needs at least one icon and a non-empty `Icon=` value in the final
desktop entry.
