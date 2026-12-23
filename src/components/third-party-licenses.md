# Third-party licenses component

`[components.third-party-licenses]` generates a third-party license file with `cargo-about` during
build and installs it into supported packages.

| Property | Value |
| --- | --- |
| Supported formats | Linux formats and Windows formats |

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `template` | string | `about.hbs` | Handlebars template passed to `cargo about generate`. |
| `config` | string | `about.toml` | `cargo-about` config file. |
| `output-name` | string | `LICENSES.md` | Generated file name. |

```toml
[components.third-party-licenses]
template = "about.hbs"
config = "about.toml"
output-name = "THIRD_PARTY_LICENSES.md"
```

The component is enabled when `[components.third-party-licenses]` is present. Relative paths use the
project root. `template` and `config` must exist.

## Build requirements

- `cargo-about` must be available.
- `rustc` must be available (used to detect the host target for `cargo about`).

## Install locations

| Format | Destination |
| --- | --- |
| `deb` | `usr/share/doc/<deb-package-name>/<output-name>` (doc) |
| `pkg` | `usr/share/licenses/<pkg-package-name>/<output-name>` (license) |
| `rpm` | `usr/share/licenses/<rpm-package-name>/<output-name>` (license) |
| `appimage` | `<output-name>` at the AppDir root |
| `inno` / `wix` | `<output-name>` in the app install directory |
