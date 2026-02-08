#!/usr/bin/env python3
"""Lookup OWASP ASVS 5.0 requirements by keyword, chapter, and level."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

DATA_FILENAME = "OWASP_Application_Security_Verification_Standard_5.0.0_en.flat.json"
BUNDLED_DATA = (
    Path(__file__).resolve().parent.parent / "references" / DATA_FILENAME
)


def discover_data_path() -> Path | None:
    rel_candidates = [
        Path("5.0/docs_en") / DATA_FILENAME,
        Path("docs_en") / DATA_FILENAME,
        Path("ASVS/5.0/docs_en") / DATA_FILENAME,
    ]

    cwd = Path.cwd()
    for base in [cwd, *cwd.parents]:
        for rel in rel_candidates:
            candidate = base / rel
            if candidate.is_file():
                return candidate

    return None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "query",
        nargs="*",
        help="Keyword(s) to match against requirement description and IDs.",
    )
    parser.add_argument(
        "--chapter",
        action="append",
        help="Filter chapter ID(s), e.g., V6 or V10. Repeatable.",
    )
    parser.add_argument(
        "--level",
        choices=["1", "2", "3"],
        help="Filter ASVS level (L1/L2/L3 represented as 1/2/3).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="Maximum results to print (default: 20).",
    )
    parser.add_argument(
        "--data",
        type=Path,
        help="Path to ASVS 5.0 flat JSON file (overrides defaults).",
    )
    parser.add_argument(
        "--show-path",
        action="store_true",
        help="Print the resolved data path before results.",
    )
    return parser.parse_args()


def load_requirements(path: Path) -> list[dict]:
    payload = json.loads(path.read_text())
    requirements = payload.get("requirements")
    if not isinstance(requirements, list):
        raise ValueError("Invalid ASVS flat JSON: missing 'requirements' list.")
    return requirements


def resolve_data_path(cli_path: Path | None) -> Path:
    if cli_path:
        path = cli_path.expanduser()
        if not path.is_file():
            raise FileNotFoundError(f"--data file does not exist: {path}")
        return path

    env_path = os.getenv("ASVS5_FLAT_JSON")
    if env_path:
        path = Path(env_path).expanduser()
        if not path.is_file():
            raise FileNotFoundError(f"ASVS5_FLAT_JSON file does not exist: {path}")
        return path

    if BUNDLED_DATA.is_file():
        return BUNDLED_DATA

    discovered = discover_data_path()
    if discovered:
        return discovered

    raise FileNotFoundError(
        "Unable to find ASVS 5.0 flat JSON. Pass --data <path>, set "
        "ASVS5_FLAT_JSON, or bundle: "
        f"{DATA_FILENAME}"
    )


def main() -> int:
    args = parse_args()
    try:
        data_path = resolve_data_path(args.data)
        requirements = load_requirements(data_path)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.show_path:
        print(f"Data: {data_path}")

    terms = [t.lower() for t in args.query]
    allowed_chapters = {c.upper() for c in (args.chapter or [])}

    results = []
    for req in requirements:
        if allowed_chapters and req["chapter_id"].upper() not in allowed_chapters:
            continue
        if args.level and req["L"] != args.level:
            continue

        haystack = " ".join(
            [
                req["req_id"],
                req["chapter_id"],
                req["chapter_name"],
                req["section_id"],
                req["section_name"],
                req["req_description"],
            ]
        ).lower()

        if terms and not all(term in haystack for term in terms):
            continue

        results.append(req)

    results.sort(key=lambda r: r["req_id"])

    for req in results[: max(args.limit, 0)]:
        print(
            f"{req['req_id']} | L{req['L']} | {req['chapter_id']} {req['chapter_name']} | "
            f"{req['section_id']} {req['section_name']}"
        )
        print(f"  {req['req_description']}")

    if not results:
        print("No matches found.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
