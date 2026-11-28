# appimage

`appimage` builds an AppImage for Linux. It requires at least one icon and uses `wget` and
`sha256sum` to fetch a pinned `linuxdeploy` helper. Breadbox verifies the helper's SHA-256 digest and
caches it in the platform cache directory. The first build needs network access unless the helper is
cached. See the [format overview](index.md) for tools and architecture names.

## `Cargo.toml` requirements

- One buildable binary or `package.default-run` in your `Cargo.toml`.

## Config

Set the shared Linux fields and at least one icon. `[formats.appimage]` has no options.

```toml
[linux]
identifier = "com.example.myapp"
description-long = "Example desktop application"
categories = "Utility"

[linux.icons]
scalable = "icons/myapp.svg"
64x64 = "icons/myapp-64.png"
```

The final desktop entry must have a non-empty `Icon` value. With the default desktop file, adding an
icon is enough. If you set `Icon` yourself, put it under `[linux.desktop]`. See
[Linux settings](../configuration/linux.md).

Install files and the configured license are included in the AppImage. See
[Install files](../configuration/install.md) and [Components](../configuration/components.md).

## Output

```text
<package-name>_<version>_<appimage-arch>.AppImage
```
