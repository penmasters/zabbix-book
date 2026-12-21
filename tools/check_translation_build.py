#!/usr/bin/env python3
"""Build a translation branch checkout without publishing it."""

import argparse
from pathlib import Path

from build_versioned_site import build, load_metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("branch", help="translation branch for the current checkout")
    args = parser.parse_args()

    repository = Path(__file__).resolve().parents[1]
    metadata = load_metadata(repository / ".github" / "docs-versions.yml")
    version = next(
        (version for version in metadata["versions"] if version["branch"] == args.branch),
        None,
    )
    if not version or not args.branch.startswith("translation/") or version["language"] == "en":
        parser.error(f"not a declared translation branch: {args.branch}")

    destination = repository / ".build" / "translation-preview" / version["path"]
    build(
        source=repository,
        version=version,
        destination=destination,
        base_url="https://thezabbixbook.com/",
    )
    for path in (destination / "index.html", destination / "search" / "search_index.json"):
        if not path.is_file() or not path.stat().st_size:
            raise SystemExit(f"missing or empty build output: {path}")
    if not (destination / "assets").is_dir():
        raise SystemExit(f"missing build assets: {destination / 'assets'}")


if __name__ == "__main__":
    main()
