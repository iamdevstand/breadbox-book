# breadbox init

```text
breadbox init [OPTIONS]
```

Creates an empty `breadbox.toml` in the project root when none exists. Add the settings your formats
need before building. For `raw`, no settings are needed.

| Option | Description |
| --- | --- |
| `--force-config` | Replace an existing config with an empty config. |

Without `--force-config`, an existing file is left alone and reported as skipped. See
[Root keys](../configuration/root.md) and the [worked example](../worked-example.md).
