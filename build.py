#!/usr/bin/env python3
"""Build index.html from template.html and the files in content/.

    python build.py

Edit content, not index.html. index.html is generated and gets overwritten
every time this runs.

Everything lives in content/, told apart by extension:

  content/YYYY-MM-DD.md     a journal entry for that date
                            headings may carry flags: "## Title {diagram}"
                            screenshots: "![caption](assets/screenshots/x.png)"
                            code: fenced with ``` , optionally ```sql
  content/YYYY-MM-DD.json   a week of hours, named for that week's MONDAY
  content/assignments.json  the assignments tracker
  template.html             the page itself: layout, styling, logic
"""

import datetime as dt
import json
import pathlib
import re
import sys
from email.utils import format_datetime
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).parent
FIRST_MONDAY = dt.date(2026, 8, 31)
WEEK_COUNT = 16
TARGET_HOURS = 15      # weekly requirement for the course

# The 15-hour target covers the coursework and job search side of the semester.
# Hours worked on the placement itself are logged but do not count toward it.
UNCOUNTED_TAGS = {"Onsite"}

DAY_ORDER = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3,
             "Friday": 4, "Saturday": 5, "Sunday": 6}

SITE = "https://cunymeganlubin.github.io/internship-notebook/"
FEED_TITLE = "Internship Notebook"
FEED_DESC = "A journal and time log for a data center operations internship, fall 2026."


def fmt_hours(h):
    """2.5 -> 2:30, for notes that sit next to H:MM totals."""
    total = int(round(h * 60))
    return f"{total // 60}:{total % 60:02d}"


def mins(duration):
    """"2:30" -> 150."""
    h, m = duration.split(":")
    return int(h) * 60 + int(m)


def target_hours(week):
    """Hours that count toward the weekly target: everything except the placement."""
    total = sum(mins(e["dur"]) for d in week["days"] for e in d["entries"]
                if not (set(e.get("tags", [])) & UNCOUNTED_TAGS))
    return total / 60


def updated_stamp():
    """When this build ran, in New York time, e.g. "sep 16, 2026 \u00b7 7:42 pm et".

    The GitHub Action builds on every push, so this is when the site last changed."""
    try:
        from zoneinfo import ZoneInfo
        now, zone = dt.datetime.now(ZoneInfo("America/New_York")), "et"
    except Exception:                       # no timezone data: fall back to UTC
        now, zone = dt.datetime.now(dt.timezone.utc), "utc"
    hour = now.hour % 12 or 12
    return (f"{now.strftime('%b')} {now.day}, {now.year} \u00b7 "
            f"{hour}:{now.minute:02d} {'am' if now.hour < 12 else 'pm'} {zone}").lower()


def js(value):
    """JSON is valid JavaScript, so this is all the escaping we need."""
    return json.dumps(value, ensure_ascii=False)


def parse_sections(body, name):
    """## headings, each holding paragraphs, bullets, code blocks and images."""
    sections, current = [], None

    def add(kind, **kw):
        """Blocks keep paragraphs, lists and images in the order they were written."""
        blocks = current["blocks"]
        base = {"isPara": False, "isList": False, "isShot": False, "isCode": False}
        if kind == "list" and blocks and blocks[-1]["isList"]:
            blocks[-1]["items"].append(kw["item"])            # continue the run
        elif kind == "list":
            blocks.append({**base, "isList": True, "items": [kw["item"]]})
        elif kind == "para":
            blocks.append({**base, "isPara": True, "text": kw["text"]})
        elif kind == "code":
            blocks.append({**base, "isCode": True,
                           "code": kw["code"], "lang": kw["lang"] or "code"})
        else:
            blocks.append({**base, "isShot": True,
                           "src": kw["src"], "caption": kw["caption"]})

    fence, buf, lang = False, [], ""
    for line in body.splitlines():
        line = line.rstrip()

        if line.startswith("```"):
            if fence:
                add("code", code="\n".join(buf), lang=lang)
                fence, buf, lang = False, [], ""
            else:
                if current is None:
                    raise SystemExit(f"{name}: code block before any '## Section'")
                fence, lang = True, line[3:].strip()
            continue
        if fence:
            buf.append(line)
            continue

        if line.startswith("## "):
            title = line[3:].strip()
            flags = set()
            if m := re.search(r"\{([\w,\s]+)\}$", title):
                flags = {f.strip() for f in m.group(1).split(",")}
                title = title[:m.start()].strip()
            current = {"title": title, "blocks": []}
            for f in flags:
                current[f] = True
            sections.append(current)
        elif line.startswith("![") and current:
            m = re.match(r"!\[(.*?)\]\((.*?)\)", line)
            if not m:
                raise SystemExit(f"{name}: malformed image line: {line}")
            add("shot", src=m.group(2).strip(), caption=m.group(1).strip())
        elif line.startswith("- ") and current:
            add("list", item=line[2:].strip())
        elif line.strip() and current:
            add("para", text=line.strip())

    if fence:
        raise SystemExit(f"{name}: a ``` code block was never closed")

    if not sections:
        raise SystemExit(f"{name}: no '## Section' headings found")

    return sections


def read_post(path):
    """Parse `--- key: value ---` front matter, then ## sections of paras and bullets."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise SystemExit(f"{path.name}: missing the --- front matter block at the top")
    _, fm, body = text.split("---", 2)

    meta = {}
    for line in fm.strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    for required in ("week", "anchor", "hours"):
        if required not in meta:
            raise SystemExit(f"{path.name}: front matter is missing '{required}'")
    # the displayed date is derived from the filename, so it is always right
    meta["range"] = dt.date.fromisoformat(path.stem).strftime("%A, %B %-d, %Y")

    sections = parse_sections(body, path.name)

    return {"week": meta["week"], "anchor": meta["anchor"], "range": meta["range"],
            "hours": meta["hours"], "sections": sections}, path.stem


def read_work():
    """content/work.md holds the work log. No front matter; just ## sections."""
    path = ROOT / "content" / "work.md"
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):                 # tolerate front matter, ignore it
        text = text.split("---", 2)[2]
    sections = parse_sections(text, path.name)
    # a section may open with a "date | site | shift" line, shown as badges
    for sec in sections:
        sec["meta"], sec["hasMeta"] = [], False
        blocks = sec["blocks"]
        sec["anchor"] = "work-" + re.sub(r"[^a-z0-9]+", "-", sec["title"].lower()).strip("-")
        if blocks and blocks[0]["isPara"] and "|" in blocks[0]["text"]:
            sec["meta"] = [f.strip() for f in blocks.pop(0)["text"].split("|") if f.strip()]
            sec["hasMeta"] = True
    sections.reverse()                         # newest day first
    for i, sec in enumerate(sections):
        sec["open"] = i == 0                   # only the newest starts open
    return sections


def collect_posts():
    posts = []
    for path in sorted((ROOT / "content").glob("20*.md"), reverse=True):
        post, stem = read_post(path)
        posts.append((dt.date.fromisoformat(stem), post))
    return posts


def build_months(posts):
    """The all-entries index, grouped by month, newest first."""
    months = []
    for date, p in posts:
        name = date.strftime("%B %Y").lower()
        if not months or months[-1]["name"] != name:
            months.append({"name": name, "items": []})
        months[-1]["items"].append({
            "week": p["week"], "anchor": p["anchor"],
            "teaser": p["sections"][0]["title"], "hours": p["hours"],
        })
    out = []
    for m in months:
        items = ", ".join(
            "mk({}, {}, {}, {})".format(js(i["week"]), js(i["anchor"]),
                                        js(i["teaser"]), js(i["hours"]))
            for i in m["items"])
        out.append("{{ name: {}, items: [{}] }}".format(js(m["name"]), items))
    return "[" + ", ".join(out) + "]"


def collect_weeks():
    weeks, hours, counted = {}, {}, {}
    for path in sorted((ROOT / "content").glob("20*.json")):
        monday = dt.date.fromisoformat(path.stem)
        idx = (monday - FIRST_MONDAY).days // 7
        if not 0 <= idx < WEEK_COUNT:
            raise SystemExit(f"{path.name}: {monday} is outside the semester")
        if monday.weekday() != 0:
            raise SystemExit(f"{path.name}: {monday} is a "
                             f"{monday.strftime('%A')}, not a Monday")
        weeks[idx] = json.loads(path.read_text(encoding="utf-8"))
        # days render in week order however they were written into the file
        weeks[idx]["days"].sort(key=lambda d: DAY_ORDER.get(d["name"], 9))
        # an entry may name a sprite to sit under its project name
        for day in weeks[idx]["days"]:
            for entry in day["entries"]:
                entry["sprite"] = entry.get("sprite", "")
                entry["hasSprite"] = bool(entry["sprite"])
        hours[idx] = weeks[idx]["hours"]
        weeks[idx]["targetHours"] = target_hours(weeks[idx])
        counted[idx] = weeks[idx]["targetHours"]
    return weeks, hours, counted


def render_weeks(weeks):
    """Emit `const weekN = {...}` for each week that has a file."""
    out = []
    for idx in sorted(weeks):
        w = weeks[idx]
        projects = ("[" + ",".join(f"[{js(n)},{h}]" for n, h in w["projects"]) +
                    "].map(([name,h2]) => ({ name, hours: fmt(h2), "
                    "w: (h2/" + str(max(h for _, h in w["projects"])) +
                    "*100).toFixed(1)+'%' }))") if w["projects"] else "[]"
        # a week that reaches the target says so, the same way a short one does
        counted = w.get("targetHours", w["hours"])
        met = counted >= TARGET_HOURS
        over = counted - TARGET_HOURS
        if "metNote" in w:
            met_note = w["metNote"]
        elif over > 0:
            met_note = f"{fmt_hours(counted)} toward the target \u2014 {fmt_hours(over)} over 15:00"
        else:
            met_note = "15:00 target met"
        out.append(
            f"const week{idx} = {{ week: labels[{idx}], range: ranges[{idx}], "
            f"total: {js(w['total'])}, "
            # the headline number is what counts toward the target; the full
            # logged total is shown beside it only when the two differ
            f"targetTotal: {js(fmt_hours(counted))}, "
            f"loggedTotal: {js(w['total'])}, "
            f"hasUncounted: {js(abs(counted - w['hours']) > 0.001).lower()}, "
            f"hasData: true, empty: false, "
            f"shortfall: {js(w['shortfall'] and not met).lower()}, "
            f"shortfallNote: {js(w['shortfallNote'])}, "
            f"met: {js(met).lower()}, metNote: {js(met_note)}, "
            f"projects: {projects}, days: {js(w['days'])} }};")
    return "\n    ".join(out)


def render_selector(weeks):
    chain = "".join(f"selIdx === {i} ? week{i} : " for i in sorted(weeks))
    return chain


def build_feed(posts):
    """An RSS 2.0 feed so the journal can be followed in a reader."""
    items = []
    for date, p in posts:
        # entries have no clock time; noon keeps them in the right day in any timezone
        when = dt.datetime.combine(date, dt.time(12, 0), tzinfo=dt.timezone.utc)
        body = []
        for sec in p["sections"]:
            body.append(f"<h3>{escape(sec['title'])}</h3>")
            for blk in sec.get("blocks", []):
                if blk["isPara"]:
                    body.append(f"<p>{escape(blk['text'])}</p>")
                elif blk["isList"]:
                    body.append("<ul>" + "".join(f"<li>{escape(i)}</li>"
                                                 for i in blk["items"]) + "</ul>")
                elif blk["isCode"]:
                    body.append(f"<pre><code>{escape(blk['code'])}</code></pre>")
                elif blk["isShot"]:
                    src = SITE + blk["src"]
                    body.append(f'<p><img src="{escape(src)}" alt="{escape(blk["caption"])}">'
                                f'<br><em>{escape(blk["caption"])}</em></p>')
        link = SITE + "#" + p["anchor"]
        items.append(f"""    <item>
      <title>{escape(p['week'])} — {escape(p['sections'][0]['title'])}</title>
      <link>{escape(link)}</link>
      <guid isPermaLink="false">{escape(p['anchor'])}</guid>
      <pubDate>{format_datetime(when)}</pubDate>
      <description>{escape(''.join(body))}</description>
    </item>""")

    built = format_datetime(dt.datetime.now(dt.timezone.utc))
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{escape(FEED_TITLE)}</title>
    <link>{escape(SITE)}</link>
    <description>{escape(FEED_DESC)}</description>
    <language>en</language>
    <lastBuildDate>{built}</lastBuildDate>
    <atom:link href="{escape(SITE)}feed.xml" rel="self" type="application/rss+xml"/>
{chr(10).join(items)}
  </channel>
</rss>
"""


def main():
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    posts = collect_posts()
    weeks, hours, counted = collect_weeks()
    assignments = json.loads((ROOT / "content" / "assignments.json").read_text(encoding="utf-8"))
    # done / in progress / not started, so the list is scannable at a glance
    for a in assignments:
        st = a.get("status", "").lower()
        superseded = "supersed" in st or "withdraw" in st or "cancel" in st
        icon = None
        if superseded:
            ink, bg = "#B4487E", "#F6E3EE"          # struck through, its own colour
        elif "submit" in st or "done" in st or "complete" in st:
            ink, bg = "#2E7D54", "#C9F2DC"          # green
            icon, iw, ih = "check-fat.png", 26, 15
        elif "not started" in st:
            ink, bg = "#6E6577", "#E6E1EA"          # grey
        else:
            ink, bg = "#96601C", "#FBE8C2"          # amber, anything in flight
            icon, iw, ih = "pencil.png", 28, 28
        a["statusInk"], a["statusBg"] = ink, bg
        a["hasIcon"] = icon is not None
        a["icon"] = f"url('assets/sprites/{icon}')" if icon else "none"
        a["iconW"], a["iconH"] = (iw, ih) if icon else (0, 0)
        a["isSuperseded"] = superseded
        a["notSuperseded"] = not superseded

    page = template
    page = page.replace("/*__POSTS__*/", js([p for _, p in posts]))
    page = page.replace("/*__ASSIGNMENTS__*/", js(assignments))
    page = page.replace("/*__MONTHS__*/", build_months(posts))
    page = page.replace("/*__HOURS__*/",
                        "const hoursByWeek = " + js({str(k): v for k, v in sorted(hours.items())}) + ";\n"
                        "    const targetByWeek = " + js({str(k): v for k, v in sorted(counted.items())}) + ";")
    page = page.replace("/*__WEEKS__*/", render_weeks(weeks))
    page = page.replace("/*__UPDATED__*/", js(updated_stamp()))
    work = read_work()
    page = page.replace("/*__WORK__*/", js(work))
    page = page.replace("const sel = selIdx === 0 ? week0 : selIdx === 1 ? week1 : selIdx === 2 ? week2 : {",
                        "const sel = " + render_selector(weeks) + "{")

    if "/*__" in page:
        leftover = re.findall(r"/\*__\w+__\*/", page)
        raise SystemExit(f"unfilled markers left in the template: {leftover}")

    (ROOT / "index.html").write_text(page, encoding="utf-8")
    (ROOT / "feed.xml").write_text(build_feed(posts), encoding="utf-8")
    total = sum(hours.values())
    print(f"index.html built — {len(posts)} posts, {len(weeks)} logged weeks, "
          f"{total:g} hours total, {len(page):,} bytes")
    print(f"feed.xml built — {len(posts)} items")
    print(f"work page — {len(work)} sections" if work else "work page — empty, showing 'coming soon'")


if __name__ == "__main__":
    sys.exit(main())
