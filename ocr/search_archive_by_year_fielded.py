#!/usr/bin/env python3
"""Exhaustively fetch archive.org sheet-music hits for a year via a FIELDED
query, to get around the `<year> sheet music` full-text-search plateau.

Why this exists: `ocr/search_archive_by_year.py`'s `<year> sheet music`
full-text query (via scrape.php) was confirmed (2027-01-01) to plateau hard
after 1892 -- querying that exact phrase for EVERY year from 1893 through at
least 1915 returns an IDENTICAL ~160-192-item pool dominated by 1896-dated
items (confirmed via each item's actual `year` field, not just title text).
This is a genuine limitation of that query style, not rate-limiting: once
the literal year digit stops meaningfully narrowing a broad, loosely-ranked
phrase match, archive.org's relevance ranking just keeps returning the same
generic "sheet music" match set regardless of which year you typed.

The fix used here: switch to a FIELDED query --
    year:<YYYY> AND collection:(loc-american-sheet-mus OR
                                  loc-historic-sheet-mus OR
                                  hessel-digital-library)

Pagination note (the OPPOSITE lesson from search_archive_by_year.py): for
this fielded query, `scrape.php` is actually the UNRELIABLE endpoint -- its
own `total`/item count was observed to vary call-to-call for the identical
query and identical first page (one run: total=137; a later identical run:
200 items with no cursor at all), for reasons that were not pinned down.
`advancedsearch.php`, by contrast, is reliable HERE because this query's
`numFound` tops out in the low thousands (worst observed: 1441 for 1910)
-- comfortably under a single `rows=<big number>` request, so there is no
`start`/`page` pagination to go wrong (that was the documented failure mode
for the OLD `<year> sheet music` broad phrase query, which had much larger
result pools). This script fetches ONE advancedsearch.php page with
`rows=5000` (`numFound` observed so far tops out at 1441) and verifies the
returned doc count matches `numFound` before trusting it; if a future year
ever exceeds 5000, this script raises loudly rather than silently
truncating -- don't quietly raise the rows cap without re-verifying
whether pagination instability reappears at that scale. This query
genuinely differs per year:
spot-checked via `rows=0` numFound before building this script --
    1893: 337   1894: 311   1900: 746   1910: 1441   1920: 812   1928: 125
-- real, distinct, year-specific counts, not a frozen plateau. Note the
`collection:` filter is a soft hint, not a hard partition: archive.org
items can legitimately belong to additional collections beyond the
catalog's "primary" one (e.g. a `loc-brady-handy-...` identified item was
observed in results purely because its metadata also lists
`hessel-digital-library` as a secondary collection) -- this is fine and
expected, not a query bug; the item-level filter below still screens for
relevant titles regardless of which of the three collections matched.

Usage:
    python3 ocr/search_archive_by_year_fielded.py 1893 1894 --out /tmp/sweep
Writes one JSON file per year (e.g. /tmp/sweep/1893.json) with:
    {"year": 1893, "num_found": 337, "filtered": [ {...docs...} ]}
and prints a one-line summary per year to stdout.

Same instrumental-genre title pre-filter as search_archive_by_year.py
(title must contain a genre word and must NOT contain an obvious
vocal/song disqualifier) -- this still lets plenty of false positives
through deliberately; manual verification (open the scan, confirm piano
solo, confirm a pre-1929 printed copyright notice, check for existing
recordings) is still required before promoting anything.
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

GENRE_WORDS = (
    r"march|galop|polka|waltz|schottische|quickstep|mazurka|mazourka|"
    r"two.?step|reel|gavotte|minuet|menuett|caprice|sonatina|overture|"
    r"polonaise"
)
VOCAL_DISQUALIFIERS = (
    r"song|ballad|hymn|words by|sung|vocal|anthem|carol|duet|chorus|"
    r"quartette?\b"
)

import re

GENRE_RE = re.compile(r"\b(" + GENRE_WORDS + r")\b", re.I)
VOCAL_RE = re.compile(r"\b(" + VOCAL_DISQUALIFIERS + r")\b", re.I)

ROWS_PER_PAGE = 200
USER_AGENT = "forgotten-staves-research-script/1.0 (+https://github.com/lewismoten/forgotten-staves)"

DEFAULT_COLLECTIONS = (
    "loc-american-sheet-mus",
    "loc-historic-sheet-mus",
    "hessel-digital-library",
)


def _fetch_json(url, retries=3, backoff=5.0):
    """GET a URL and parse JSON, retrying on transient network errors and
    HTTP 429 (archive.org rate-limits aggressively). Raises on the last
    attempt's failure."""
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read())
        except (urllib.error.URLError, TimeoutError, ConnectionError) as err:
            last_err = err
            if attempt < retries - 1:
                time.sleep(backoff * (attempt + 1))
    raise last_err


MAX_ROWS = 5000


def fetch_year(year, collections=DEFAULT_COLLECTIONS, sleep_between=1.0):
    """Fetch every result for a fielded year:<YYYY> AND collection:(...)
    query via a SINGLE large advancedsearch.php request (see module
    docstring for why scrape.php's cursor pagination is the wrong tool for
    THIS query, unlike the old broad-phrase query in
    search_archive_by_year.py). Raises RuntimeError if numFound exceeds
    MAX_ROWS (would need real pagination, not yet implemented here) or if
    the returned doc count doesn't match numFound (partial/unreliable
    response -- caller should retry)."""
    coll_clause = " OR ".join(collections)
    query = f"year:{year} AND collection:({coll_clause})"
    params = {
        "q": query,
        "output": "json",
        "rows": MAX_ROWS,
    }
    url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(params)
    # fl[] needs repeated keys, urlencode can't do that with a plain dict
    url += "&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year"
    data = _fetch_json(url)
    resp = data.get("response", {})
    num_found = resp.get("numFound", 0)
    docs = resp.get("docs", [])
    if num_found > MAX_ROWS:
        raise RuntimeError(
            f"year {year}: numFound={num_found} exceeds MAX_ROWS={MAX_ROWS} -- "
            "need real start/page pagination for this year (re-verify "
            "advancedsearch.php's start param actually advances for this "
            "fielded query before trusting it; it was unreliable for the "
            "OLD broad phrase query)."
        )
    if len(docs) != num_found:
        raise RuntimeError(
            f"year {year}: advancedsearch.php returned {len(docs)} docs but "
            f"numFound={num_found} -- partial/unreliable response, retry."
        )
    time.sleep(sleep_between)  # be polite to archive.org's API
    seen = {doc["identifier"]: doc for doc in docs}
    return num_found, list(seen.values())


def filter_docs(docs):
    out = []
    for doc in docs:
        title = doc.get("title", "")
        if GENRE_RE.search(title) and not VOCAL_RE.search(title):
            out.append(doc)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("years", nargs="+", type=int)
    p.add_argument("--out", default="sweep-output")
    p.add_argument(
        "--collections",
        nargs="+",
        default=list(DEFAULT_COLLECTIONS),
        help="archive.org collection identifiers to OR together in the fielded query",
    )
    p.add_argument(
        "--sleep", type=float, default=1.0, help="seconds between paginated requests"
    )
    opt = p.parse_args()

    out_dir = Path(opt.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    for year in opt.years:
        num_found, docs = fetch_year(year, collections=opt.collections, sleep_between=opt.sleep)
        filtered = filter_docs(docs)
        result = {"year": year, "num_found": num_found, "filtered": filtered}
        out_path = out_dir / f"{year}.json"
        out_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(
            f"{year}: {num_found} raw hits, fetched {len(docs)} unique, "
            f"{len(filtered)} pass the instrumental-genre filter -> {out_path}"
        )
        if len(docs) < num_found:
            print(
                f"  WARNING: only fetched {len(docs)} unique of numFound={num_found} -- "
                "pagination did not complete, re-run this year.",
                file=sys.stderr,
            )


if __name__ == "__main__":
    main()
