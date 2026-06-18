#!/usr/bin/env python3
"""Build a compact searchable index from Cocos Creator TypeDoc search.json."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urljoin
from urllib.request import Request, urlopen


DEFAULT_VERSION = "3.0"
DEFAULT_LOCALE = "zh"


def skill_root() -> Path:
    return Path(__file__).resolve().parents[1]


def default_base_url(version: str, locale: str) -> str:
    return f"https://docs.cocos.com/creator/{version}/api/{locale}/"


def read_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def download_json(url: str, timeout: int) -> dict[str, Any]:
    request = Request(url, headers={"User-Agent": "codex-cocos-creator-api-skill/1.0"})
    with urlopen(request, timeout=timeout) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return json.loads(response.read().decode(charset))


def row_flags(classes: str) -> list[str]:
    flag_map = {
        "tsd-is-private": "private",
        "tsd-is-protected": "protected",
        "tsd-is-static": "static",
        "tsd-is-inherited": "inherited",
        "tsd-is-not-exported": "not-exported",
        "tsd-is-abstract": "abstract",
        "tsd-is-overwrite": "overwrite",
        "tsd-has-type-parameter": "has-type-parameter",
    }
    return [label for token, label in flag_map.items() if token in classes]


def normalize_rows(data: dict[str, Any], base_url: str) -> list[dict[str, Any]]:
    kinds = {str(key): value for key, value in data.get("kinds", {}).items()}
    output: list[dict[str, Any]] = []
    for row in data.get("rows", []):
        classes = row.get("classes", "")
        item = {
            "id": row.get("id"),
            "kind": kinds.get(str(row.get("kind")), str(row.get("kind"))),
            "name": row.get("name", ""),
            "parent": row.get("parent", ""),
            "url": urljoin(base_url, row.get("url", "")),
        }
        flags = row_flags(classes)
        if flags:
            item["flags"] = flags
        output.append(item)
    return output


def write_jsonl(rows: list[dict[str, Any]], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")))
            handle.write("\n")


def write_sources(
    path: Path,
    *,
    base_url: str,
    search_url: str,
    rows: list[dict[str, Any]],
    version: str,
    locale: str,
) -> None:
    counts = Counter(row["kind"] for row in rows)
    public_rows = [row for row in rows if "private" not in row.get("flags", [])]
    modules = [row for row in rows if row["kind"] == "Module"]
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    lines = [
        "# API Sources",
        "",
        f"- Product: Cocos Creator",
        f"- Version: {version}",
        f"- Locale: {locale}",
        f"- Official API root: {base_url}",
        f"- TypeDoc search index: {search_url}",
        f"- Generated at: {generated_at}",
    ]
    lines.extend(
        [
            "",
            "## Index Counts",
            "",
            f"- Total rows: {len(rows)}",
            f"- Non-private rows: {len(public_rows)}",
        ]
    )
    for kind, count in counts.most_common():
        lines.append(f"- {kind}: {count}")

    lines.extend(["", "## Modules", ""])
    for row in modules:
        lines.append(f"- `{row['name']}`: {row['url']}")

    lines.extend(
        [
            "",
            "## Maintenance",
            "",
            "Regenerate this file and `api-index.jsonl` with:",
            "",
            "```bash",
            "python scripts/update_api_index.py --version 3.0 --locale zh",
            "```",
            "",
            "Use `rg` on `api-index.jsonl` for symbol lookup instead of loading the whole file into context.",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default=DEFAULT_VERSION)
    parser.add_argument("--locale", default=DEFAULT_LOCALE)
    parser.add_argument("--base-url")
    parser.add_argument("--search-json", type=Path, help="Use a local TypeDoc search.json file.")
    parser.add_argument("--output-dir", type=Path, default=skill_root() / "references")
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()

    base_url = args.base_url or default_base_url(args.version, args.locale)
    if not base_url.endswith("/"):
        base_url += "/"
    search_url = urljoin(base_url, "assets/js/search.json")

    if args.search_json:
        data = read_json(args.search_json)
    else:
        data = download_json(search_url, args.timeout)

    rows = normalize_rows(data, base_url)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    index_path = args.output_dir / "api-index.jsonl"
    sources_path = args.output_dir / "api-sources.md"
    write_jsonl(rows, index_path)
    write_sources(
        sources_path,
        base_url=base_url,
        search_url=search_url,
        rows=rows,
        version=args.version,
        locale=args.locale,
    )
    print(f"Wrote {len(rows)} rows to {index_path}")
    print(f"Wrote source summary to {sources_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
