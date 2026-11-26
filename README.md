# breadbox-book

Source for the Breadbox Manual, an mdBook for breadbox v0.1.0.

## Requirements

- mdBook 0.5.4
- Python 3 for `scripts/check-links.py`

## Build and preview

```sh
mdbook build
mdbook serve --open
```

`mdbook build` writes the generated site to `book/`, which Git ignores.

## Checks

```sh
python3 scripts/check-links.py
mdbook test
```

`check-links.py` checks relative Markdown links under `src/`. `mdbook test` checks Rust code blocks
in the book.

## Layout

- `src/` holds the Markdown chapters and `SUMMARY.md`.
- `scripts/` holds the link checker.
- `book.toml` holds the mdBook config.
- `book/` holds the generated site.

## License

MIT. See `LICENSE`.
