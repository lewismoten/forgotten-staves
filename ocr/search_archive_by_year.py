#!/usr/bin/env python3
"""Exhaustively fetch and pre-filter archive.org's `<year> sheet music` hits.

Why this exists: Lewis caught a real gap (2027-01-01) -- the 1889/1890
sweep's own summary claimed "fully swept" but archive.org's
advancedsearch.php API confirms numFound=549 (1889) and 581 (1890) raw
hits, while the actual work only opened roughly 15-20 items per year.
Browsing archive.org's search UI by hand (even with its infinite scroll)
or making a handful of ad-hoc API calls without real pagination will
silently miss the large majority of a year's results -- this script
exists so that never happens again: it pages through EVERY result for a
given year via `start`/`rows`, not just the first page, and applies a
cheap, honest title-keyword pre-filter before any agent spends time
vision-inspecting scans. The filter is deliberately narrow and printed
alongside each year's full raw count, so it's always visible exactly how
much was filtered out and why -- this script does NOT replace the
required manual verification (opening the scan, confirming piano-solo
instrumentation, confirming a pre-1929 printed copyright notice, checking
for existing recordings); it only narrows an otherwise-unmanageable raw
pool (500+ hits/year) down to the items actually worth that manual check.

Usage:
    python3 ocr/search_archive_by_year.py 1891 1892 1893 --out /tmp/sweep
Writes one JSON file per year (e.g. /tmp/sweep/1893.json) with:
    {"year": 1893, "num_found": 555, "filtered": [ {...docs...} ]}
and prints a one-line summary per year to stdout.

The filter: title must contain an instrumental-genre word (march, galop,
polka, waltz, schottische, quickstep, mazurka/mazourka, two-step, reel,
gavotte, minuet/menuett, caprice, sonatina, overture, polonaise) AND must
NOT contain an obvious vocal/song disqualifier (song, ballad, hymn, words
by, sung, vocal, duet, trio for voices, anthem, carol). This still lets
plenty of false positives through deliberately (e.g. a piano arrangement
of a vocal tune still needs the same caution-case check already
established in search-log.csv for Clicquot Galop/Target Galop-style
items) -- it only removes the bulk of the obviously-irrelevant noise
(the raw query is a loose OR/AND of the words "1893", "sheet", "music"
appearing anywhere in full-text search, which pulls in unrelated books,
library bibliographies, and plain vocal sheet music by the thousand).
"""
import argparse
import json
import sys
import time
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


def _fetch_json(url, retries=3, backoff=5.0):
    """GET a URL and parse JSON, retrying on transient network errors and
    HTTP 429 (archive.org rate-limits aggressively -- seen directly while
    testing this script). Raises on the last attempt's failure."""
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


def fetch_year(year, sleep_between=1.0):
    """Exhaustively fetch every result for `<year> sheet music` using
    archive.org's scrape.php API (cursor-based pagination), not
    advancedsearch.php.

    FOUND THE HARD WAY (2027-01-01), in order:
    1. advancedsearch.php's `start` parameter is silently IGNORED for
       this query -- start=0/200/400 all returned the identical first
       200 identifiers in the identical order, no error, no warning.
    2. Switching to advancedsearch.php's `page` parameter DID advance,
       but pages still overlapped significantly (a live, re-ranking
       index, not a frozen snapshot) -- walking every page only ever
       recovered ~87% of `numFound` (483 of 555 for 1893) before pages
       stopped returning anything new.
    3. scrape.php (https://archive.org/services/search/v1/scrape) is
       archive.org's own purpose-built bulk-export endpoint: it returns
       an opaque `cursor` string with each response that you pass back
       on the next request, and is documented/designed for exactly this
       "walk every single result" use case rather than relevance-ranked
       human browsing. Use THIS, not advancedsearch.php, for an
       exhaustive year sweep. Note scrape.php's own `total` field was
       observed to change BETWEEN pages of the same query (its first
       response is the one to trust; later pages can report a smaller
       number, seemingly as the cursor nears exhaustion) -- this function
       only keeps the first `total` it sees for that reason."""
    query = f"{year} sheet music"
    seen = {}
    cursor = None
    total = None
    while True:
        params = {
            "q": query,
            "fields": "identifier,title,year",
            "count": ROWS_PER_PAGE,
        }
        if cursor:
            params["cursor"] = cursor
        url = "https://archive.org/services/search/v1/scrape?" + urllib.parse.urlencode(
            params
        )
        data = _fetch_json(url)
        if total is None:
            total = data.get("total")
        items = data.get("items", [])
        for doc in items:
            seen[doc["identifier"]] = doc
        cursor = data.get("cursor")
        if not items or not cursor:
            break
        time.sleep(sleep_between)  # be polite to archive.org's API
    return total, list(seen.values())


def filter_docs(docs):
    out = []
    for doc in docs:
        title = doc.get("title", "")
        if GENRE_RE.search(title) and not VOCAL_RE.search(title):
            out.append(doc)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("years", nargs="+", type=int)
    p.add_argument("--out", default="sweep-output")
    p.add_argument(
        "--sleep", type=float, default=1.0, help="seconds between paginated requests"
    )
    opt = p.parse_args()

    out_dir = Path(opt.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    for year in opt.years:
        num_found, docs = fetch_year(year, sleep_between=opt.sleep)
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
