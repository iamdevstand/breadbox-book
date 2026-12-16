# appimage

`appimage` builds an AppImage for Linux. It requires at least one icon and uses `wget` and
`sha256sum` to fetch and verify a pinned `linuxdeploy` helper. Breadbox caches the helper in the
platform cache directory. The first build needs network access unless a verified helper is already
cached. See the [format overview](index.md) for tools and architecture names.

## Project requirements

- One buildable binary or `package.default-run` in your `Cargo.toml`.

## Config

Set `[linux] identifier` and at least one icon. No additional root metadata is required.

| Option | Default | Description |
| --- | --- | --- |
| `libraries` | `[]` | Extra shared libraries passed to `linuxdeploy --library`. Paths are resolved from the project root and must exist. |
| `exclude-libraries` | `[]` | Glob patterns passed to `linuxdeploy --exclude-library`. |

```toml
[formats.appimage]
libraries = ["lib/libcustom.so"]
exclude-libraries = ["libcuda.so*"]
```

The final desktop entry must have a non-empty `Icon` value. With the default desktop file, adding an
icon is enough. If you set `Icon` yourself, put it under `[linux.desktop]`. The `Icon` value must
match the selected preferred icon extension or omit the extension. See
[Linux settings](../configuration/linux.md).

Install files and the configured license are included in the AppImage. See
[Install files](../configuration/install.md) and [Components](../configuration/components.md).

## Output

```text
<package-name>_<version>_<appimage-arch>.AppImage
```
