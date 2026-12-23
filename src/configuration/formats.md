# Format sections

Per-format options live under `[formats.<name>]`. Use only the options documented on the relevant
page in the [format matrix](../formats/index.md). Empty sections are valid.

## Allowed formats

Set `formats.allowed` to restrict which formats the project can build or check.

```toml
[formats]
allowed = ["rpm"]
```

Omit `allowed` to allow every format supported by the host. When set, `breadbox build` and
`breadbox doctor` reject selected formats outside the list. The list must contain at least one
format and cannot contain empty, unknown or duplicate entries. Matching is case-sensitive. Use the
format names from the [format matrix](../formats/index.md).

Breadbox parses every `[formats.<name>]` section when it loads the config, even when you did not
select that format. Unknown keys or wrong value types in any section are errors.
