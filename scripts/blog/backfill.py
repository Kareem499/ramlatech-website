#!/usr/bin/env python3
"""Backfill the Ramlatech blog with AI-written posts dated throughout 2026.

Generates posts from scripts/blog/backfill_topics.json with dates spread
across the year (2 per week, Monday and Thursday). Each post includes
internal links to other blog posts and service pages (Wikipedia style).

Usage:
  python scripts/blog/backfill.py              # generate next 3 posts
  python scripts/blog/backfill.py --batch 5    # generate next 5 posts
  python scripts/blog/backfill.py --dry-run    # show schedule without generating
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import autopublish  # noqa: E402

HERE = Path(__file__).resolve().parent
BACKFILL_FILE = HERE / "backfill_topics.json"
DEFAULT_BATCH = 3


# --------------------------------------------------------------------------- scheduling
def load_config() -> tuple[list[dict], dt.date, list[int]]:
    data = json.loads(BACKFILL_FILE.read_text(encoding="utf-8"))
    start = dt.date.fromisoformat(data["start_date"])
    days = data.get("days_of_week", [0, 3])
    return data["topics"], start, days


def schedule_dates(start: dt.date, days_of_week: list[int], count: int) -> list[dt.date]:
    dates: list[dt.date] = []
    d = start
    while len(dates) < count:
        if d.weekday() in days_of_week:
            dates.append(d)
        d += dt.timedelta(days=1)
    return dates


def title_to_slug(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60].strip("-")


# --------------------------------------------------------------------------- catalog
def full_catalog(topics: list[dict], exclude_title: str = "") -> str:
    """Build a catalog of all posts (existing + planned) for interlinking prompts."""
    # Existing posts on disk
    catalog: dict[str, tuple[str, str]] = {}
    for f in sorted(build.CONTENT_DIR.glob("*.md")):
        meta, _ = build.split_front_matter(f.read_text(encoding="utf-8"))
        title = str(meta.get("title", "")).strip()
        if title:
            slug = re.sub(r"[^a-z0-9-]+", "-", f.stem.lower()).strip("-")
            catalog[title.lower()] = (title, f"/blog/{slug}.html")

    # Planned posts (derive slugs from titles)
    for t in topics:
        key = t["title"].lower()
        if key not in catalog:
            slug = title_to_slug(t["title"])
            catalog[key] = (t["title"], f"/blog/{slug}.html")

    catalog.pop(exclude_title.lower(), None)
    return "\n".join(f"- {t} -> {u}" for t, u in sorted(catalog.values()))


# --------------------------------------------------------------------------- prompt
def build_backfill_prompt(
    topic: dict,
    target_date: dt.date,
    topics: list[dict],
) -> tuple[str, str]:
    brief = autopublish.BRIEF_FILE.read_text(encoding="utf-8")
    comparison = topic.get("type") == "comparison"

    system = (
        "You write articles for the Ramlatech company blog. Follow the brief exactly.\n\n"
        + brief
        + "\n\n## How to deliver\n"
        "When the article is finished, call the submit_article tool exactly once.\n"
        "- body_markdown: 1,000-1,500 words of Markdown. Use ## and ### headings, short paragraphs, lists, "
        "and a Markdown table where a comparison helps. No H1 (the page shows the title). No images, no HTML.\n"
        f"- category: one of {', '.join(autopublish.CATEGORY_LABELS)}.\n"
        "- Internal links: use blog URLs from the catalog AND the Ramlatech service paths from the brief. "
        "Link generously, like Wikipedia."
    )

    lines = [f"Today is {target_date.strftime('%B %-d, %Y')}."]

    if comparison:
        lines.append(
            "This is a COMPARISON post. Before writing, research it with web search: official product and pricing "
            "pages, documentation, and reputable independent sources. Then:\n"
            "- State facts about named companies, products or prices only when your search results support them, "
            "and link the supporting page inline the first time you use it.\n"
            f"- Say these facts are current as of {target_date.strftime('%B %Y')}, and that prices and features change.\n"
            "- Be fair and balanced: explain when each option is the better choice. No disparaging language.\n"
            "- If Ramlatech's own offering is one of the options (e.g. agency vs freelancers), say plainly that we "
            "are a software agency and give the honest case for the alternatives too.\n"
            "- Include a Markdown comparison table.\n"
            f"- List in `sources` at least {autopublish.MIN_SOURCES} pages you actually found in your searches. Do not add a "
            "Sources heading to the body; the page adds it.\n"
            "- External links in the body must be pages from your searches; no other external links."
        )
        lines.append("Use the category Comparisons.")
    else:
        lines.append("Do not use external links. Set `sources` to an empty list.")

    lines.append(f'Write the article with this exact title: "{topic["title"]}".')

    catalog = full_catalog(topics, exclude_title=topic["title"])
    if catalog:
        lines.append(
            "Blog catalog (link to these when their topic comes up naturally):\n" + catalog
        )

    return system, "\n\n".join(lines)


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument(
        "--batch",
        type=int,
        default=int(os.environ.get("BACKFILL_BATCH", DEFAULT_BATCH)),
        help="posts to generate per run (default 3)",
    )
    ap.add_argument(
        "--dry-run", action="store_true", help="show schedule without generating"
    )
    args = ap.parse_args()

    topics, start_date, days_of_week = load_config()
    dates = schedule_dates(start_date, days_of_week, len(topics))

    for i, topic in enumerate(topics):
        topic["_date"] = dates[i]

    existing = {t.lower() for t in autopublish.all_titles()}
    remaining = [(t, t["_date"]) for t in topics if t["title"].lower() not in existing]

    if args.dry_run:
        total = len(topics)
        done = total - len(remaining)
        print(f"Total: {total}  Written: {done}  Remaining: {len(remaining)}")
        for t, d in remaining[:30]:
            kind = "COMP" if t.get("type") == "comparison" else t.get("category", "?")
            print(f"  {d}  [{kind:<16s}]  {t['title']}")
        if len(remaining) > 30:
            print(f"  ... and {len(remaining) - 30} more")
        return 0

    if not remaining:
        print("All backfill topics are published. Nothing to do.")
        return 0

    batch = remaining[: args.batch]
    print(f"Generating {len(batch)} of {len(remaining)} remaining posts...\n")

    written = 0
    for topic, target_date in batch:
        comparison = topic.get("type") == "comparison"
        kind = "comparison" if comparison else "post"
        print(f"--- [{written + 1}/{len(batch)}] {kind}: {topic['title']} (dated {target_date}) ---")

        system, user = build_backfill_prompt(topic, target_date, topics)

        try:
            raw, found = autopublish.generate_with_claude(system, user, comparison)
        except SystemExit as e:
            print(f"  Skipped: {e}")
            continue

        topic_obj = {"title": topic["title"]}
        try:
            slug, text = autopublish.finalize(raw, found, topic_obj, comparison, target_date)
        except SystemExit as e:
            print(f"  Skipped: {e}")
            continue

        # Replace the auto-generated now() date with the target date
        target_dt = dt.datetime.combine(
            target_date, dt.time(6, 0), tzinfo=dt.timezone.utc
        )
        iso = target_dt.isoformat().replace("+00:00", "Z")
        text = re.sub(r"^date: .*$", f"date: '{iso}'", text, count=1, flags=re.M)
        text = text.replace("generated: true", "generated: true\nbackfill: true", 1)

        build.CONTENT_DIR.mkdir(parents=True, exist_ok=True)
        (build.CONTENT_DIR / f"{slug}.md").write_text(text, encoding="utf-8")
        existing.add(topic["title"].lower())
        written += 1
        print(f"  Wrote: content/blog/{slug}.md\n")

    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
            fh.write(f"written={written}\n")

    new_remaining = len(remaining) - written
    print(f"Done. Wrote {written} posts. {new_remaining} remaining.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
