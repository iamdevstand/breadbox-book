# raw

`raw` copies your built binary into the output directory. It works on any host. It needs no host
tools beyond `cargo` and has no options.

```text
breadbox build --format raw
```

## Requirements

- One buildable binary or `package.default-run` in your `Cargo.toml`.
- No format-specific config is required. A generated `breadbox.toml` only pins `breadbox-version`.

## Output

The artifact is named:

```text
<package-name>_<version>_<arch>
```

On Windows, the name gains a `.exe` suffix. On Unix, Breadbox sets the copied file permissions to
`0755`.

Examples:

```text
myapp_0.1.0_x86_64
myapp_0.1.0_aarch64.exe
```

Breadbox copies the binary reported by `breadbox info` as `exe`. It writes the copy to `--out-dir`,
which defaults to `<project-root>/dist`.

`raw` does not add desktop files, icons, components or install files.
