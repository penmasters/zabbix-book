# MkDocs to EPUB

Copy this `epub/` directory into the repository root alongside `mkdocs.yml`.
Requires Python 3.10+, Pandoc 3.x, and Mermaid CLI for books containing Mermaid.

## macOS setup

```sh
brew install pandoc node
npm install -g @mermaid-js/mermaid-cli
python3 -m venv epub/.venv
source epub/.venv/bin/activate
pip install -r epub/requirements.txt
```

Optional: install EPUBCheck (`brew install epubcheck`).

Place the existing ebook cover at `epub/cover.png` and complete `epub/metadata.yml`.

## Build

```sh
python epub/build_epub.py
python epub/build_epub.py --strict --check
```

Use `--config /path/to/mkdocs.yml` to select another MkDocs configuration and
`--output filename.epub` to change the output filename. `--cover` and `--metadata`
accept alternative paths. All output goes into `epub/build/`, which is deleted and
recreated for each build. Mermaid PNGs are cached separately in `epub/cache/mermaid/`.
The default Zabbix Book build reads the current checkout's `docs/` directory.
Set `ZABBIX_BOOK_DOCS_DIR` to use a different documentation directory.

## Conversion details

The EPUB contents follow the MkDocs navigation groups, with pages and their
sections nested below the chapter headings. Page-local anchors are prefixed
to avoid collisions. Standard inline relative Markdown links and images are
rewritten. Bare image filenames also resolve to a unique file within the chapter
directory. Admonitions are expanded, and content tabs become sequential sections.
Mermaid is rendered on a white background at scale 3. A missing image or rendering
failure for a local asset aborts the build. If an external image cannot be fetched,
the EPUB uses its description. Unresolved links are reported in `build/warnings.txt`.
`--strict` turns collected warnings into errors. A missing cover is reported separately.

The EPUB subject index uses links to letters, terms, and chapter sections. It
omits range-end markers used to generate page numbers in print.

## Limitations and review

MkDocs plugins, includes, macros, reference-style links, raw HTML image paths,
custom slugifiers, complex nested constructs, downloadable attachments, and
absolute site links may require additional preprocessing. Check warnings and
inspect the output in Apple Books and Kindle Previewer before publishing.
