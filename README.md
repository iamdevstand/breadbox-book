# breadbox-book

Source for the Breadbox Manual.

## Requirements

- mdBook 0.5.4
- Python 3.11+ for `scripts/check-links.py` and `scripts/generate-sitemap.py`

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

After `mdbook build`, generate the sitemap from the built pages:

```sh
python3 scripts/generate-sitemap.py
```

## Layout

- `src/` holds the Markdown chapters, `SUMMARY.md` and static files such as `robots.txt`.
- `scripts/` holds the link checker and sitemap generator.
- `book.toml` holds the mdBook config.
- `book/` holds the generated site.

## License

MIT License - see [LICENSE](LICENSE) for full details.
