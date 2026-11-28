# Format guides

Breadbox supports `raw`, `deb`, `pkg`, `rpm` and `appimage`. `raw` works on any host. The other four
require Linux.

| Format | Host | Host tools | Config section |
| --- | --- | --- | --- |
| [`raw`](raw.md) | Any | `cargo` | None |
| [`deb`](deb.md) | Linux | `dpkg-shlibdeps`, `dpkg-deb` | `[formats.deb]` |
| [`pkg`](pkg.md) | Linux | `makepkg`, `fakeroot` | `[formats.pkg]` |
| [`rpm`](rpm.md) | Linux | `rpmbuild` | `[formats.rpm]` |
| [`appimage`](appimage.md) | Linux | `wget`, `sha256sum` | None |

Package names vary by distribution. Install the equivalent packages if a hint does not apply.

## Select formats

`--format` is required for `build` and `doctor`. It accepts comma-separated values, several values
after one flag or repeated flags.

```text
breadbox build --format raw
breadbox build -f deb,rpm
breadbox doctor -f appimage
```

Requesting a format your host does not support is an error.

## Host tool hints

| Format | Install hint |
| --- | --- |
| `raw` | Install Rust with [rustup](https://rustup.rs). |
| `deb` | Usually `dpkg-dev` and `dpkg` on dpkg-based systems. |
| `pkg` | Usually `base-devel` on Arch-based systems. |
| `rpm` | Usually `rpm-build` or `rpm-tools`. |
| `appimage` | Usually `wget` and `coreutils`. |

`dpkg-shlibdeps` is not needed when `[formats.deb] shlibdeps = false`. See
[Format sections](../configuration/formats.md).

## Architecture mapping

| Breadbox | `raw` | `deb` | `pkg` | `rpm` | `appimage` |
| --- | --- | --- | --- | --- | --- |
| `x86` | `x86` | `i386` | `i686` | `i686` | `i386` |
| `x86_64` | `x86_64` | `amd64` | `x86_64` | `x86_64` | `x86_64` |
| `arm` | `arm` | `armhf` | `armv7h` | `armv7hl` | `armhf` |
| `aarch64` | `aarch64` | `arm64` | `aarch64` | `aarch64` | `aarch64` |

## Shared config

Linux package formats share the settings in [Root keys](../configuration/root.md),
[Linux settings](../configuration/linux.md), [Install files](../configuration/install.md)
and [Components](../configuration/components.md). Each guide below covers only what is unique to
that format.

## Output files

Artifact names are deterministic. A build silently replaces an existing file with the same name in
`--out-dir`. Move or rename earlier artifacts if you need to keep them.
