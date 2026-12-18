"""Shared book ownership and navigation, independent of the website renderer."""

from __future__ import annotations

from pathlib import Path
from typing import Iterator

import yaml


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


def load_books(root: Path = ROOT) -> dict:
    data = yaml.safe_load((root / "config/books.yml").read_text(encoding="utf-8"))
    if not isinstance(data.get("edition"), str) or not data["edition"].strip():
        raise ValueError("config/books.yml must declare an edition")
    if [book["id"] for book in data["books"]] != ["fundamentals", "advanced"]:
        raise ValueError("Declare Fundamentals followed by Advanced")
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
