# Add to PATH component

`[components.add-to-path]` adds the app `bin` directory to `PATH` on Windows.

| Property | Value |
| --- | --- |
| Supported formats | Windows formats |

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `mode` | string | `default-off` | `off`, `default-off`, `default-on`, or `forced`. |

```toml
[components.add-to-path]
mode = "default-on"
```

## Modes

| Mode | Behavior |
| --- | --- |
| `off` | Disabled. |
| `default-off` | Adds a selectable installer feature (off by default) that appends `{app}\bin` to `PATH`. |
| `default-on` | Same as `default-off`, but the feature starts selected. |
| `forced` | Always appends `{app}\bin` to `PATH` (no feature). |

When a feature is used, its id is `add_to_path` and its title is `Add to PATH`.
