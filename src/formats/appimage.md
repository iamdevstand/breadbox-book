# appimage

`appimage` builds an AppImage with a pinned `linuxdeploy` release. It is available only on Linux and
requires at least one icon.

## Host tools

| Tool | Install hint |
| --- | --- |
| `wget` | Install `wget`. |
| `sha256sum` | Install `coreutils`. |

Common install commands:

| Distro | Command |
| --- | --- |
| Debian/Ubuntu | `sudo apt install wget coreutils` |
| Fedora/RHEL | `sudo dnf install wget coreutils` |
| Arch | `sudo pacman -S wget coreutils` |

Check with:

```text
breadbox doctor --format appimage
```

Breadbox downloads `linuxdeploy` release `1-alpha-20251107-1`, verifies its SHA-256 checksum, marks
it executable and runs it from the temporary build directory.

## `Cargo.toml` requirements

- One buildable binary or `package.default-run` in your `Cargo.toml`.

## Config

`appimage` requires the root keys `identifier`, `description-long` and `categories`, plus at least
one valid `[linux.icons]` entry. `[formats.appimage]` accepts no keys.

```toml
identifier = "com.example.myapp"
description-long = "Example desktop application"
categories = "Utility"

[linux.icons]
scalable = "icons/myapp.svg"
64x64 = "icons/myapp-64.png"

[formats.appimage]
```

If `scalable` exists, Breadbox uses it. Otherwise it selects the largest icon by `width * height`.
The final desktop file must have a non-empty `Icon=` value. Set `Icon=` in `[linux.desktop]` or in
your custom desktop template. See [Linux desktop and icons](../configuration/linux.md).

Breadbox places install files and the configured license component in the AppDir. See
[Install files](../configuration/install.md) and [Components](../configuration/components.md).

## Package layout and output

Breadbox creates `<temp>/<package-name>.AppDir`, places the binary at `usr/bin/<binary-name>`,
writes the desktop file and icons, then copies `<identifier>.desktop` and the selected icon to the
AppDir root. It runs `linuxdeploy` with `APPIMAGE_EXTRACT_AND_RUN=1`, `LDAI_OUTPUT` and
`LINUXDEPLOY_OUTPUT_VERSION` set.

The artifact is named:

```text
<package-name>_<version>_<appimage-arch>.AppImage
```

Breadbox copies the finished package to `--out-dir`, which defaults to `<project-root>/dist`.

Architecture mapping:

| Breadbox arch | AppImage arch |
| --- | --- |
| `x86` | `i386` |
| `x86_64` | `x86_64` |
| `arm` | `armhf` |
| `aarch64` | `aarch64` |
