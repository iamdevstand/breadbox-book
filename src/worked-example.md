# Worked example

This chapter builds a small Linux app from a fresh project. By the end, `dist/` contains an artifact
for each supported Linux format that builds.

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

## Your `Cargo.toml`

```toml
[package]
name = "myapp"
version = "0.1.0"
edition = "2024"
description = "Example desktop application"
license = "MIT"
authors = ["Example Dev <dev@example.com>"]
repository = "https://example.com/myapp"
```

The description and first author are needed for `deb`. `pkg` also needs a license plus a convertible
package name and version. `rpm` needs a description and license. Because the package has one binary,
you do not need `package.default-run`.

## Create the config

Install Breadbox as shown in [Getting started](getting-started.md), then run `init` from the project
root:

```text
breadbox init
```

`init` writes a `breadbox.toml` that records the installed CLI version. Keep that generated line.
Replace the rest of the file with the config below. Use `--force-config` if you need to overwrite an
existing file.

## `breadbox.toml`

```toml
app-name = "My App"
identifier = "com.example.myapp"
description-long = "Example desktop application with a small settings window"
categories = "Utility"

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

The icon is needed by `appimage`. Breadbox also stages it for the other Linux formats. The default
desktop entry uses the identifier as its `Icon=` value. Breadbox places the license where each format
expects it and installs the README only for the three package formats.

## Check, inspect and build

```text
breadbox doctor
breadbox info
breadbox build --dry-run
breadbox build
```

`doctor` checks `cargo` and the tools for all five formats selected by default on Linux.
`--dry-run` checks that Cargo is available, validates the manifest and config, prints the resolved
summary and exits. The final `build` compiles the binary and writes an artifact for each format that
succeeds.

## Resulting `dist/`

On an `x86_64` Linux host, names look like this:

```text
dist/
├── myapp_0.1.0_x86_64
├── myapp_0.1.0_x86_64.AppImage
├── myapp_0.1.0_amd64.deb
├── myapp-0.1.0-1-x86_64.pkg.tar.zst
└── myapp-0.1.0-1.<dist>.x86_64.rpm
```

`rpmbuild` chooses the RPM filename, so the `.<dist>.` part depends on the build host and can be empty.
Exact naming rules are in the [format guides](formats/index.md).

## Next steps

- Add [install files](configuration/install.md) for data your app needs at runtime.
- Add [extra dependencies](configuration/formats.md) for `deb` when `dpkg-shlibdeps` does not find
  everything your app needs.
- Use [interpolation](configuration/interpolation.md) to avoid repeating the version or package
  name in your config.
