# Windows settings

The `[windows]` table configures Windows package formats.

| Key | Type | Default | Required | Description |
| --- | --- | --- | --- | --- |
| `app-id` | string | None | For Windows package formats | Application GUID in `8-4-4-4-12` form. |
| `icon` | string | None | No | Path to a `.ico` file used by the installer. |

```toml
[windows]
app-id = "1f6d5a18-040d-4f35-a8c1-5aca9cb928ea"
icon = "assets/app-icon.ico"
```

`app-id` must be a GUID with 8, 4, 4, 4 and 12 hexadecimal digits separated by hyphens. Breadbox
requires it when you select a Windows package format.

When set, `icon` must point to an existing `.ico` file. Relative paths use the project root.
Absolute paths are used as written.