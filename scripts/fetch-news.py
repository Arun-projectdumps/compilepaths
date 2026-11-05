#!/usr/bin/env python3
"""Fill the news strip from the RSS and Atom feeds in scripts/news-feeds.json.

Keeps only what the feed itself publishes about each story: headline, its own short summary,
source, date and link, plus the shelf the feed is tagged with. Never the article text.
Picks the newest stories from the last DAYS days, at most one per feed and PER_SHELF per shelf,
so one busy source can't fill the strip. If too few stories come back (feeds down, network
trouble), the old file is left as it is, so the strip is never emptied.

Usage:  python3 scripts/fetch-news.py design/design-mocks/mark-2/news.js
        python3 scripts/fetch-news.py --check     (lists every feed and its newest story)
"""
import email.utils
import html
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
FEEDS = json.load(open(os.path.join(HERE, "news-feeds.json")))["feeds"]
COUNT, MIN_COUNT, PER_SHELF, DAYS = 10, 5, 2, 14
SUMMARY_MAX = 220
# adverts, roundups and subscriber-only stories (LWN marks those "[$]") are left out
SKIP = re.compile(r"^\[\$\]|^security updates for|\b(webinar|sponsored|giveaway|deals?\b|discount|this week in|weekly (roundup|recap)|threatsday|in review|wrap-up)", re.I)
ATOM = "{http://www.w3.org/2005/Atom}"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "CompilePaths news strip (+https://github.com/Arun-projectdumps/compilepaths)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def text(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def when(s):
    if not s:
        return None
    try:
        d = email.utils.parsedate_to_datetime(s)                      # RSS: "Tue, 04 Nov 2026 10:00:00 GMT"
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(s.strip().replace("Z", "+00:00"))  # Atom: "2026-11-04T10:00:00Z"
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def plain(s):
    """Feed summaries are often HTML: strip tags, then keep whole sentences up to SUMMARY_MAX."""
    s = html.unescape(re.sub(r"<[^>]+>", " ", html.unescape(s or "")))
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s*(The post .* appeared first on .*|Continue reading.*|Read more.*|\[(…|\.\.\.)\])$", "", s)
    if len(s) <= SUMMARY_MAX:
        return s
    out = ""
    for sentence in re.split(r"(?<=[.!?])\s+", s):
        if len(out) + len(sentence) + 1 > SUMMARY_MAX:
            break
        out = (out + " " + sentence).strip()
    return out or s[:SUMMARY_MAX].rsplit(" ", 1)[0] + "…"


def stories(feed):
    root = ET.fromstring(fetch(feed["url"]))
    items = []
    for it in root.iter("item"):                                         # RSS
        items.append((text(it.find("title")), text(it.find("link")), when(text(it.find("pubDate"))),
                      text(it.find("description"))))
    for it in root.iter(ATOM + "entry"):                                 # Atom
        link = next((l.get("href") for l in it.findall(ATOM + "link") if l.get("rel", "alternate") == "alternate"), "")
        items.append((text(it.find(ATOM + "title")), link,
                      when(text(it.find(ATOM + "published")) or text(it.find(ATOM + "updated"))),
                      text(it.find(ATOM + "summary")) or text(it.find(ATOM + "content"))))
    return [{"title": html.unescape(re.sub(r"\s+", " ", t)), "url": u, "when": d, "summary": plain(s),
             "source": feed["source"], "shelf": feed["shelf"]}
            for t, u, d, s in items if t and u.startswith("https://") and d and not SKIP.search(t)]


def safe(feed):
    try:
        return feed, stories(feed), None
    except Exception as e:                                               # one broken feed never stops the rest
        return feed, [], str(e)[:80]


with ThreadPoolExecutor(6) as ex:
    results = list(ex.map(safe, FEEDS))

if sys.argv[1:] == ["--check"]:
    for feed, items, err in results:
        newest = max(items, key=lambda s: s["when"]) if items else None
        print(f"{feed['source'][:22]:22} {len(items):3} stories  " +
              (f"newest {newest['when']:%d %b}: {newest['title'][:60]}" if newest else f"FAILED {err or 'no stories'}"))
    sys.exit()

out_path = sys.argv[1]
now = datetime.now(timezone.utc)
newest = [max(items, key=lambda s: s["when"]) for _, items, _ in results if items]   # one per feed
fresh = sorted((s for s in newest if now - timedelta(days=DAYS) <= s["when"] <= now + timedelta(days=1)),
               key=lambda s: s["when"], reverse=True)
picked, per_shelf = [], {}
for round_ in range(PER_SHELF):           # newest story of each shelf first, then a second one, so many shelves show
    for s in fresh:
        if s not in picked and per_shelf.get(s["shelf"], 0) == round_ and len(picked) < COUNT:
            picked.append(s)
            per_shelf[s["shelf"]] = round_ + 1
picked.sort(key=lambda s: s["when"], reverse=True)
failed = [f["source"] for f, items, _ in results if not items]
if len(picked) < MIN_COUNT:
    sys.exit(f"only {len(picked)} fresh stories (feeds that failed: {', '.join(failed) or 'none'}); keeping the old {out_path}")

news = [{k: v for k, v in [("source", s["source"]), ("date", f"{s['when'].day} {s['when']:%b}"), ("shelf", s["shelf"]),
                            ("url", s["url"]), ("summary", s["summary"]), ("title", s["title"])] if v}   # no empty summary
        for s in picked]
with open(out_path, "w") as f:
    f.write("/* Generated by scripts/fetch-news.py from the feeds in scripts/news-feeds.json, refreshed daily by\n"
            "   .github/workflows/news.yml. Do not edit: change the feed list instead. Each story keeps only its\n"
            "   headline, the feed's own short summary, source, date, link and the shelf the feed is tagged with. */\n")
    f.write("window.COMPILEPATHS_NEWS = ")
    json.dump(news, f, ensure_ascii=False, indent=1)
    f.write(";\n")
print(f"wrote {out_path}: {len(news)} stories" + (f"; feeds that failed: {', '.join(failed)}" if failed else ""))
