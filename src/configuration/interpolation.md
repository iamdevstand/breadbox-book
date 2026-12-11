# Interpolation

String values in `breadbox.toml` can contain `${namespace:key}` tokens. Arrays and tables are
searched too. Tokens are expanded before Breadbox applies the config, so you can avoid repeating
values from Cargo or from the config itself.

| Namespace | Source |
| --- | --- |
| `config` | A dotted path into the original config. |
| `manifest` | Fields from your `Cargo.toml` and selected binary. |
| `build` | Resolved project and build paths. |
| `var` | A value from the root `[variables]` table. |

## Whole values and embedded tokens

When a token is the entire string, Breadbox inserts the resolved value. Scalars become strings. Lists
and tables stay lists and tables, so they can fill a config key that expects one.

```toml
[formats.deb]
extra-depends = ["ca-certificates"]

[formats.rpm]
extra-requires = "${config:formats.deb.extra-depends}"
```

When a token is part of a larger string, the result must be text.

```toml
description-long = "${manifest:description} for ${manifest:package-name}"
```

List fields from `${manifest:...}` are joined with `", "` when embedded in a larger string. Use
`|str` to join a list explicitly or to insert a list into a string field.

```toml
description-long = "${manifest:authors|str}"
```

Without `|str`, an exact `${manifest:authors}` token inserts a list. That fails if the field expects
a single string.

## Conversions

Add a conversion after the key to change the inserted type.

| Conversion | Behavior |
| --- | --- |
| `\|str` | Convert a scalar to text. Join a list with `", "`. Tables are an error. |
| `\|int` | Parse an integer from text or keep a TOML integer. Other values are errors. |
| `\|float` | Parse a float from text, or accept a TOML integer or float. |
| `\|bool` | Accept a TOML boolean or the text `true` or `false`, ignoring case. |

```toml
description-long = "${manifest:authors|str}"
```

## `[variables]` and `${var:...}`

Define reusable values in a root `[variables]` table and reference them with `${var:key}`. The table
must be a table. Values can be any TOML value, including scalars, arrays and tables.

```toml
publisher = "Built by ${var:company}"
description-short = "${var:tagline}"

[variables]
company = "Devstand"
app = "${manifest:package-name}"
tagline = "${var:app} link manager"
```

Variables are expanded only when referenced. They can reference other variables and any other
interpolation namespace. Cycles are an error.

The `variables` table is removed before Breadbox parses the config, so it is not a config key. Use
`${var:...}` instead of `${config:variables...}`.

## Escaping

Use `$${...}` to write a literal `${...}`. Each pair of dollars before a token adds one literal
dollar. An even number of dollars leaves the token literal. An odd number expands it.

```text
$${manifest:version}   -> ${manifest:version}
$$${manifest:version}  -> $ followed by the version
```

Keep a token literal in a config value:

```toml
description-long = "Template: $${manifest:version}"
```

## `${config:...}`

Use a dotted path into the original config. Referenced values can be scalars, lists or tables. Each
referenced value is expanded before it is inserted, so it can contain other tokens. A cycle between
config keys is an error.

Reuse a scalar value:

```toml
app-name = "My App"
description-long = "${config:app-name} for Linux"
```

Copy a list into another list field:

```toml
[formats.deb]
extra-depends = ["ca-certificates"]

[formats.rpm]
extra-requires = "${config:formats.deb.extra-depends}"
```

## `${manifest:...}`

| Field | Description |
| --- | --- |
| `package-name` | Package name. |
| `version` | Package version. |
| `description` | Package description. Error if unset. |
| `homepage` | Package homepage. Error if unset. |
| `repository` | Repository URL. Error if unset. |
| `documentation` | Documentation URL. Error if unset. |
| `license` | SPDX license. Error if unset. |
| `authors` | All authors as a list. |
| `binary-name` | Selected binary target name. |
| `binary-source` | Selected binary source path. |
| `binary-required-features` | Binary `required-features` as a list. |
| `default-run` | `package.default-run`. Error if unset. |
| `default-features` | Enabled default features as a list. |
| `workspace-root` | Cargo workspace root. |
| `target-directory` | Cargo target directory. |

List fields accept a `.N` suffix for one element, for example `${manifest:authors.0}`.

```toml
app-name = "${manifest:package-name} (${manifest:version})"
description-long = "${manifest:description}"

[linux]
identifier = "com.example.${manifest:package-name}"
```

Use one list element instead of the whole list:

```toml
description-long = "${manifest:description} by ${manifest:authors.0}"
```

Package metadata can also come from Cargo:

```toml
description-short = "${manifest:description}"
homepage = "${manifest:homepage}"
license-name = "${manifest:license}"
publisher = "${manifest:authors.0}"
```

## `${build:...}`

| Field | Description |
| --- | --- |
| `arch` | `x86`, `x86_64`, `arm` or `aarch64`. |
| `profile` | Cargo profile supplied to `build` or `info`. |
| `project-root` | Absolute project root. |
| `out-dir` | Resolved output directory. |
| `binary-path` | Resolved application binary path. |

Build app names or paths from resolved build values:

```toml
app-name = "${manifest:package-name} (${build:arch})"

[install.linux.files.icon]
source = "${build:project-root}/assets/${manifest:package-name}.svg"
destination = "/usr/share/icons/hicolor/scalable/apps/${manifest:package-name}.svg"
```
