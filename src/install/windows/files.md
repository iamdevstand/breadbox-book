# Windows files

Windows formats use `[install.windows.files.<id>]` to add extra files to the installer.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `source` | string | Required | File or directory to copy. Relative paths use the project root. |
| `destination` | string | Required | Relative path under the selected root. Cannot be absolute and cannot contain `.` or `..`. |
| `recursive` | bool | `false` | Copy a directory recursively. Directory sources are always recursive. |
| `force` | bool | `false` | Replace an already planned install entry when the format allows it. |
| `root` | string | `app` | Install root: `app`, `user-documents`, `user-profile`, `local-app-data`, `app-data`, `program-files`, `common-files`, or `program-data`. |
| `condition` | string | `any` | `any`, `user`, or `admin`. Used to scope files when `windows.install-scope = "choose"`. |
| `formats` | array of strings | All applicable | Restrict the file to the listed Windows formats. |
| `feature` | string | None | Attach the file to a [Windows feature](features.md). Must reference a defined feature. |

Collisions are checked per install root. Two entries of the same kind at the same destination
conflict unless you set `force = true`. A directory entry with `force = true` replaces entries below
it, but file/directory type conflicts and installing below an already declared file always fail.

`root = "app"` installs under the app install directory (`{app}` in Inno Setup, `APPLICATIONFOLDER`
in WiX). Non-`app` roots are useful for per-user/per-machine data (for example PowerShell modules).

`condition` rules:

- `root` values that are user-scoped (`user-documents`, `user-profile`, `local-app-data`, `app-data`) cannot use `admin`; machine-scoped roots (`program-files`, `common-files`, `program-data`) cannot use `user`.
- With `windows.install-scope = "user"` or `"machine"`, user-scoped roots cannot be used with `"machine"` and machine-scoped roots cannot be used with `"user"`. `condition` must match that scope (or be `any`).
- With `windows.install-scope = "choose"`, non-`app` roots require `condition = "user"` or `"admin"`; `root = "app"` with a non-`any` condition is allowed but emits a warning and only installs for that scope.

```toml
[install.windows.files.third-party-licenses]
source = "about.md"
destination = "LICENSES.md"
```
