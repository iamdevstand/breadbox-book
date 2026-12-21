# Install files

Add extra files under `[install.<target>.files.<id>]`, where `<target>` is an install target such as
`linux` or `windows` and `<id>` is any identifier you choose.

## Linux install files

Linux package formats use `[install.linux.files.<id>]`.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `source` | string | Required | File or directory to copy. Relative paths use the project root. |
| `destination` | string | Required | Absolute virtual package path. Cannot contain `..`. |
| `recursive` | bool | `false` | Copy a directory recursively. Directory sources are always recursive. |
| `force` | bool | `false` | Replace an already staged file. File and directory type conflicts still fail. |
| `role` | enum | `data` | `data`, `license`, `copyright`, `doc` or `config`. |
| `mode` | string | None | Octal mode with an optional `0o` prefix, up to `0o7777`. Exact for a single file; for a recursive install, execute bits follow the source unless `mode` sets them. |
| `formats` | array of strings | All applicable | Restrict the file to the listed formats. |

Breadbox stages generated files before install files. If an install file targets a path that is
already staged, the build fails unless you set `force = true`. `force` replaces staged files, but it
does not replace a directory with a file or a file with a directory.

Recursive install directory sources must not contain symbolic links. Breadbox rejects the build with
a clear error instead of copying or following them. A symlink used as the top-level `source` path is
resolved to its target.

Breadbox removes the leading `/` from `destination` when it places the file in the package:

```text
destination = "/usr/share/myapp/data.txt"  ->  usr/share/myapp/data.txt
```

### Roles

| Role | Effect |
| --- | --- |
| `data` | Ordinary installed file. |
| `license` | `%license` in rpm. Ordinary file elsewhere. |
| `copyright` | `%license` in rpm. Ordinary file elsewhere. |
| `doc` | `%doc` in rpm. Ordinary file elsewhere. |
| `config` | `DEBIAN/conffiles` for deb, `%config(noreplace)` for rpm, `backup=()` for pkg. |

In rpm, data files installed below `/usr/share/licenses/` are also written as `%license`.

### Modes

Breadbox normalizes staged permissions so packages do not inherit arbitrary source modes, such as
`0777` from a Windows or WSL source tree. Without an override:

| Content | Mode |
| --- | --- |
| Installed binary | `0755` |
| Generated desktop file | `0644` |
| Icons | `0644` |
| License files | `0644` |
| Other install files | `0755` if the source has an execute bit, otherwise `0644` |
| Directories | `0755` |

The install-file default follows Debian's `dh_fixperms`: any execute bit means the file is
executable, so it becomes `0755`. Otherwise it becomes `0644`. These defaults also drop group and
other write bits.

Set `mode` to override the file mode. For a single file, `mode` is exact. For a recursive install,
`mode` sets the permission bits for every copied file, while execute bits follow the source unless
`mode` includes execute bits:

| Source file | `mode` | Installed mode |
| --- | --- | --- |
| non-executable | None | `0644` |
| executable | None | `0755` |
| non-executable | `0640` | `0640` |
| executable | `0640` | `0750` |
| any | `0755` | `0755` |

With `0640` above, execute bits are added wherever the base mode grants read access. Include
execute bits in `mode` to force them on every file in the tree.

```toml
[install.linux.files.resources]
source = "assets/resources"
destination = "/usr/share/myapp/resources"
mode = "0640"
```

Directories are always `0755`, so packaged trees stay traversable. To remove execute bits from a
specific file, install it as a separate non-recursive entry with an exact `mode`.

Precedence: an explicit `mode` overrides the built-in default. The binary, desktop file, icons and
component licenses use the defaults above and cannot be overridden through install files.

Modes above `0o777` are accepted but trigger a warning, because setuid, setgid and sticky bits
rarely belong in packaged files. Breadbox honors them, but distribution tooling may strip them.

### Examples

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

When you omit `formats`, Breadbox includes the file in every selected format that supports Linux
install files. When you set it, only the listed formats receive the file.

### Extra desktop files

Breadbox generates one main desktop entry at
`/usr/share/applications/<linux.identifier>.desktop` for Linux package formats. Use install files to
add other `.desktop` files:

```toml
[install.linux.files.settings_desktop]
source = "assets/myapp-settings.desktop"
destination = "/usr/share/applications/myapp-settings.desktop"
force = true
```

Install files are staged after the generated entry, so an install file with the same destination
can replace it when you set `force = true`. Breadbox does not validate desktop files supplied this
way. For AppImage builds,
Breadbox passes that path to `linuxdeploy`. If you replace the generated entry, keep its `Icon` value
aligned with `[linux.desktop]`.

## Windows install files

Windows package formats use `[install.windows.files.<id>]`.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `source` | string | Required | File or directory to copy. Relative paths use the project root. |
| `destination` | string | Required | Relative path under the app install directory (`{app}` in Inno Setup, `APPLICATIONFOLDER` in WiX). Cannot be absolute and cannot contain `.` or `..`. |
| `recursive` | bool | `false` | Copy a directory recursively. Directory sources are always recursive. |
| `force` | bool | `false` | Replace an already planned install entry when the format allows it. |
| `formats` | array of strings | All applicable | Restrict the file to the listed Windows formats. |
| `feature` | string | None | Attach the file to a Windows installer feature. Must reference a defined feature. |

```toml
[install.windows.files.third-party-licenses]
source = "about.md"
destination = "LICENSES.md"
```

### Windows features

Define selectable installer features under `[install.windows.features.<id>]`.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `title` | string | Required | Feature title shown by the installer. Single-line. |
| `description` | string | None | Optional feature description. Single-line. |
| `default` | bool | `false` | Whether the feature starts selected. |

```toml
[install.windows.features.docs]
title = "Documentation"
description = "Offline documentation"
default = true

[install.windows.files.manual]
source = "docs/manual.pdf"
destination = "docs/manual.pdf"
feature = "docs"
```

Feature IDs must start with an ASCII letter or `_` and contain only ASCII letters, digits or `_`.
Matching is case-insensitive. Reserved IDs `not`, `and` and `or` are rejected. Files and registry
entries without `feature` are always installed.

## Windows registry entries

Windows package formats can also declare registry entries under `[install.windows.registry.<id>]`.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `root` | string | `hka` | Registry root (`hkcr`, `hkcu`, `hklm`, `hka`, 32/64 variants, etc.). |
| `subkey` | string | Required | Registry subkey path. |
| `name` | string | Default value | Value name. Omit for the key default value. |
| `value` | string or table | Required | Literal value text, or an installed-path object. |
| `kind` | string | `string` | `string`, `expand-string`, `dword`, `qword`, `binary`, or `none`. |
| `flags` | array of strings | `[]` | Registry flags. Names currently follow Inno Setup flag names (for example `uninsdeletevalue`). |
| `feature` | string | None | Attach the entry to a Windows installer feature. Must reference a defined feature. |

Use an installed-path object when the value points to an installed file:

```toml
[install.windows.registry.app-path]
root = "hka"
subkey = 'Software\Example\MyApp'
name = "InstallPath"
kind = "string"
value = { base = "app", path = 'bin\myapp.exe' }

[install.windows.registry.command]
root = "hkcr"
subkey = 'Software\Classes\MyApp\shell\open\command'
kind = "string"
value = { base = "app", path = 'bin\myapp.exe', args = '"%1"' }
```

`base` is `app`, `user-app-data` or `common-app-data`. `path` is relative and cannot contain `.`
or `..`. Installed-path values are only valid for `string` and `expand-string` kinds.