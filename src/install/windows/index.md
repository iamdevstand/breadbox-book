# Windows

Windows installer entries are configured under `[install.windows]`.

| Page | Config table | Purpose |
| --- | --- | --- |
| [Files](files.md) | `[install.windows.files.<id>]` | Extra files, install roots and scope conditions. |
| [Features](features.md) | `[install.windows.features.<id>]` | Selectable installer features. |
| [Registry](registry.md) | `[install.windows.registry.<id>]` | Registry values. |
| [Environment](environment.md) | `[install.windows.environment.<id>]` | Environment variables and `PATH` entries. |

Relative `source` paths use the project root. See [Path rules](../../configuration/index.md#path-rules).
