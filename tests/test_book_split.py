from __future__ import annotations

from copy import deepcopy
from pathlib import Path
import sys
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from book_structure import book_title, load_books, nav_pages
from build_subject_index import (
    Entry, IndexError, Subterm, Target, filter_entries, load_entries,
)


class BookSplitTests(unittest.TestCase):
    def test_only_getting_started_is_shared(self):
        books = load_books()["books"]
        pages = [list(nav_pages(book["chapters"])) for book in books]
        shared = {
            "ch00-getting-started/initial-steps.md",
            "ch00-getting-started/Requirements.md",
            "ch00-getting-started/preparation.md",
        }
        self.assertEqual(set(pages[0]) & set(pages[1]), shared)
        self.assertEqual(books[0]["chapters"][0], books[1]["chapters"][0])
        expected = {p.relative_to(ROOT / "docs").as_posix() for p in (ROOT / "docs").glob("ch*/*.md")}
        self.assertEqual(set(pages[0]) | set(pages[1]), expected)
        for path in (
            "ch13-advanced-security/partitioning-database.md",
            "ch13-advanced-security/partitioning-postgresql-database.md",
        ):
            self.assertIn(path, pages[0])
        for path in (
            "ch07-zabbix-alerts/cep.md",
            "ch13-advanced-security/storing-data-in-clickhousedb.md",
            "ch04-zabbix-collecting-data/telemetry.md",
        ):
            self.assertIn(path, pages[1])

    def test_missing_and_duplicate_topics_fail(self):
        structure = load_books()
        for duplicate in (False, True):
            with self.subTest(duplicate=duplicate), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                (root / "docs/ch01-test").mkdir(parents=True)
                (root / "docs/ch01-test/topic.md").write_text("# Topic\n")
                data = deepcopy(structure)
                data["books"][0]["chapters"] = [{"Chapter 01 : Test": ["ch01-test/topic.md"]}]
                data["books"][1]["chapters"] = [{"Chapter 01 : Test": ["ch01-test/topic.md"]}] if duplicate else []
                if not duplicate:
                    (root / "docs/ch01-test/new.md").write_text("# New\n")
                config = {"extra": {"books": []}, "nav": []}
                for book in data["books"]:
                    chapters = book.pop("chapters")
                    config["extra"]["books"].append(book)
                    config["nav"].append({book["label"]: [
                        {"Overview": book["landing"]}, *chapters,
                        {"Subject index": book["index"]},
                    ]})
                (root / "mkdocs.yml").write_text(yaml.safe_dump(config))
                with self.assertRaises(ValueError):
                    load_books(root)

    def test_membership_comes_from_mkdocs_navigation(self):
        from mkdocs.utils.yaml import yaml_load

        with (ROOT / "mkdocs.yml").open() as stream:
            config = yaml_load(stream)
        metadata = config["extra"]["books"]
        self.assertTrue(all("chapters" not in book for book in metadata))
        groups = {label: items for item in config["nav"] for label, items in item.items()}
        first = groups["The Zabbix Book: Fundamentals"]
        second = groups["The Zabbix Book: Advanced"]
        moved = first[-2]["Chapter 16 : Real world examples"].pop()
        first.pop(-2)
        second[-2]["Chapter 16 : Real world examples"].append(moved)
        moved_pages = set(nav_pages([moved]))
        books = load_books(config=config)["books"]
        self.assertFalse(moved_pages & set(nav_pages(books[0]["chapters"])))
        self.assertTrue(moved_pages <= set(nav_pages(books[1]["chapters"])))

    def test_book_titles_are_consistent(self):
        books = load_books()["books"]
        self.assertEqual([book_title(book) for book in books], [
            "The Zabbix Book: Fundamentals", "The Zabbix Book: Advanced",
        ])
        self.assertTrue(all(book["label"] == book_title(book) for book in books))
        for book in books:
            heading = (ROOT / "docs" / book["landing"]).read_text().splitlines()[0]
            self.assertEqual(heading, "# " + book_title(book))

    def test_apm_and_all_topics_keep_their_chapter_numbers(self):
        books = load_books()["books"]
        advanced = books[1]
        collection = next(ch["Chapter 04 : Collecting data"]
                          for ch in advanced["chapters"] if "Chapter 04 : Collecting data" in ch)
        self.assertIn("ch04-zabbix-collecting-data/telemetry.md", collection)
        for book in books:
            self.assertEqual(next(iter(book["chapters"][0])), "Getting started")
            self.assertTrue(next(iter(book["chapters"][1])).startswith("Chapter 01 : "))
            for chapter in book["chapters"][1:]:
                label, contents = next(iter(chapter.items()))
                self.assertRegex(label, r"^Chapter [0-9]{2} : ")
                number = label.split()[1]
                self.assertNotEqual(number, "00")
                self.assertTrue(all(page.startswith(f"ch{number}-") for page in nav_pages(contents)))

    def test_other_topics_cannot_be_shared(self):
        from mkdocs.utils.yaml import yaml_load

        with (ROOT / "mkdocs.yml").open() as stream:
            config = yaml_load(stream)
        groups = {label: items for item in config["nav"] for label, items in item.items()}
        advanced = groups["The Zabbix Book: Advanced"]
        collection = next(ch["Chapter 04 : Collecting data"] for ch in advanced
                          if isinstance(ch, dict) and "Chapter 04 : Collecting data" in ch)
        collection.append("ch04-zabbix-collecting-data/dependent.md")
        with self.assertRaisesRegex(ValueError, "Only Getting started"):
            load_books(config=config)

    def test_getting_started_must_remain_in_both_books(self):
        from mkdocs.utils.yaml import yaml_load

        with (ROOT / "mkdocs.yml").open() as stream:
            config = yaml_load(stream)
        advanced = next(group["The Zabbix Book: Advanced"] for group in config["nav"]
                        if "The Zabbix Book: Advanced" in group)
        advanced.pop(1)
        with self.assertRaisesRegex(ValueError, "Getting started is missing"):
            load_books(config=config)

    def test_indexes_share_only_getting_started_locators(self):
        entries = load_entries(ROOT / "index/en.yml")

        def targets(items):
            return [target for entry in items
                    for target in (*entry.targets, *(t for s in entry.subterms for t in s.targets))]

        actual = []
        terms = set()
        for book in load_books()["books"]:
            pages = set(nav_pages(book["chapters"]))
            selected = filter_entries(entries, pages)
            terms.update(entry.term for entry in selected)
            actual.extend(targets(selected))
            self.assertTrue(all(t.start.partition("#")[0] in pages for t in targets(selected)))
        expected = [target for target in targets(entries)
                    for _ in range(2 if target.start.startswith("ch00-getting-started/") else 1)]
        self.assertCountEqual(actual, expected)
        self.assertEqual(terms, {entry.term for entry in entries})

    def test_reference_only_index_heading_keeps_local_destinations(self):
        entries = load_entries(ROOT / "index/en.yml")
        book = load_books()["books"][0]
        selected = filter_entries(entries, set(nav_pages(book["chapters"])))
        entry = next(entry for entry in selected if entry.term == "database partitioning")
        self.assertIn("MariaDB, partitioning", entry.see_also)
        self.assertIn("TimescaleDB", entry.see_also)
        self.assertNotIn("ClickHouse, retention", entry.see_also)

    def test_index_prunes_empty_subterms_and_aliases(self):
        local = Target("local", "ch01-zabbix-components/architecture.md")
        remote = Target("remote", "ch12-zabbix-api/chapter.md")
        entries = (
            Entry("shared", (), (Subterm("local", (local,)), Subterm("remote", (remote,))), None, ("remote",)),
            Entry("remote", (remote,), (), None, ()),
            Entry("alias", (), (), "remote", ()),
            Entry("alias chain", (), (), "alias", ()),
        )
        selected = filter_entries(entries, {local.start})
        self.assertEqual([e.term for e in selected], ["shared"])
        self.assertEqual([s.term for s in selected[0].subterms], ["local"])
        self.assertEqual(selected[0].see_also, ())

    def test_cross_book_index_ranges_fail(self):
        target = Target("range", "ch01-zabbix-components/architecture.md", "ch12-zabbix-api/chapter.md")
        with self.assertRaises(IndexError):
            filter_entries((Entry("test", (target,), (), None, ()),), {target.start})


if __name__ == "__main__":
    unittest.main()
