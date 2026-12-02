#!/usr/bin/env python3
import subprocess
import sys
import tomllib
from pathlib import Path
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parents[1]
config = tomllib.loads((root / "book.toml").read_text())

site_url = config["output"]["html"]["site-url"]
if not site_url.endswith("/"):
    site_url += "/"

src_dir = root / config.get("book", {}).get("src", "src")
build_dir = root / config.get("build", {}).get("build-dir", "book")

if not build_dir.is_dir():
    sys.exit(f"error: {build_dir.relative_to(root)} not found; run `mdbook build` first")


def last_modified(path: Path) -> str | None:
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%cI", "--", str(path.relative_to(root))],
            cwd=root,
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    value = result.stdout.strip()
    return value or None


urls = []
missing_lastmod = 0
for page in sorted(build_dir.rglob("*.html")):
    rel = page.relative_to(build_dir).as_posix()
    if rel in {"404.html", "print.html", "toc.html"}:
        continue

    if rel == "index.html":
        url = site_url
        source = src_dir / "index.md"
    elif rel.endswith("/index.html"):
        url = site_url + rel[: -len("index.html")]
        source = src_dir / (rel[: -len("index.html")] + "index.md")
    else:
        url = site_url + rel
        source = src_dir / (rel[: -len(".html")] + ".md")

    entry = [f"    <url>\n        <loc>{escape(url)}</loc>"]
    lastmod = last_modified(source) if source.exists() else None
    if lastmod:
        entry.append(f"        <lastmod>{escape(lastmod)}</lastmod>")
    else:
        missing_lastmod += 1
    entry.append("    </url>")
    urls.append("\n".join(entry))

if missing_lastmod:
    print(f"warning: {missing_lastmod} page(s) missing lastmod", file=sys.stderr)
    try:
        shallow = subprocess.run(
            ["git", "rev-parse", "--is-shallow-repository"],
            cwd=root,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        shallow = ""
    if shallow == "true":
        print("warning: shallow clone; fetch full history for lastmod", file=sys.stderr)

sitemap = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(urls)
    + "\n</urlset>\n"
)

output = build_dir / "sitemap.xml"
output.write_text(sitemap)
print(f"wrote {output.relative_to(root)} with {len(urls)} URLs")
