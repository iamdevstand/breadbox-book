# Browser registration component

`[components.browser-registration]` registers the app as an HTTP/HTTPS handler in the generated
desktop entry.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `enabled` | bool | `false` | Registers the app as an HTTP/HTTPS handler in the desktop entry. |

```toml
[components.browser-registration]
enabled = true
```

When enabled, breadbox adds these entries to the generated desktop file:

```text
Exec=<binary-name> %u
MimeType=x-scheme-handler/http;x-scheme-handler/https;
```

Component entries are applied first. Valid `[linux.desktop]` keys can override component entries.
See [Linux desktop and icons](../linux.md).
