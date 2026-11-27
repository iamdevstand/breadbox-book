# Configuration reference

Breadbox configuration is optional. If `<project-root>/breadbox.toml` does not exist and you do not
pass `--config`, breadbox uses defaults. `init` creates a config file that pins
`breadbox-version` to the installed CLI.

The file is TOML. Most keys are lowercase words joined with hyphens. Breadbox rejects unknown keys
in tables with fixed keys. It also rejects unknown keys in format sections for formats you select.
`[linux.desktop]` accepts your own entry keys. `[linux.icons]` uses size keys that you choose. You
choose which supported format sections to add. Breadbox expands recognized `${...}` tokens in string
values as it reads the file.

Which keys you need depends on the formats you select. A `raw`-only build needs very little config.
`deb`, `pkg`, and `rpm` need more config and several fields in your `Cargo.toml`. `appimage` needs
icons and a non-empty `Icon=` value in the final desktop entry.

## Path rules

Breadbox uses absolute paths as written. It joins relative paths to the absolute project root, even
when the config file is elsewhere. This applies to icon files, the desktop template, license files,
and install sources.

Install destinations are absolute virtual paths inside the package. Breadbox removes the leading
`/` when it puts files in the package.

## Chapters

- [Root keys](root.md): top-level fields and format-dependent requirements.
- [Components](components.md): license files and browser registration.
- [Linux desktop and icons](linux.md): icons and `.desktop` generation.
- [Install files](install.md): extra files placed in packages.
- [Format sections](formats.md): `[formats.<name>]` options.
- [Interpolation](interpolation.md): `${config:}`, `${manifest:}`, and `${build:}` tokens.
