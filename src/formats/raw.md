# raw

`raw` copies the built binary into the output directory. It works on any host and has no options.

See [Format overview](index.md) for host/tools and architecture mapping.

## Requirements

- One buildable binary, or `package.default-run` in `Cargo.toml`.
- No format-specific config.

## Config

`[formats.raw]` exists but has no options.

## Behavior

- No desktop files, icons, components or install files are added.
- On Unix, the copied file is set to mode `0755`.

## Output

```text
<package-name>_<version>_<arch>[.exe]
```

The `.exe` suffix is added on Windows.
