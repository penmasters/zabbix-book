#!/usr/bin/env python3
"""Validate a composed Pages artifact against docs-versions.yml."""

from __future__ import annotations

import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from bs4 import BeautifulSoup
import yaml

from book_structure import load_books, nav_pages
from mkdocs_print_site_plugin.urls import get_page_key


class References(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.values: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        wanted = "href" if tag in {"a", "link"} else "src" if tag in {"img", "script"} else None
        if wanted:
            for name, value in attrs:
                if name == wanted and value:
                    self.values.append(value)


def exists(site: Path, page: Path, reference: str) -> bool:
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc or reference.startswith(("#", "mailto:", "tel:", "data:")):
        return True
    raw_path = unquote(parsed.path)
    if not raw_path:
        return True
    candidate = site / raw_path.lstrip("/") if raw_path.startswith("/") else page.parent / raw_path
    if raw_path.endswith("/"):
        candidate /= "index.html"
    elif candidate.is_dir():
        candidate /= "index.html"
    return candidate.exists()


def validate_books(root: Path) -> list[str]:
    """Check actual rendered ownership and index anchors, including print."""
    problems = []
    books = load_books()["books"]
    for book in books:
        required = (book["landing"], book["index"], f"print_{book['id']}.md")
        for source in required:
            if not (root / source.removesuffix(".md") / "index.html").is_file():
                problems.append(f"{root}: missing book output for {source}")
        printed = root / f"print_{book['id']}/index.html"
        if not printed.is_file():
            continue
        soup = BeautifulSoup(printed.read_text(encoding="utf-8"), "html.parser")
        content = soup.select_one("#print-site-page")
        if content is None:
            problems.append(f"{printed}: missing printed manuscript")
            continue
        ids = [node["id"] for node in content.select("[id]")]
        current_sources = set(nav_pages(book["chapters"]))
        for candidate in books:
            for source in nav_pages(candidate["chapters"]):
                key = get_page_key(quote(source.removesuffix(".md")) + "/")
                expected_count = 1 if source in current_sources else 0
                if ids.count(key) != expected_count:
                    problems.append(f"{printed}: topic ownership/count incorrect for {source}")
        for link in content.select(".subject-index a[href]"):
            href = link["href"]
            if not href.startswith("#") or href[1:] not in ids:
                problems.append(f"{printed}: invalid book index destination {href}")

        index = root / book["index"].removesuffix(".md") / "index.html"
        if index.is_file():
            soup = BeautifulSoup(index.read_text(encoding="utf-8"), "html.parser")
            allowed = {
                (root / path.removesuffix(".md") / "index.html").resolve()
                for path in nav_pages(book["chapters"])
            }
            for link in soup.select(".subject-index .index-target, .subject-index .index-range-end"):
                target = (index.parent / unquote(urlsplit(link["href"]).path) / "index.html").resolve()
                if target not in allowed:
                    problems.append(f"{index}: index points outside its book: {link['href']}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("site", type=Path)
    parser.add_argument("--metadata", type=Path, default=Path(".github/docs-versions.yml"))
    args = parser.parse_args()
    site = args.site.resolve()

    metadata = yaml.safe_load(args.metadata.read_text(encoding="utf-8"))
    expected = [
        (
            str(item["id"]),
            str(item["label"]),
            str(item["path"]).strip("/") + "/",
            [str(alias).strip("/") + "/" for alias in item.get("aliases", [])],
        )
        for item in metadata["versions"]
        if item.get("website", True)
    ]
    manifest = json.loads((site / "versions.json").read_text(encoding="utf-8"))
    actual = [
        (item["version"], item["title"], item["url"], item.get("aliases", []))
        for item in manifest
    ]
    if actual != expected:
        raise SystemExit(f"selector does not match metadata: {actual!r}")

    problems: list[str] = []
    for _version, _title, url, aliases in expected:
        root = site / url
        for required in ("index.html", "search/search_index.json", "assets"):
            if not (root / required).exists():
                problems.append(f"missing {url}{required}")
        index = root / "index.html"
        if index.is_file() and "data-version-manifest=" not in index.read_text(
            encoding="utf-8", errors="replace"
        ):
            problems.append(f"missing version selector hook in {url}index.html")
        if index.is_file() and 'class="book-choices"' in index.read_text(encoding="utf-8"):
            problems.extend(validate_books(root))
        for alias in aliases:
            if not (site / alias / "index.html").is_file():
                problems.append(f"missing alias redirect {alias}index.html")

    pages = list(site.rglob("*.html"))
    for page in pages:
        parser_html = References()
        parser_html.feed(page.read_text(encoding="utf-8", errors="replace"))
        for reference in parser_html.values:
            if not exists(site, page, reference):
                problems.append(f"{page.relative_to(site)} -> {reference}")
                if len(problems) >= 50:
                    break
        if len(problems) >= 50:
            break

    if problems:
        raise SystemExit("Versioned-site validation failed:\n" + "\n".join(problems))
    print(
        f"Validated {len(expected)} versions and {len(pages)} HTML pages: "
        "selector, assets, search indexes, and local links"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
