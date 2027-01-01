#!/usr/bin/env python3
"""Validate catalog.json and cross-check it against the repo's real files.

Run this after EVERY merge that touches catalog.json (a piece add, a
catalog-wide rebase/union-merge resolution, a homepage rewrite) -- it is
cheap, stdlib-only, and exists specifically because a missing closing
brace in one piece's catalog.json entry silently merged its fields into
the NEXT entry and dropped the first piece from the live site without
throwing any error anywhere in the normal pipeline (found directly,
2027-01-01, 'vim-galop' merged into 'off-for-school-galop'; caught only
because a subagent happened to eyeball the file, not because any script
caught it).

Checks performed:
  1. catalog.json parses as valid JSON at all (the exact failure mode
     above raises json.JSONDecodeError OR silently produces a dict with
     fewer keys than expected -- point 2 below catches the silent case).
  2. Every entry has a non-empty, unique `slug`.
  3. Every entry has the required fields a player/homepage card needs
     (title, composer, year, slug) -- a merged/truncated entry is missing
     one of these far more often than it accidentally looks complete.
  4. Every entry's slug has a matching player/<slug>.html file on disk.
  5. Every entry's slug has a matching interpretations/<slug>/ directory
     with at least a provenance.json inside it.
  6. Every player/<slug>.html file for a PUBLISHED piece corresponds to
     a catalog.json entry (catches the reverse problem: a page shipped
     but never wired into the catalog).

Usage:
    python3 ocr/validate_catalog.py [--catalog catalog.json]

Exit code 0 and "OK" on a clean catalog; exit code 1 and a list of
every problem found (not just the first) otherwise. Designed to be
easy to run by hand or wire into a pre-commit/CI step later.
"""
import json
import os
import sys
import argparse

REQUIRED_FIELDS = ("slug", "title", "composer", "year")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", default="catalog.json")
    parser.add_argument("--player-dir", default="player")
    parser.add_argument("--interpretations-dir", default="interpretations")
    args = parser.parse_args()

    problems = []

    # 1. Valid JSON at all.
    try:
        with open(args.catalog, "r", encoding="utf-8") as f:
            raw = f.read()
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"FAIL: {args.catalog} is not valid JSON: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print(f"FAIL: {args.catalog} not found")
        sys.exit(1)

    pieces = data if isinstance(data, list) else data.get("pieces", data)
    if isinstance(pieces, dict):
        entries = list(pieces.values())
    else:
        entries = list(pieces)

    if not entries:
        problems.append("catalog contains zero entries")

    # 2 & 3: slug presence/uniqueness, required fields.
    seen_slugs = {}
    for i, entry in enumerate(entries):
        if not isinstance(entry, dict):
            problems.append(f"entry #{i} is not an object: {entry!r}")
            continue
        slug = entry.get("slug")
        if not slug:
            problems.append(f"entry #{i} (title={entry.get('title')!r}) has no slug")
            continue
        if slug in seen_slugs:
            problems.append(
                f"duplicate slug '{slug}' at entries #{seen_slugs[slug]} and #{i} "
                f"-- almost certainly a merge/brace bug silently combining two pieces"
            )
        seen_slugs[slug] = i
        for field in REQUIRED_FIELDS:
            if not entry.get(field):
                problems.append(f"entry '{slug}' missing required field '{field}'")

    # 4 & 5: cross-check slugs against real files on disk.
    for slug, i in seen_slugs.items():
        player_page = os.path.join(args.player_dir, f"{slug}.html")
        if not os.path.isfile(player_page):
            problems.append(
                f"entry '{slug}' has no matching {player_page} "
                f"(run ocr/generate_piece_pages.py?)"
            )
        interp_dir = os.path.join(args.interpretations_dir, slug)
        if not os.path.isdir(interp_dir):
            problems.append(f"entry '{slug}' has no matching {interp_dir}/ directory")
        else:
            prov = os.path.join(interp_dir, "provenance.json")
            if not os.path.isfile(prov):
                problems.append(f"entry '{slug}' directory has no provenance.json")
            else:
                try:
                    with open(prov, "r", encoding="utf-8") as f:
                        json.load(f)
                except json.JSONDecodeError as e:
                    problems.append(f"entry '{slug}' provenance.json is invalid JSON: {e}")

    # 6. Reverse check: every player/<slug>.html should be in the catalog,
    #    skipping the shared template/index files.
    if os.path.isdir(args.player_dir):
        skip = {"index.html"}
        for fname in os.listdir(args.player_dir):
            if not fname.endswith(".html") or fname in skip:
                continue
            slug = fname[:-5]
            if slug not in seen_slugs:
                problems.append(
                    f"{args.player_dir}/{fname} exists but no catalog.json entry "
                    f"has slug '{slug}' -- page shipped but never wired in"
                )

    if problems:
        print(f"FAIL: {len(problems)} problem(s) found in {args.catalog}:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)

    print(f"OK: {args.catalog} valid, {len(seen_slugs)} pieces, all cross-checks pass")
    sys.exit(0)


if __name__ == "__main__":
    main()
