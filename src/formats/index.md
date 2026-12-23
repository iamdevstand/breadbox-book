# Format guides

This page is the canonical format matrix. Per-format pages document only format-specific
requirements, options and behavior.

## Supported formats

| Format | Host | Host tools | Install target | Config section |
| --- | --- | --- | --- | --- |
| [`raw`](raw.md) | Any | `cargo` | None | `[formats.raw]` (no options) |
| [`deb`](deb.md) | Linux | `dpkg-shlibdeps` (default), `dpkg-deb` | `linux` | `[formats.deb]` |
| [`pkg`](pkg.md) | Linux | `makepkg`, `fakeroot`, optional `namcap` | `linux` | `[formats.pkg]` |
| [`rpm`](rpm.md) | Linux | `rpmbuild` | `linux` | `[formats.rpm]` |
| [`appimage`](appimage.md) | Linux | `wget`, `sha256sum` | `linux` | `[formats.appimage]` |
| [`inno`](inno.md) | Windows | Inno Setup compiler (`ISCC`) | `windows` | `[formats.inno]` |
| [`wix`](wix.md) | Windows | WiX CLI and `WixToolset.UI.wixext` (`wix`) | `windows` | `[formats.wix]` |

Package names vary by distribution. Install the equivalent packages if a hint does not apply.

## Select formats

`--format` is required for `build` and `doctor`. It accepts comma-separated values, several values
after one flag or repeated flags.

```text
breadbox build --format raw
breadbox build -f deb,rpm
breadbox doctor -f appimage
```

Unknown formats and formats not supported on your host are errors. Breadbox lists the formats
supported on this host and may suggest a close match for a misspelled name.

Projects can restrict the selectable set with `formats.allowed`. See
[Format sections](../configuration/formats.md).

## Architecture mapping

| Breadbox | `raw` | `deb` | `pkg` | `rpm` | `appimage` | `inno` | `wix` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `x86` | `x86` | `i386` | `i686` | `i686` | `i386` | `x86` | `x86` |
| `x86_64` | `x86_64` | `amd64` | `x86_64` | `x86_64` | `x86_64` | `x64` | `x64` |
| `arm` | `arm` | `armhf` | `armv7h` | `armv7hl` | `armhf` | `arm32` | Unsupported |
| `aarch64` | `aarch64` | `arm64` | `aarch64` | `aarch64` | `aarch64` | `arm64` | `arm64` |

## Shared config

In this book, "Linux formats" means `deb`, `pkg`, `rpm` and `appimage`, and "Windows formats" means
`inno` and `wix`.

Linux formats share [Root keys](../configuration/root.md),
[Linux settings](../configuration/linux.md), [Install](../install/index.md) and
[Components](../components/index.md). Windows formats share
[Root keys](../configuration/root.md), [Windows settings](../configuration/windows.md),
[Install](../install/index.md) and [Components](../components/index.md).
Format pages cover only format-specific details.

## Output files

Artifact names are deterministic. A build silently replaces an existing file with the same name in
`--out-dir`. Move or rename earlier artifacts if you need to keep them.
