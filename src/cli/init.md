# breadbox init

```text
breadbox init [OPTIONS]
```

Creates `breadbox.toml` in the project root when none exists. The new file records the installed CLI
version:

```toml
breadbox-version = "0.0.1-alpha.1"
```

| Option | Description |
| --- | --- |
| `--force-config` | Replace an existing config file. |

Without `--force-config`, an existing file is left alone and reported as skipped. Add the settings
your formats need before building. See [Root keys](../configuration/root.md) and the
[worked example](../worked-example.md).
