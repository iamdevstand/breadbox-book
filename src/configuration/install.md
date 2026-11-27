# Install files

You can add extra files under `[install.linux.files.<id>]`, where `<id>` is any identifier you
choose. `[install.linux]` accepts only `files`. Other `[install.<target>]` tables are rejected.
When no selected format supports Linux install files, breadbox warns that `[install.linux]` is unused
and still validates its entries. It does not copy the files.

## Keys

| Key | Type | Default | Required | Description |
| --- | --- | --- | --- | --- |
| `source` | string | None | Yes | File or directory to copy. Relative paths resolve against the project root. |
| `destination` | string | None | Yes | Absolute virtual package path. Must not contain `..`. |
| `recursive` | bool | `false` | No | Copy a directory recursively. Directory sources are always recursive. |
| `base` | string | None | No | If set, must be `app`. |
| `role` | enum | `data` | No | `data`, `license`, `copyright`, `doc`, or `config`. |
| `mode` | string | None | No | Octal mode with an optional `0o` prefix. At most `0o7777`. Not allowed with `recursive`. |
| `formats` | array of strings | None | No | Restrict the file to the listed formats. |

`recursive = true` on a file source is an error. You cannot combine `mode` with `recursive`. Breadbox
sets file permissions on Unix only.

Destinations must be absolute. Breadbox removes the leading `/` when it places files in the
package root:

```text
destination = "/usr/share/myapp/data.txt"  ->  usr/share/myapp/data.txt
```

## Roles

| Role | Effect |
| --- | --- |
| `data` | Ordinary installed file. |
| `license` | `%license` in rpm. Ordinary file elsewhere. |
| `copyright` | `%license` in rpm. Ordinary file elsewhere. |
| `doc` | `%doc` in rpm. Ordinary file elsewhere. |
| `config` | `DEBIAN/conffiles` for deb, `%config(noreplace)` for rpm, `backup=()` for pkg. |

In rpm, data files installed below `/usr/share/licenses/` are also written as `%license`.

## `formats` filter

When you omit `formats`, breadbox includes the file in every format that supports
`[install.linux]`. When you set it, each name must be a format available in your breadbox build that
supports the target. An empty filter is an error. An empty entry inside the filter is also an error.
Names are case-sensitive, duplicates are collapsed, and breadbox skips the file if none of the listed
formats is selected for the build.

## Examples

```toml
[install.linux.files.manual]
source = "docs/manual.pdf"
destination = "/usr/share/doc/myapp/manual.pdf"
role = "doc"
mode = "0644"
formats = ["deb", "rpm"]

[install.linux.files.resources]
source = "assets/resources"
destination = "/usr/share/myapp/resources"
recursive = true
```

Breadbox joins relative `source` paths to the project root and uses absolute `source` paths as
written.
