# breadbox info

```text
breadbox info [OPTIONS]
```

Prints the resolved project metadata and paths. It does not build anything.

```text
breadbox info
breadbox info --profile dev
breadbox info --out-dir /tmp/my-app-dist
```

This command accepts [Project options](project-options.md), plus:

| Option | Default | Description |
| --- | --- | --- |
| `--profile <NAME>` | `release` | Cargo profile used for the binary path and `${build:profile}` interpolation. |
| `--out-dir <PATH>` | `<project-root>/dist` | Output directory shown in `Build` and used by `${build:out-dir}` interpolation. |

Both options feed `${build:...}` interpolation, so they can also change other config-derived fields.
`--out-dir` does not write anything.

## Output

The output starts with the header `breadbox project info` and is grouped into sections. Fields with
no value. Empty lists print `<none>`. `package` is omitted entirely when it matches `name`.

| Section | Fields |
| --- | --- |
| `App` | `name`, optional `package`, `version` |
| `Binary` | `binary`, `source`, `default run`, `default features`, `required features` |
| `Host` | `formats` |
| `Build` | `profile`, `tests`, `clippy`, `output dir`, `binary path` |
| `Paths` | `project root`, `manifest`, `config` |

## Fields

| Field | Section | Meaning |
| --- | --- | --- |
| `name` | `App` | `app-name` from config or the package name. |
| `package` | `App` | Package name from your `Cargo.toml`. Shown only when it differs from `name`. |
| `version` | `App` | Package version. |
| `binary` | `Binary` | Selected binary target name. |
| `source` | `Binary` | Path to the binary's source file. |
| `default run` | `Binary` | `package.default-run` or `<none>`. |
| `default features` | `Binary` | Enabled default features or `<none>`. |
| `required features` | `Binary` | Binary `required-features` or `<none>`. |
| `formats` | `Host` | Host-supported formats, sorted and printed as a comma-separated list. |
| `profile` | `Build` | Cargo profile selected with `--profile`. |
| `tests` | `Build` | Configured test mode. |
| `clippy` | `Build` | Configured clippy mode. |
| `output dir` | `Build` | Resolved output directory. |
| `binary path` | `Build` | Resolved binary path for the selected profile. |
| `project root` | `Paths` | Absolute project root. |
| `manifest` | `Paths` | Absolute path to your `Cargo.toml`. |
| `config` | `Paths` | Absolute config path or `<none>`. |

## Binary selection

Breadbox reads your `Cargo.toml` and picks a buildable binary. Candidate binaries are `bin` targets
whose `required-features` are covered by the enabled default features.

- One candidate is selected automatically.
- If there are no candidates, breadbox reports `no buildable binary target found in Cargo.toml`.
- Several candidates require `package.default-run` in your `Cargo.toml`.
- A `package.default-run` value that does not name a buildable binary is an error.
