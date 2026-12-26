# Windows registry

Windows formats can declare registry entries under `[install.windows.registry.<id>]`.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `root` | string | `hka` | Registry root (`hkcr`, `hkcu`, `hklm`, `hka`, `hku`, `hkcc` and 32/64 variants). |
| `subkey` | string | Required | Registry subkey path. |
| `name` | string | Default value | Value name. Omit for the key default value. |
| `value` | string or table | Required | Literal value text, or an installed-path object. |
| `kind` | string | `string` | `string`, `expand-string`, `dword`, `qword`, `binary`, or `none`. |
| `flags` | array of strings | `[]` | Registry flags (see below). |
| `feature` | string | None | Attach the entry to a [Windows feature](features.md). Must reference a defined feature. |

`hka` is a scope-dependent alias (`HKLM` for per-machine installs, `HKCU` for per-user installs). It
is valid for registry values written by an installer. `hkcc` (`HKEY_CURRENT_CONFIG`) is also
supported where the format allows it, but it cannot be used for runtime-dependency registry probes.

Supported flags: `create-value-if-doesnt-exist`, `delete-key`, `delete-value`, `no-error`,
`preserve-string-type`, `unins-delete-key`, `unins-delete-key-if-empty`, `unins-delete-value`.
Compact Inno-style aliases (such as `uninsdeletevalue`) are also accepted. Format support can differ
(for example WiX supports only the delete/unins-delete subset); see the format page.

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
