"""Shared book ownership and navigation, independent of the website renderer."""

from __future__ import annotations

from pathlib import Path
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


def book_title(book: dict, edition: str) -> str:
    return f"The Zabbix Book: {edition}: {book['title']}"


def load_books(root: Path = ROOT, config=None) -> dict:
    if config is None:
        with (root / "mkdocs.yml").open(encoding="utf-8") as stream:
            config = yaml_load(stream)
    extra = config.get("extra", {})
    data = {"edition": extra.get("book_edition"), "books": []}
    if not isinstance(data["edition"], str) or not data["edition"].strip():
        raise ValueError("mkdocs.yml must declare extra.book_edition")
    if [book["id"] for book in extra.get("books", [])] != ["fundamentals", "advanced"]:
        raise ValueError("Declare Fundamentals followed by Advanced in extra.books")
    for metadata in extra["books"]:
        book = dict(metadata)
        book["label"] = f"Book {book['number']} — {book['title']}"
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
    owners: dict[str, str] = {}
    for book in data["books"]:
        for page in nav_pages(book["chapters"]):
            if page in owners:
                raise ValueError(f"Topic occurs more than once: {page}")
            owners[page] = book["id"]
    expected = {
        page.relative_to(root / "docs").as_posix()
        for page in (root / "docs").glob("ch*/*.md")
    }
    if set(owners) != expected:
        raise ValueError(
            f"Book contents differ from chapter files; "
            f"unassigned={sorted(expected - owners.keys())}, "
            f"unknown={sorted(owners.keys() - expected)}"
        )
    return data
