# Browser registration component

`[components.browser-registration]` registers the app as an HTTP/HTTPS handler.

| Property | Value |
| --- | --- |
| Supported formats | Linux package formats and Windows package formats (`inno`) |

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `enabled` | bool | `false` | Registers the app as an HTTP/HTTPS handler. |

```toml
[components.browser-registration]
enabled = true
```

## Linux desktop entry

When enabled for Linux package formats, Breadbox adds these desktop values:

| Entry | Value |
| --- | --- |
| `Exec` | `<binary-name> %u` |
| `MimeType` | `["x-scheme-handler/http", "x-scheme-handler/https"]` |

Component entries are applied first. A string under `[linux.desktop]` replaces a component value.
An array appends to it and removes duplicates. Keep `%u` when you replace `Exec`. Include the
HTTP/HTTPS scheme handlers yourself when you replace `MimeType` with a string. See
[Linux settings](../linux.md).

## Windows registry

When enabled for Windows package formats, Breadbox writes the registry entries needed for a browser
candidate (`StartMenuInternet` capabilities, `http`/`https` URL associations, `.htm`/`.html` file
associations and the ProgID command/icon entries).

The command uses the installed Windows executable and passes `"%1"`.