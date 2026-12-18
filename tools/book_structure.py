"""Shared book ownership and navigation, independent of the website renderer."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Iterator

from mkdocs.utils.yaml import yaml_load


ROOT = Path(__file__).resolve().parents[1]


def nav_pages(items: list) -> Iterator[str]:
    for item in items:
        if isinstance(item, str):
            yield item
        else:
            for value in item.values():
                if isinstance(value, list):
                    yield from nav_pages(value)
                else:
                    yield value


def book_title(book: dict) -> str:
    return f"The Zabbix Book: {book['title']}"


def load_books(root: Path = ROOT, config=None) -> dict:
    if config is None:
        with (root / "mkdocs.yml").open(encoding="utf-8") as stream:
            config = yaml_load(stream)
    extra = config.get("extra", {})
    data = {"books": []}
    if [book["id"] for book in extra.get("books", [])] != ["fundamentals", "advanced"]:
        raise ValueError("Declare Fundamentals followed by Advanced in extra.books")
    for metadata in extra["books"]:
        book = dict(metadata)
        book["label"] = book_title(book)
        groups = [item[book["label"]] for item in config.get("nav", [])
                  if isinstance(item, dict) and book["label"] in item]
        if len(groups) != 1:
            raise ValueError(f"Declare exactly one navigation group for {book['label']}")
        group = groups[0]
        if (group[:1] != [{"Overview": book["landing"]}]
                or group[-1:] != [{"Subject index": book["index"]}]):
            raise ValueError(f"{book['label']} must start with Overview and end with Subject index")
        book["chapters"] = group[1:-1]
        data["books"].append(book)
    expected = {
        page.relative_to(root / "docs").as_posix()
        for page in (root / "docs").glob("ch*/*.md")
    }
    shared = {page for page in expected if page.startswith("ch00-getting-started/")}
    owners: dict[str, set[str]] = {}
    getting_started = None
    for book in data["books"]:
        seen = set()
        for chapter in book["chapters"]:
            if not isinstance(chapter, dict) or len(chapter) != 1:
                raise ValueError("Every chapter must have a numbered heading")
            label, contents = next(iter(chapter.items()))
            match = re.fullmatch(r"Chapter (\d{2}) : .+", label)
            if label == "Getting started":
                number = "00"
                if getting_started is not None and contents != getting_started:
                    raise ValueError("Getting started must use the same contents in both books")
                getting_started = contents
            elif match and match[1] != "00":
                number = match[1]
            else:
                raise ValueError(f"Chapter numbering must start at 01: {label}")
            for page in nav_pages(contents):
                if not page.startswith(f"ch{number}-"):
                    raise ValueError(f"Topic does not match chapter/figure number: {label}: {page}")
                if page in seen:
                    raise ValueError(f"Topic occurs more than once in {book['label']}: {page}")
                seen.add(page)
                owners.setdefault(page, set()).add(book["id"])
        if not shared <= seen:
            raise ValueError(f"Getting started is missing from {book['label']}")
    duplicated = {page for page, books in owners.items() if len(books) > 1}
    if duplicated != shared:
        raise ValueError(f"Only Getting started may occur in both books: {sorted(duplicated - shared)}")
    if set(owners) != expected:
        raise ValueError(
            f"Book contents differ from chapter files; "
            f"unassigned={sorted(expected - owners.keys())}, "
            f"unknown={sorted(owners.keys() - expected)}"
        )
    return data
