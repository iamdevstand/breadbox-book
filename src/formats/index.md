# Format guides

Breadbox supports `raw`, `deb`, `pkg`, `rpm`, `appimage`, `inno` and `wix`. `raw` works on any host.
`deb`, `pkg`, `rpm` and `appimage` require Linux. `inno` and `wix` require Windows.

| Format | Host | Host tools | Config section |
| --- | --- | --- | --- |
| [`raw`](raw.md) | Any | `cargo` | None |
| [`deb`](deb.md) | Linux | `dpkg-shlibdeps`, `dpkg-deb` | `[formats.deb]` |
| [`pkg`](pkg.md) | Linux | `makepkg`, `fakeroot`, optional `namcap` | `[formats.pkg]` |
| [`rpm`](rpm.md) | Linux | `rpmbuild` | `[formats.rpm]` |
| [`appimage`](appimage.md) | Linux | `wget`, `sha256sum` | `[formats.appimage]` |
| [`inno`](inno.md) | Windows | Inno Setup compiler (`ISCC`) | `[formats.inno]` |
| [`wix`](wix.md) | Windows | WiX CLI and UI extension (`wix`) | `[formats.wix]` |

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
supported on this host and may suggest a close match when a format name is misspelled.

Projects can restrict the selectable set with `formats.allowed` in the config. See
[Format sections](../configuration/formats.md).

## Architecture mapping

| Breadbox | `raw` | `deb` | `pkg` | `rpm` | `appimage` | `inno` | `wix` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `x86` | `x86` | `i386` | `i686` | `i686` | `i386` | `x86` | `x86` |
| `x86_64` | `x86_64` | `amd64` | `x86_64` | `x86_64` | `x86_64` | `x64` | `x64` |
| `arm` | `arm` | `armhf` | `armv7h` | `armv7hl` | `armhf` | `arm32` | Unsupported |
| `aarch64` | `aarch64` | `arm64` | `aarch64` | `aarch64` | `aarch64` | `arm64` | `arm64` |

## Shared config

Linux package formats share the settings in [Root keys](../configuration/root.md),
[Linux settings](../configuration/linux.md), [Install files](../configuration/install.md)
and [Components](../configuration/components.md). Windows package formats share
[Root keys](../configuration/root.md), [Windows settings](../configuration/windows.md),
[Install files](../configuration/install.md) and [Components](../configuration/components.md).
Each guide below covers only what is unique to that format.

## Output files

Artifact names are deterministic. A build silently replaces an existing file with the same name in
`--out-dir`. Move or rename earlier artifacts if you need to keep them.