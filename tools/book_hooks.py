"""Present two books at stable topic URLs, with independent print editions."""

from __future__ import annotations

from copy import copy
from html import escape
from pathlib import Path
import sys
from urllib.parse import quote, unquote, urljoin, urlsplit

from bs4 import BeautifulSoup
from mkdocs.plugins import event_priority
from mkdocs.structure.files import File
from mkdocs.structure.pages import Page
from mkdocs.structure.nav import Section
from mkdocs.utils import get_relative_url
from mkdocs_print_site_plugin.renderer import Renderer
from mkdocs_print_site_plugin.urls import get_page_key

sys.path.insert(0, str(Path(__file__).resolve().parent))
from book_structure import book_title, load_books, nav_pages


ROOT = Path(__file__).resolve().parents[1]


@event_priority(100)
def on_config(config):
    structure = load_books(ROOT, config=config)
    config.extra["books"] = structure["books"]
    for book in structure["books"]:
        book["full_title"] = book_title(book)
        book["pages"] = list(nav_pages(book["chapters"]))
        book["url"] = File(book["landing"], "", config.site_dir, config.use_directory_urls).url
        book["print"] = f"print_{book['id']}/"
    return config


def books_for_page(path, config):
    return [book for book in config.extra["books"]
            if path in book["pages"] or path in (book["landing"], book["index"])]


def owner(path, config):
    books = books_for_page(path, config)
    return books[0] if len(books) == 1 else None


def contents_markdown(items, docs_dir, depth=0):
    lines = []
    for item in items:
        if isinstance(item, str):
            text = (Path(docs_dir) / item).read_text(encoding="utf-8")
            title = next(line[2:].strip() for line in text.splitlines() if line.startswith("# "))
            lines.append(f"{'    ' * depth}- [{title}]({quote(item)})")
        else:
            for label, value in item.items():
                if isinstance(value, list):
                    lines.append(f"{'    ' * depth}- **{label}**")
                    lines.extend(contents_markdown(value, docs_dir, depth + 1))
                else:
                    lines.append(f"{'    ' * depth}- [{label}]({quote(value)})")
    return lines


def on_page_markdown(markdown, page, config, files):
    book = owner(page.file.src_uri, config)
    if book and page.file.src_uri == book["landing"]:
        page.title = book["full_title"]
        return "\n".join([
            f"# {book['full_title']}", "", book["description"], "",
            f"[Subject index]({book['index']}) · [Print this book]({urljoin(config.site_url, book['print'])})", "",
            "## Contents", "", *contents_markdown(book["chapters"], config.docs_dir), "",
        ])
    return markdown


@event_priority(-50)
def on_nav(nav, config, files):
    # The plugin supplies HTML capture, scripts and template context. Its normal
    # combined print is replaced by the two book-scoped editions below.
    plugin = config.plugins["print-site"]
    if plugin.config["enabled"]:
        plugin.renderer.items = []
    # MkDocs uses one Page object per URL, even when both books link to it.
    nav.pages = list({page.file.src_uri: page for page in nav.pages}.values())
    shared = [page for page in nav.pages if len(books_for_page(page.file.src_uri, config)) > 1]
    if shared:
        chapter = Section("Getting started", shared)
        for page in shared:
            # A shared page has a neutral breadcrumb and links to both books.
            page.parent = chapter
            page.previous_page = page.next_page = None
    return nav


@event_priority(-50)
def on_page_context(context, page, config, nav):
    # Shared pages have a neutral breadcrumb parent. Mark their real sidebar
    # branches from their children so the theme keeps Getting started expanded.
    def activate_sections(items):
        for item in items:
            if item.children:
                activate_sections(item.children)
                item.active = any(child.active for child in item.children)

    activate_sections(nav.items)
    book = owner(page.file.src_uri, config)
    context["current_book"] = book
    context["shared_books"] = books_for_page(page.file.src_uri, config) if book is None else []
    context["show_book_choices"] = page.file.src_uri == "index.md"
    if book:
        page.url_to_print_page = get_relative_url(book["print"], page.url)
    return context


@event_priority(-100)
def on_post_build(config):
    plugin = config.plugins["print-site"]
    if not plugin.config["enabled"]:
        return
    template = config.theme.get_env().get_template("main.html")
    nav = plugin.context["nav"]

    def write_print(page, content, toc, book=None):
        page.content, page.toc = content, toc
        context = dict(plugin.context, page=page, current_book=book,
                       shared_books=[], show_book_choices=False, is_book_print=True)
        html = template.render(context)
        html = html.replace('loading="lazy"', '')
        script = """<script>document.addEventListener('DOMContentLoaded', function () {
remove_material_navigation(); remove_mkdocs_theme_navigation(); generate_toc();
});</script>"""
        html = html.replace("</head>", script + "</head>")
        destination = Path(page.file.abs_dest_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(html, encoding="utf-8")

    for book in config.extra["books"]:
        section = next(item for item in nav.items if item.title == book["label"])
        file = File(f"print_{book['id']}.md", "", config.site_dir, config.use_directory_urls)
        page = Page(book["full_title"], file, config)
        page.edit_url = None
        settings = copy(plugin.config)
        renderer = Renderer(settings, config, print_page=page)
        renderer.items = section.children
        allowed = {p.url for p in nav.pages if book in books_for_page(p.file.src_uri, config)}
        originals = []
        try:
            for topic in nav.pages:
                if topic.url not in allowed or not hasattr(topic, "html"):
                    continue
                originals.append((topic, topic.html))
                soup = BeautifulSoup(topic.html, "html.parser")
                for link in soup.find_all("a", href=True):
                    href = link["href"]
                    if urlsplit(href).scheme or href.startswith(("#", "//")):
                        continue
                    target = urljoin("https://book.invalid/" + topic.url, href)
                    path = unquote(urlsplit(target).path).lstrip("/")
                    if path not in {unquote(url) for url in allowed}:
                        # The other book is a real web destination, not a missing
                        # local anchor in this book's printed document.
                        link["href"] = urljoin(config.site_url, target.split("book.invalid/", 1)[1])
                for span in soup.find_all("span", id=True):
                    if span["id"].startswith("index-"):
                        span["id"] = get_page_key(topic.url) + "-" + span["id"]
                topic.html = str(soup)
            content, toc = renderer.write_combined()
            write_print(page, content, toc, book)
        finally:
            for topic, original in originals:
                topic.html = original

    # Keep the old Print Site address usable without emitting a third manuscript.
    links = "".join(
        f'<li><a href="../{book["print"]}">{escape(book["full_title"])}</a></li>'
        for book in config.extra["books"]
    )
    write_print(plugin.print_page, f"<h1>Print the books</h1><ul>{links}</ul>", [])
