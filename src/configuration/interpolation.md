# Interpolation

Breadbox reads the config file chosen for the build, then expands `${namespace:key}` tokens in string
values before it applies the config. Strings inside arrays and tables are expanded too. Other scalar
types are left alone. Interpolation cannot add or change TOML keys.

The recognized namespaces are `config`, `manifest`, and `build`. Breadbox copies tokens from other
namespaces as written. A recognized token that never closes is an error.

## `${config:...}`

A dotted path into the original, pre-expansion config. Breadbox recursively expands referenced
strings. It converts integers, floats, booleans, and datetimes to strings. Arrays and tables are
errors. Breadbox detects and reports cycles.

```toml
categories = "Utility"
description-long = "${config:categories} application"
```

## `${manifest:...}`

Fields from your package in Cargo.

| Field | Description |
| --- | --- |
| `package-name` | Package name. |
| `version` | Package version. |
| `description` | Package description. Error if unset. |
| `repository` | Repository URL. Error if unset. |
| `license` | SPDX license. Error if unset. |
| `authors` | All authors, joined with `", "`. |
| `binary-name` | Selected binary target name. |
| `binary-source` | Selected binary source path. |
| `binary-required-features` | Binary `required-features`, joined with `", "`. |
| `default-run` | `package.default-run`. Error if unset. |
| `default-features` | Enabled default features, joined with `", "`. |
| `workspace-root` | Cargo workspace root. |
| `target-directory` | Cargo target directory. |

List fields accept a `.N` suffix for a single element, for example `${manifest:authors.0}`.
Indexing a scalar, or requesting a missing optional field or index, is an error.

```toml
app-name = "${manifest:package-name} (${manifest:version})"
identifier = "com.example.${manifest:package-name}"
description-long = "${manifest:description}"
```

## `${build:...}`

| Field | Description |
| --- | --- |
| `arch` | `x86`, `x86_64`, `arm`, or `aarch64`. |
| `profile` | Cargo profile supplied to `build` or `info`. |
| `project-root` | Absolute project root. |
| `out-dir` | Resolved output directory. |
| `binary-path` | Resolved application binary path. |

Breadbox turns paths into text. Invalid UTF-8 bytes become replacement characters.

```toml
[install.linux.files.icon]
source = "${build:project-root}/assets/${manifest:package-name}.svg"
destination = "/usr/share/icons/hicolor/scalable/apps/${manifest:package-name}.svg"
```
