#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Weekly AWS SAA-C03 update collector.

Aggregates recent, exam-relevant items from official + community sources into a
dated Markdown digest under ../updates/.  Designed to run on a weekly GitHub
Actions schedule (see .github/workflows/weekly-saa-updates.yml), but also runs
locally:  python automation/fetch_saa_updates.py

Sources (all public / ToS-friendly):
  - AWS What's New RSS         (official service changes)
  - AWS News Blog RSS          (official deep dives)
  - Dev.to #aws (top of week)  (community articles & concerns)
  - Stack Overflow API         ([amazon-web-services] recent questions)
  - Reddit r/AWSCertifications (top of week, RSS - best effort)

We store only TITLES, LINKS and short summaries - never full third-party content
- and never real exam questions (see CONTENT-POLICY.md).
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request

try:
    import feedparser  # type: ignore
except Exception:  # pragma: no cover
    feedparser = None

UA = ("CloudAdhar-SAA-Updates/1.0 "
      "(+https://github.com/cloudadhar/AWS-Zero-to-Hero-SAA-C03)")
TIMEOUT = 20
KEYWORDS = ("saa", "solutions architect", "saa-c03", "certified",
            "certification", "exam", "associate")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPDATES_DIR = os.path.join(ROOT, "updates")


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read()


def _clean(text, limit=220):
    text = re.sub(r"<[^>]+>", " ", text or "")      # strip HTML tags
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    return (text[:limit] + "...") if len(text) > limit else text


def from_rss(url, source, limit=12):
    items = []
    if feedparser is None:
        print("[warn] feedparser not installed; skipping " + source, file=sys.stderr)
        return items
    try:
        feed = feedparser.parse(url, request_headers={"User-Agent": UA})
        for e in feed.entries[:limit]:
            items.append({
                "source": source,
                "title": _clean(getattr(e, "title", ""), 160),
                "url": getattr(e, "link", ""),
                "summary": _clean(getattr(e, "summary", "")),
            })
    except Exception as exc:  # noqa: BLE001
        print("[warn] " + source + ": " + str(exc), file=sys.stderr)
    return items


def from_devto(tag="aws", limit=12):
    url = "https://dev.to/api/articles?" + urllib.parse.urlencode(
        {"tag": tag, "top": 7, "per_page": limit})
    items = []
    try:
        data = json.loads(_get(url))
        for a in data:
            items.append({
                "source": "Dev.to #" + tag,
                "title": _clean(a.get("title", ""), 160),
                "url": a.get("url", ""),
                "summary": _clean(a.get("description", ""))
                or ("%d reactions - %d comments" % (
                    a.get("positive_reactions_count", 0),
                    a.get("comments_count", 0))),
            })
    except Exception as exc:  # noqa: BLE001
        print("[warn] devto: " + str(exc), file=sys.stderr)
    return items


def from_stackoverflow(tag="amazon-web-services", limit=20):
    q = urllib.parse.urlencode({
        "order": "desc", "sort": "week", "tagged": tag,
        "site": "stackoverflow", "pagesize": limit,
    })
    url = "https://api.stackexchange.com/2.3/questions?" + q
    items = []
    try:
        data = json.loads(_get(url))
        for it in data.get("items", []):
            items.append({
                "source": "Stack Overflow",
                "title": _clean(html.unescape(it.get("title", "")), 160),
                "url": it.get("link", ""),
                "summary": "Score %d - %d answers - tags: %s" % (
                    it.get("score", 0), it.get("answer_count", 0),
                    ", ".join(it.get("tags", [])[:5])),
            })
    except Exception as exc:  # noqa: BLE001
        print("[warn] stackoverflow: " + str(exc), file=sys.stderr)
    return items


def build_digest():
    today = dt.date.today()
    iso = today.isocalendar()
    groups = [
        ("AWS What's New (service changes)",
         from_rss("https://aws.amazon.com/about-aws/whats-new/recent/feed/",
                  "AWS What's New", 12)),
        ("AWS News Blog",
         from_rss("https://aws.amazon.com/blogs/aws/feed/", "AWS News Blog", 6)),
        ("Community - Dev.to #aws (top this week)", from_devto()),
        ("Community - Stack Overflow [amazon-web-services]", from_stackoverflow()),
        ("Community - r/AWSCertifications (top this week, best-effort)",
         from_rss("https://www.reddit.com/r/AWSCertifications/top/.rss?t=week",
                  "Reddit r/AWSCertifications", 12)),
    ]
    out = [
        "# Weekly SAA-C03 Update - %s (Week %d)" % (today.strftime("%d %b %Y"), iso[1]),
        "",
        "> Auto-collected by automation/fetch_saa_updates.py. Titles, links and short "
        "summaries only - **no exam dumps, no full third-party content**. Verify "
        "against the [official AWS docs](../docs/reference/AWS-OFFICIAL-RESOURCES.md).",
        "",
    ]
    any_items = False
    for heading, items in groups:
        out.append("## " + heading)
        out.append("")
        if not items:
            out.append("_No items collected this run._")
            out.append("")
            continue
        for it in items:
            any_items = True
            out.append("- **[%s](%s)** - %s  " % (it["title"], it["url"], it["summary"]))
            out.append("  _source: %s_" % it["source"])
        out.append("")
    out += [
        "---", "",
        "### Triage checklist (do this each week)",
        "- [ ] New / renamed AWS service that affects an exam domain?",
        "- [ ] A recurring community confusion to turn into an original practice question?",
        "- [ ] Update the relevant module README.md / PRACTICE-QUESTIONS.md.",
        "",
        "_Understand -> Build -> Practice -> Certify -> Apply_",
    ]
    if not any_items:
        out.insert(3, "_Heads up: every source returned empty - check network / rate "
                      "limits in the Action log._\n")
    return "\n".join(out)


def update_index():
    files = sorted(
        (f for f in os.listdir(UPDATES_DIR)
         if f.endswith(".md") and f != "README.md"),
        reverse=True,
    )
    lines = [
        "# Weekly SAA-C03 Updates", "",
        "Auto-generated weekly digests of **official AWS changes** and **community "
        "questions / concerns** relevant to the SAA-C03 exam. Newest first.", "",
    ]
    if not files:
        lines.append("_No digests yet - the first one lands after the weekly job runs._")
    for f in files:
        lines.append("- [%s](%s)" % (f[:-3], f))
    lines += ["",
              "> How this works: a weekly GitHub Action runs the collector and opens a "
              "Pull Request with the new digest for review. See "
              "`.github/workflows/weekly-saa-updates.yml`.", ""]
    with open(os.path.join(UPDATES_DIR, "README.md"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


def main():
    os.makedirs(UPDATES_DIR, exist_ok=True)
    iso = dt.date.today().isocalendar()
    fname = "%d-W%02d.md" % (iso[0], iso[1])
    path = os.path.join(UPDATES_DIR, fname)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(build_digest() + "\n")
    update_index()
    print("[ok] wrote " + path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
