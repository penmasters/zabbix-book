#!/usr/bin/env python3
"""Build a reflowable EPUB from a MkDocs navigation tree."""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown import Markdown

HERE = Path(__file__).resolve().parent


def run(args):
    subprocess.run([str(x) for x in args], check=True)


class ConfigLoader(yaml.SafeLoader):
    pass


def unknown_tag(loader, suffix, node):
    if isinstance(node, yaml.ScalarNode):
        return loader.construct_scalar(node)
    if isinstance(node, yaml.SequenceNode):
        return loader.construct_sequence(node)
    return loader.construct_mapping(node)


ConfigLoader.add_multi_constructor('!', unknown_tag)


def python_name(loader, name, node):
    # Keep MkDocs extension callbacks as text without importing them.
    loader.construct_scalar(node)
    return name


ConfigLoader.add_multi_constructor('tag:yaml.org,2002:python/name:', python_name)


def env_value(loader, node):
    default = None
    if isinstance(node, yaml.SequenceNode):
        names = node.value
        if len(names) > 1:
            default = loader.construct_object(names[-1])
            names = names[:-1]
    else:
        names = [node]

    for name in names:
        key = loader.construct_scalar(name)
        if key in os.environ:
            value = os.environ[key]
            tag = loader.resolve(yaml.ScalarNode, value, (True, False))
            return loader.construct_object(yaml.ScalarNode(tag, value))
    return default


ConfigLoader.add_constructor('!ENV', env_value)


def slug(text):
    text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9_-]+', '-', text.lower()).strip('-') or 'section'


def nav_entries(node, depth=0, title=None):
    if isinstance(node, list):
        for entry in node:
            yield from nav_entries(entry, depth, title)
    elif isinstance(node, dict):
        for label, entry in node.items():
            if isinstance(entry, list):
                label = str(label).strip()
                if entry and isinstance(entry[0], str) and Path(entry[0]).name == 'chapter.md':
                    yield entry[0], label, depth
                    entry = entry[1:]
                else:
                    yield None, label, depth
                yield from nav_entries(entry, depth + 1)
            else:
                yield from nav_entries(entry, depth, str(label))
    elif isinstance(node, str) and node.lower().endswith('.md'):
        yield node, title, depth
    elif isinstance(node, str) and urlsplit(node).scheme:
        print(f'Skipping external navigation entry: {node}')
    else:
        raise ValueError(f'Unsupported navigation entry: {node!r}')


FENCE = re.compile(r'^([ \t]*)(`{3,}|~{3,})(.*)$')
HEADING = re.compile(r'^(#{1,6})\s+(.+?)\s*$')
LINK = re.compile(r'''(!?\[[^\]\n]*\]\()(<[^>\n]+>|[^)\n]+?)(\s+(?:"[^"\n]*"|'[^'\n]*'))?\)''')
ADMONITION = re.compile(r'^(!!!|\?\?\?\+?)\s+([\w-]+)(?:\s+"(.*)")?\s*$')
TAB = re.compile(r'^===\s+"(.*)"\s*$')
HTML_ANCHOR = re.compile(r'<span id="([^"]+)"></span>')
INDEX_RANGE_END = re.compile(r'\[\]\([^\n)]*\)\{\s*\.index-range-end\s*\}')
TERMINAL_ESCAPE = re.compile(r'\x1b\[[0-?]*[ -/]*[@-~]')


class Builder:
    def __init__(self, args):
        self.args = args
        self.config = (args.config or HERE.parent / 'mkdocs.yml').resolve()
        self.root = self.config.parent
        cfg = yaml.load(self.config.read_text(encoding='utf-8'), Loader=ConfigLoader)
        docs_dir = cfg.get('docs_dir', 'docs')
        if args.config is None and docs_dir == '.build/docs' and 'ZABBIX_BOOK_DOCS_DIR' not in os.environ:
            # The website build stages its sources here. Use the current checkout locally.
            docs_dir = 'docs'
        self.docs = (self.root / docs_dir).resolve()
        self.site_url = cfg.get('site_url', '') or ''
        self.build = HERE / 'build'
        self.cache = HERE / 'cache' / 'mermaid'
        self.pages = {}
        self.warnings = []
        self.entries = []
        for name, title, depth in nav_entries(cfg['nav']):
            if name is None:
                self.entries.append((None, title, depth))
                continue
            path = (self.docs / name).resolve()
            if path in self.pages:
                self.warn(f'Duplicate nav entry skipped: {name}')
                continue
            if not path.is_file() or not path.is_relative_to(self.docs):
                raise ValueError(f'Invalid navigation file: {name}')
            prefix = 'page-' + hashlib.sha256(name.encode()).hexdigest()[:12]
            self.pages[path] = prefix
            self.entries.append((path, title, depth))
        if not self.pages:
            raise ValueError('No Markdown pages in nav')
        self.anchors = {}
        self.heading_parser = Markdown(extensions=['toc', 'attr_list'])
        self.renderer_version = None

    def warn(self, message):
        self.warnings.append(message)
        print('WARNING:', message, file=sys.stderr)

    def asset(self, path):
        if not path.is_file():
            raise ValueError(f'Missing image: {path}')
        name = hashlib.sha256(path.read_bytes()).hexdigest()[:20] + path.suffix.lower()
        dest = self.build / 'images' / name
        if not dest.exists():
            shutil.copyfile(path, dest)
        return 'images/' + name

    def mermaid(self, code):
        if self.renderer_version is None:
            self.renderer_version = subprocess.check_output(['mmdc', '--version'], text=True).strip()
        key = hashlib.sha256((self.renderer_version + '\nwhite/default/3\n' + code).encode()).hexdigest()
        png = self.cache / (key + '.png')
        if not png.exists():
            source = self.build / (key + '.mmd')
            source.write_text(code)
            temporary = self.cache / (key + '.tmp.png')
            try:
                run(['mmdc', '-i', source, '-o', temporary, '-t', 'default', '-b', 'white', '-s', '3'])
                temporary.replace(png)
            finally:
                temporary.unlink(missing_ok=True)
        return self.asset(png)

    def rewrite_link(self, match, path):
        start, target, title = match.groups()
        target = target.strip().strip('<>')
        end = (title or '') + ')'
        u = urlsplit(target)
        image = start.startswith('!')
        if u.scheme or u.netloc:
            if image:
                self.warn(f'Remote image not localized: {target} ({path.name})')
            return match.group(0)
        relative = unquote(u.path)
        destination = (path.parent / relative).resolve() if relative else path
        if image:
            # MkDocs autolinks lets the book refer to chapter images by filename.
            if not destination.is_file() and relative and Path(relative).name == relative:
                matches = [p for p in path.parent.rglob(destination.name) if p.is_file()]
                if len(matches) == 1:
                    destination = matches[0]
            return start + self.asset(destination) + end
        if destination not in self.pages and u.path:
            candidates = [destination / 'index.md', destination.with_suffix('.md')]
            destination = next((p for p in candidates if p in self.pages), destination)
            if destination not in self.pages and Path(relative).name == relative:
                matches = [p for p in self.pages if p.name == relative]
                if len(matches) == 1:
                    destination = matches[0]
        if destination in self.pages:
            anchor = self.pages[destination]
            if u.fragment:
                key = (destination, unquote(u.fragment))
                if key not in self.anchors:
                    self.warn(f'Unresolved anchor {target} in {path.name}')
                anchor = self.anchors.get(key, anchor + '--' + slug(unquote(u.fragment)))
            return start + '#' + anchor + end
        if u.path.endswith('.md'):
            self.warn(f'Page outside EPUB nav: {target} ({path.name})')
        elif u.path and destination.is_file():
            self.warn(f'Non-image download link needs review: {target} ({path.name})')
        return match.group(0)

    def heading_id(self, label):
        # Use the same Markdown heading IDs as the website's index generator.
        self.heading_parser.reset().convert('# ' + label)
        return self.heading_parser.toc_tokens[0]['id']

    def blocks(self, lines, path, collect=False, seen=None, depth=0):
        out = []
        i = 0
        if seen is None:
            seen = set()
        while i < len(lines):
            line = lines[i]
            fence = FENCE.match(line)
            if fence:
                indent, marker, info = fence.groups()
                j = i + 1
                closing = re.compile(r'^\s*' + re.escape(marker[0]) + '{' + str(len(marker)) + r',}\s*$')
                while j < len(lines) and not closing.match(lines[j]):
                    j += 1
                if j == len(lines):
                    raise ValueError(f'Unclosed code fence in {path}')
                if not collect:
                    if info.strip().split()[:1] == ['mermaid']:
                        out.extend(['', f'![Mermaid diagram]({self.mermaid(chr(10).join(lines[i+1:j]))})', ''])
                    else:
                        out.extend(lines[i:j+1])
                i = j + 1
                continue
            special = ADMONITION.match(line) or TAB.match(line)
            if special:
                j = i + 1
                body = []
                while j < len(lines) and (not lines[j].strip() or lines[j].startswith('    ') or lines[j].startswith('\t')):
                    body.append(lines[j][4:] if lines[j].startswith('    ') else lines[j].removeprefix('\t'))
                    j += 1
                if not collect:
                    if TAB.match(line):
                        out.extend(['', '**' + special.group(1) + '**', ''])
                    else:
                        kind = special.group(2)
                        title = special.group(3) if special.group(3) is not None else kind.capitalize()
                        out.extend(['', f'<div class="admonition {kind}">', ''])
                        if title:
                            out.extend(['**' + title + '**', ''])
                out.extend(self.blocks(body, path, collect, seen, depth))
                if not collect and ADMONITION.match(line):
                    out.extend(['', '</div>', ''])
                i = j
                continue
            heading = HEADING.match(line)
            if heading:
                marks, label = heading.groups()
                explicit = re.search(r'\s*\{#([^}]+)\}\s*$', label)
                if explicit:
                    original = explicit.group(1)
                    label = label[:explicit.start()]
                else:
                    original = self.heading_id(label)
                base = original
                suffix = 1
                while original in seen:
                    original = f'{base}_{suffix}'
                    suffix += 1
                seen.add(original)
                anchor = self.pages[path] + '--' + slug(original)
                if collect:
                    self.anchors[path, original] = anchor
                else:
                    level = min(6, depth + max(2, len(marks)))
                    out.append('#' * level + ' ' + label + ' {#' + anchor + '}')
            elif collect:
                for anchor in HTML_ANCHOR.findall(line):
                    self.anchors[path, anchor] = self.pages[path] + '--' + slug(anchor)
            else:
                line = HTML_ANCHOR.sub(lambda m: f'[]{{#{self.anchors[path, m[1]]}}}', line)
                out.append(LINK.sub(lambda m: self.rewrite_link(m, path), line))
            i += 1
        return out

    def source(self, path):
        text = path.read_text(encoding='utf-8-sig')
        text = TERMINAL_ESCAPE.sub('', text)
        if path == self.docs / 'subject-index.md':
            text = INDEX_RANGE_END.sub('', text)
            text = text.replace(
                'On the website, each locator is a link. In the\n'
                'print edition, locators are rendered as page numbers.',
                'Choose a letter to jump to its entries, or follow a link to the relevant section.',
            )
        return re.sub(r'\A---\s*\n.*?\n---\s*\n', '', text, count=1, flags=re.S).splitlines()

    def build_book(self):
        if self.build.exists():
            shutil.rmtree(self.build)
        (self.build / 'images').mkdir(parents=True)
        self.cache.mkdir(parents=True, exist_ok=True)
        for path, _, _ in self.entries:
            if path is not None:
                self.blocks(self.source(path), path, True)
        combined = []
        for number, (path, title, depth) in enumerate(self.entries, 1):
            marks = '#' * min(6, depth + 1)
            if path is None:
                combined.extend(['', f'{marks} {title} {{#nav-group-{number}}}', ''])
                continue
            print('Processing', path.relative_to(self.docs))
            lines = self.source(path)
            first = next((i for i, line in enumerate(lines) if line.strip()), None)
            if first is not None and lines[first].startswith('# '):
                heading = HEADING.match(lines[first])
                if heading:
                    title = title or re.sub(r'\s*\{#.*?\}$', '', heading.group(2))
                    # Preserve original heading anchor as a separate span.
                    old = re.search(r'\{#([^}]+)\}', heading.group(2))
                    original = old.group(1) if old else self.heading_id(heading.group(2))
                    anchor = self.anchors.get((path, original))
                    lines[first] = f'[]{{#{anchor}}}' if anchor else ''
            combined.extend(['', f'{marks} {title or path.stem} {{#{self.pages[path]}}}', ''])
            combined.extend(self.blocks(lines, path, depth=depth))
        markdown = self.build / 'combined.md'
        markdown.write_text('\n'.join(combined) + '\n', encoding='utf-8')
        report = self.build / 'warnings.txt'
        report.write_text('\n'.join(self.warnings), encoding='utf-8')
        if self.args.strict and self.warnings:
            raise ValueError(f'{len(self.warnings)} warnings; see {report}')
        output = self.build / self.args.output
        # The book uses pipe tables. Dash-delimited tables can swallow headings and code.
        reader = 'markdown+fenced_divs+markdown_in_html_blocks-yaml_metadata_block-simple_tables-multiline_tables'
        cmd = [
            'pandoc', markdown, '--from=' + reader, '--to=epub3', '--output', output,
            '--syntax-highlighting=none', '--preserve-tabs',
            '--toc', '--toc-depth=3', '--split-level=1', '--metadata-file',
            self.args.metadata.resolve(), '--css', HERE / 'epub.css',
            '--resource-path', self.build, '--lua-filter', HERE / 'remote-images.lua',
        ]
        if self.args.cover.is_file():
            cmd.extend(['--epub-cover-image', self.args.cover.resolve()])
        else:
            print('WARNING: No cover found; building without one.', file=sys.stderr)
        run(cmd)
        if self.args.check:
            run(['epubcheck', output])
        print(f'EPUB: {output}\nWarnings: {report}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path)
    parser.add_argument('--metadata', type=Path, default=HERE / 'metadata.yml')
    parser.add_argument('--cover', type=Path, default=HERE / 'cover.png')
    parser.add_argument('--output', default='The-Zabbix-Book-8.0.epub')
    parser.add_argument('--strict', action='store_true')
    parser.add_argument('--check', action='store_true', help='Run EPUBCheck after conversion')
    args = parser.parse_args()
    if Path(args.output).name != args.output or not args.output.endswith('.epub'):
        parser.error('--output must be an EPUB filename without directories')
    try:
        Builder(args).build_book()
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError, yaml.YAMLError) as exc:
        sys.exit(f'Build failed: {exc}')


if __name__ == '__main__':
    main()
