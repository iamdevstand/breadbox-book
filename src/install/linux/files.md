# Linux files

Linux formats use `[install.linux.files.<id>]` to add extra files to the package.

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

## Roles

`role` applies to Linux install files (`[install.linux.files.<id>]`). Windows install files do not
use roles. `raw` does not include install files.

| Role | Meaning |
| --- | --- |
| `data` | Ordinary installed file. |
| `license` | License file. |
| `copyright` | Copyright file. |
| `doc` | Documentation file. |
| `config` | Configuration file that should be treated as user-editable config by the package manager. |

### Handling by format

| Format | `data` | `license` / `copyright` | `doc` | `config` |
| --- | --- | --- | --- | --- |
| `deb` | Normal file | Normal file | Normal file | Listed in `DEBIAN/conffiles` |
| `pkg` | Normal file | Normal file | Normal file | Added to PKGBUILD `backup=()` |
| `rpm` | Normal file | Marked as `%license` | Marked as `%doc` | Marked as `%config(noreplace)` |
| `appimage` | Normal file | Normal file | Normal file | Normal file |

RPM also marks `data` files installed below `/usr/share/licenses/` as `%license`.

## Modes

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

When you omit `formats`, Breadbox includes the file in every selected format that supports Linux
install files. When you set it, only the listed formats receive the file.

### Extra desktop files

Breadbox generates one main desktop entry at
`/usr/share/applications/<linux.identifier>.desktop` for Linux formats. Use install files to
add other `.desktop` files:

```toml
[install.linux.files.settings_desktop]
source = "assets/myapp-settings.desktop"
destination = "/usr/share/applications/myapp-settings.desktop"
force = true
```

Install files are staged after the generated entry, so an install file with the same destination
can replace it when you set `force = true`. Breadbox does not validate desktop files supplied this
way. For AppImage builds, Breadbox passes that path to `linuxdeploy`. If you replace the generated
entry, keep its `Icon` value aligned with `[linux.desktop]`.
