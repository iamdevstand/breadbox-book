# Windows features

Define selectable installer features under `[install.windows.features.<id>]`.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `title` | string | Required | Feature title shown by the installer. Single-line. |
| `description` | string | None | Optional feature description. Single-line. |
| `default` | bool | `false` | Whether the feature starts selected. |

```toml
[install.windows.features.docs]
title = "Documentation"
description = "Offline documentation"
default = true

[install.windows.files.manual]
source = "docs/manual.pdf"
destination = "docs/manual.pdf"
feature = "docs"
```

Feature IDs must start with an ASCII letter or `_` and contain only ASCII letters, digits or `_`.
Matching is case-insensitive. Reserved IDs `not`, `and` and `or` are rejected. [Files](files.md),
[registry entries](registry.md) and [environment entries](environment.md) without `feature` are
always installed.
