# Format guides

Breadbox supports `raw`, `deb`, `pkg`, `rpm` and `appimage`. `raw` works on any host. The other four
require Linux.

| Format | Label | Host | Host tools | Config section |
| --- | --- | --- | --- | --- |
| [`raw`](raw.md) | `RAW` | Any | None beyond `cargo` | `[formats.raw]` |
| [`deb`](deb.md) | `DEB` | Linux | `dpkg-shlibdeps`, `dpkg-deb` | `[formats.deb]` |
| [`pkg`](pkg.md) | `ARCH` | Linux | `makepkg`, `fakeroot` | `[formats.pkg]` |
| [`rpm`](rpm.md) | `RPM` | Linux | `rpmbuild` | `[formats.rpm]` |
| [`appimage`](appimage.md) | `APPIMAGE` | Linux | `wget`, `sha256sum` | `[formats.appimage]` |

The host-tool tables include common install commands. They assume `sudo` is available. Package names
can vary by release, so install the equivalent packages if a command does not apply to your system.

Select formats with `-f`/`--format`:

```text
breadbox build --format raw
breadbox build -f deb,rpm
breadbox doctor -f appimage
```

With no `--format`, Breadbox builds every format supported by your host. That means all five on Linux
and `raw` alone elsewhere. Requesting a format that your host does not support is an error.

Each guide describes what your project needs, the config to set, the package layout and the output
filename.
