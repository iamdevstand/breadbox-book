# Root keys

Most root keys in `breadbox.toml` are optional. A Linux package format requires `identifier`,
`description-long` and `categories`. In this book, a Linux package format means `deb`, `pkg`, `rpm`
or `appimage`.

| Key | Type | Default | Required | Description |
| --- | --- | --- | --- | --- |
| `breadbox-version` | string | None | No | CLI version recorded by `init`. |
| `app-name` | string | `manifest.package-name` | No | Application name in the desktop file, build summary and `info` output. Blank values count as unset. |
| `identifier` | string | None | Yes, for Linux package formats | One safe filename component used for desktop and icon names. |
| `description-long` | string | None | Yes, for Linux package formats | Long description used by deb and rpm. |
| `categories` | string | None | Yes, for Linux package formats | Default desktop `Categories=` value. |
| `components` | table | Empty | No | Optional components. See [Components](components.md). |
| `linux` | table | Empty | No | Icons and desktop entry. See [Linux desktop and icons](linux.md). |
| `install` | table | Empty | No | Extra files. See [Install files](install.md). |
| `formats` | table | Empty | No | Per-format options. See [Format sections](formats.md). |

## `breadbox-version`

`init` records the installed CLI version in every new config. Breadbox checks that value when it
loads a config. A config from an older breadbox prints a warning and keeps going. A config from a
newer breadbox stops with an error. A missing or blank value prints a warning that compatibility is
unverified. An invalid value stops with an error.

## `identifier`

Breadbox trims the identifier and rejects empty values, `.`, and `..`. It allows ASCII letters,
digits, `.`, `_`, and `-`. Breadbox uses the identifier as the `.desktop` filename and icon
basename:

```toml
identifier = "com.example.myapp"
```

An empty or blank value produces `missing required config field: identifier`. A value that is `.`,
`..` or uses another character produces `identifier must be a single safe filename component`.

The XDG desktop file ID comes from the installed filename, so this value becomes
`com.example.myapp.desktop`. If your framework lets you set an application ID or window class, use
the same value there. Set `StartupWMClass` in `[linux.desktop]` when the X11 window class differs.

## `description-long` and `categories`

Both values must contain something after trimming when you select a Linux package format.
Breadbox writes `description-long` into the deb control file and the rpm `%description` section. It
uses `categories` as the default `Categories=` entry in generated desktop files.

```toml
description-long = "Example desktop application for managing widgets"
categories = "Utility;Development;"
```

Missing values produce `missing required config field: description-long` or
`missing required config field: categories`.

## Minimal example

```toml
app-name = "Example App"
identifier = "com.example.myapp"
description-long = "Example desktop application"
categories = "Utility"
```

This is enough for `deb`, `pkg`, and `rpm`, as long as your `Cargo.toml` contains the fields those
formats need. `appimage` also needs at least one icon. The final desktop entry must have a non-empty
`Icon=` value.
