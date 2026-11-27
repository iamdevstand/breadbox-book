# Breadbox Manual

Breadbox is a build tool for Rust desktop apps. This manual covers Breadbox 0.0.1. Install the CLI
with Cargo and run `breadbox build` to write artifacts to `dist/` by default.

Examples in this book call the installed `breadbox` command directly. Project launchers are optional.
They give contributors and CI one command that starts from the project root and calls the installed
CLI. They do not install Breadbox or pin its version.

## Start here

- [Getting started](getting-started.md) sets up a config and builds a first artifact.
- [CLI reference](cli/index.md) covers all commands, options and defaults.
- [Configuration reference](configuration/index.md) covers all `breadbox.toml` keys, required fields
  and interpolation tokens.
- [Format guides](formats/index.md) explain host tools, manifest requirements and output names for
  each format.

## A little backstory

I started Breadbox to replace a pile of shell scripts I used as a build system. Those scripts got
messy. Breadbox began as an internal tool and grew into the CLI it is now.

## License

This manual uses the same MIT license as Breadbox.
