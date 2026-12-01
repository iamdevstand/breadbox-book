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
| `--force-config` | Replace an existing config with a new versioned config. |
| `--update-version` | Update only `breadbox-version` in an existing config. |

Without `--force-config`, an existing file is left alone and reported as skipped.
`--update-version` requires an existing config and cannot be combined with `--force-config`. It
refreshes the first `breadbox-version` line, or adds one at the top when missing, and leaves other
settings unchanged. Add the settings your formats need before building. See
[Root keys](../configuration/root.md) and the [worked example](../worked-example.md).
