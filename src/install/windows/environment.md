# Windows environment

Windows formats can declare environment entries under `[install.windows.environment.<id>]`.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `name` | string | Required | Environment variable name. Must not contain `=`, control chars, or surrounding whitespace. |
| `value` | string | Required | Value to set. May use the `{app}` macro. |
| `feature` | string | None | Attach the entry to a [Windows feature](features.md). Must reference a defined feature. |
| `part` | string | `last` | `first` or `last`. Only valid for `PATH` entries. |

```toml
[install.windows.environment.path]
name = "PATH"
value = "{app}\\bin"
part = "last"
```

`value` may only use the `{app}` install macro. Entries named `PATH` append their value (`part =
"last"`, the default) or prepend it (`part = "first"`); other names set the variable. `part` is only
valid for `PATH`. Duplicate entries are removed when scope, feature, name, value and `part` all match;
a `PATH` value under a different feature or `part` can be emitted more than once.

Environment scope follows `[windows] install-scope`: `user` writes user environment, `machine` writes
system environment, and `choose` emits both user and machine entries with matching install conditions.
Entries with `feature` are only applied when that feature is selected.
