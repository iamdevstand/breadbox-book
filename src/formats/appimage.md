# appimage

`appimage` builds a Linux AppImage. See [Format overview](index.md) for host/tools and architecture
mapping.

## Requirements

- One buildable binary, or `package.default-run` in `Cargo.toml`.
- `[linux] identifier` is set.
- At least one `[linux.icons]` entry is configured.
- The final desktop entry has a non-empty `Icon` value (with default desktop config, adding an icon
  is enough). If you set `Icon` yourself, it must match the selected preferred icon extension or
  omit the extension.

## Config

Add options under `[formats.appimage]`:

| Option | Default | Description |
| --- | --- | --- |
| `libraries` | `[]` | Extra shared libraries passed to `linuxdeploy --library`. Paths are resolved from the project root and must exist. |
| `exclude-libraries` | `[]` | Glob patterns passed to `linuxdeploy --exclude-library`. |

```toml
[formats.appimage]
libraries = ["lib/libcustom.so"]
exclude-libraries = ["libcuda.so*"]
```

## Behavior

- Breadbox uses `wget`/`sha256sum` to fetch and verify a pinned `linuxdeploy` helper. The helper is
  cached in the platform cache directory. The first build needs network access unless a verified
  helper is already cached.
- Install files and configured components (including license) are included in the AppImage. See
  [Linux files](../install/linux/files.md) and [Components](../components/index.md).
- License placement is defined by the [License component](../components/license.md).

## Output

```text
<package-name>_<version>_<appimage-arch>.AppImage
```
