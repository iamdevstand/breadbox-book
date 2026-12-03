# Browser registration component

`[components.browser-registration]` registers the app as an HTTP/HTTPS handler in the generated
desktop entry.

| Property | Value |
| --- | --- |
| Supported formats | Linux package formats: `deb`, `pkg`, `rpm`, `appimage` |

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `enabled` | bool | `false` | Registers the app as an HTTP/HTTPS handler in the desktop entry. |

```toml
[components.browser-registration]
enabled = true
```

When enabled, Breadbox adds these desktop values:

| Entry | Value |
| --- | --- |
| `Exec` | `<binary-name> %u` |
| `MimeType` | `["x-scheme-handler/http", "x-scheme-handler/https"]` |

Component entries are applied first. A string under `[linux.desktop]` replaces a component value.
An array appends to it and removes duplicates. Keep `%u` when you replace `Exec`. Include the
HTTP/HTTPS scheme handlers yourself when you replace `MimeType` with a string. See
[Linux settings](../linux.md).
