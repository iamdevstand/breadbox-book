# Worked example

This chapter builds a small Linux app for all five formats on a Linux host. By the end, `dist/`
contains one artifact per format.

This chapter uses the installed CLI from [Getting started](getting-started.md).

## Project layout

After you add Breadbox and write the config, your project looks like this:

```text
my-app/
├── assets/
│   └── myapp.svg
├── src/
│   └── main.rs
├── breadbox.toml
├── Cargo.toml
├── LICENSE
└── README.md
```

## `Cargo.toml`

```toml
[package]
name = "myapp"
version = "0.1.0"
edition = "2024"
description = "Example desktop application"
homepage = "https://example.com/myapp"
license = "MIT"
authors = ["Example Dev <dev@example.com>"]
```

The `deb`, `pkg` and `rpm` formats in this example need convertible package naming (and `pkg` needs a
convertible version). Breadbox reads package metadata from root config keys. This example fills them
from `Cargo.toml` with interpolation. Because the package has one binary, you do not need
`package.default-run`.

## `breadbox.toml`

Install Breadbox as shown in [Getting started](getting-started.md), then run `init` from the project
root. Add the settings below:

```toml
app-name = "My App"
description-short = "${manifest:description}"
description-long = "${manifest:description} with a small settings window"
homepage = "${manifest:homepage}"
license-name = "${manifest:license}"
publisher = "${manifest:authors.0}"

[linux]
identifier = "com.example.myapp"

[linux.desktop]
Categories = ["Utility"]

[components.license]
license-file = "LICENSE"

[linux.icons]
scalable = "assets/myapp.svg"

[install.linux.files.readme]
source = "README.md"
destination = "/usr/share/doc/myapp/README.md"
role = "doc"
mode = "0644"
formats = ["deb", "rpm", "pkg"]

[formats.deb]
extra-depends = ["ca-certificates"]

[formats.rpm]
extra-requires = ["ca-certificates"]

[formats.pkg]
extra-depends = ["ca-certificates"]
```

The root metadata supplies the packaging fields required by the selected Linux formats.
The icon satisfies AppImage and gives the generated desktop entry an `Icon=` value. The license is
placed by the [License component](components/license.md). The README is installed only for the
selected package formats. Use `--force-config` if you need to overwrite an existing config.

## Check, inspect and build

Formats must be selected explicitly:

```text
breadbox doctor --format raw,deb,pkg,rpm,appimage
breadbox info
breadbox build --format raw,deb,pkg,rpm,appimage --dry-run
breadbox build --format raw,deb,pkg,rpm,appimage
```

`doctor` checks the tools listed in the [format overview](formats/index.md). `--dry-run` resolves and
validates the project, prints the summary and exits. The final build compiles the binary and writes
an artifact for each format that succeeds.

## Resulting `dist/`

On an `x86_64` Linux host, names look like this:

```text
dist/
├── myapp_0.1.0_x86_64
├── myapp_0.1.0_x86_64.AppImage
├── myapp_0.1.0_amd64.deb
├── myapp-0.1.0-1-x86_64.pkg.tar.zst
└── myapp-0.1.0-1<dist?>.x86_64.rpm
```

`rpmbuild` chooses the RPM filename, so the optional `%{?dist}` suffix (for example `.fc44`) depends on the build host.
Exact naming rules are in the [RPM guide](formats/rpm.md).

## Next steps

- Add [install files](install/index.md) for data your app needs at runtime.
- Add [extra dependencies](configuration/formats.md) when shared-library detection misses something.
- Use [interpolation](configuration/interpolation.md) to avoid repeating the version or package name.
