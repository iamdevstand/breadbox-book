# Format sections

Per-format options live under `[formats.<name>]`. Breadbox accepts sections for all supported formats
even when you do not select that format for the current build. It also rejects unknown keys inside a
section.

| Section | Keys | Default | Description |
| --- | --- | --- | --- |
| `[formats.raw]` | None | Empty | No options. |
| `[formats.deb]` | `extra-depends` | `[]` | Extra `Depends:` clauses. |
| `[formats.rpm]` | `extra-requires` | `[]` | Extra `Requires:` entries. |
| `[formats.pkg]` | `extra-depends` | `[]` | Extra `depends=()` entries. |
| `[formats.appimage]` | None | Empty | No options, but requires at least one `[linux.icons]` entry. |

## `extra-depends` and `extra-requires`

```toml
[formats.deb]
extra-depends = ["libc6 (>= 2.34)", "ca-certificates"]

[formats.rpm]
extra-requires = ["bash", "ca-certificates"]

[formats.pkg]
extra-depends = ["glibc", "bash"]
```

Breadbox trims deb and rpm entries and ignores blanks, but it rejects carriage returns and line
feeds. For deb, it appends the entries after the dependencies found by `dpkg-shlibdeps`. For rpm, it
writes each entry as a `Requires:` line.

For pkg, breadbox trims each entry and allows only ASCII letters, digits and `@ . _ + - < = > :`.
It writes the entries into the PKGBUILD `depends=()` array.

## Empty sections

Empty sections are valid. You can write them as tables:

```toml
[formats.raw]

[formats.appimage]

[formats.deb]
```

You can also write them as inline values:

```toml
formats.raw = {}
formats.appimage = {}
formats.deb = {}
```

See the [format guides](../formats/index.md) for host tools, manifest requirements and artifact
names.
