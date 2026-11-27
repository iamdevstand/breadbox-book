# rpm

`rpm` builds an RPM package with `rpmbuild`. It is available only on Linux.

## Host tools

| Tool | Install hint |
| --- | --- |
| `rpmbuild` | Install `rpm-build` or `rpm-tools`. |

Common install commands:

| Distro | Command |
| --- | --- |
| Fedora/RHEL | `sudo dnf install rpm-build` |
| Debian/Ubuntu | `sudo apt install rpm` |
| Arch | `sudo pacman -S rpm-tools` |

Check with:

```text
breadbox doctor --format rpm
```

## `Cargo.toml` requirements

| Field | Requirement |
| --- | --- |
| `package.description` | Required and single-line. Used as `Summary:`. |
| `package.license` | Required and single-line. |
| `package.authors[0]` | Optional. Used as `Vendor:`. |
| `package.repository` | Optional. Used as `URL:`. |

## Config

`rpm` requires the root keys `identifier`, `description-long` and `categories`. You can also set:

```toml
identifier = "com.example.myapp"
description-long = "Example desktop application"
categories = "Utility"

[formats.rpm]
extra-requires = ["bash", "ca-certificates"]
```

Breadbox trims `extra-requires` entries, ignores blanks and writes them as `Requires:` lines. It
rejects line feeds and carriage returns in the remaining values.

Roles control the generated `%files` section:

| Role | RPM directive |
| --- | --- |
| `license`, `copyright` | `%license` |
| `doc` | `%doc` |
| `config` | `%config(noreplace)` |
| `data` under `/usr/share/licenses/` | `%license` |
| Other `data` | Plain path |

## Version and release

Breadbox splits the Cargo version at the first `-`. The base becomes the RPM version. The remainder
becomes release `0.<remainder>`. Without a `-`, the release is `1`. Breadbox normalizes unsupported
characters in each part to `.`. Repeated separators collapse. Leading or trailing separators are
trimmed.

For example, version `0.1.0-beta.1` produces RPM version `0.1.0` and release `0.beta.1`.

## Package layout and output

Breadbox creates an `rpmbuild` tree in the temporary build directory, places the binary, desktop
file, icons, the configured license component and install files there, writes a spec file and runs
`rpmbuild -bb`. The RPM
name comes from `rpmbuild`, so the exact `.<dist>.` part depends on the build host. Breadbox copies
the finished package to `--out-dir`.

Architecture mapping:

| Breadbox arch | RPM arch |
| --- | --- |
| `x86` | `i686` |
| `x86_64` | `x86_64` |
| `arm` | `armv7hl` |
| `aarch64` | `aarch64` |
