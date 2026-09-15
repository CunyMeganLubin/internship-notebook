#!/usr/bin/env python3
"""Build index.html from template.html and the files in content/.

    python build.py

Edit content, not index.html. index.html is generated and gets overwritten
every time this runs.

Everything lives in content/, told apart by extension:

  content/YYYY-MM-DD.md     a journal entry for that date
                            headings may carry flags: "## Title {diagram}"
  content/YYYY-MM-DD.json   a week of hours, named for that week's MONDAY
  content/assignments.json  the assignments tracker
  template.html             the page itself: layout, styling, logic
"""

import datetime as dt
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent
FIRST_MONDAY = dt.date(2026, 8, 31)
WEEK_COUNT = 16


def js(value):
    """JSON is valid JavaScript, so this is all the escaping we need."""
    return json.dumps(value, ensure_ascii=False)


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
    for required in ("week", "anchor", "range", "hours"):
        if required not in meta:
            raise SystemExit(f"{path.name}: front matter is missing '{required}'")

    sections, current = [], None
    for line in body.splitlines():
        line = line.rstrip()
        if line.startswith("## "):
            title = line[3:].strip()
            flags = set()
            if m := re.search(r"\{([\w,\s]+)\}$", title):
                flags = {f.strip() for f in m.group(1).split(",")}
                title = title[:m.start()].strip()
            current = {"title": title, "hasBullets": False,
                       "bullets": [], "paras": []}
            for f in flags:
                current[f] = True
            sections.append(current)
        elif line.startswith("- ") and current:
            current["bullets"].append(line[2:].strip())
            current["hasBullets"] = True
        elif line.strip() and current:
            current["paras"].append(line.strip())

    if not sections:
        raise SystemExit(f"{path.name}: no '## Section' headings found")

    return {"week": meta["week"], "anchor": meta["anchor"], "range": meta["range"],
            "hours": meta["hours"], "sections": sections}, path.stem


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
    weeks, hours = {}, {}
    for path in sorted((ROOT / "content").glob("20*.json")):
        monday = dt.date.fromisoformat(path.stem)
        idx = (monday - FIRST_MONDAY).days // 7
        if not 0 <= idx < WEEK_COUNT:
            raise SystemExit(f"{path.name}: {monday} is outside the semester")
        if monday.weekday() != 0:
            raise SystemExit(f"{path.name}: {monday} is a "
                             f"{monday.strftime('%A')}, not a Monday")
        weeks[idx] = json.loads(path.read_text(encoding="utf-8"))
        hours[idx] = weeks[idx]["hours"]
    return weeks, hours


def render_weeks(weeks):
    """Emit `const weekN = {...}` for each week that has a file."""
    out = []
    for idx in sorted(weeks):
        w = weeks[idx]
        projects = ("[" + ",".join(f"[{js(n)},{h}]" for n, h in w["projects"]) +
                    "].map(([name,h2]) => ({ name, hours: fmt(h2), "
                    "w: (h2/" + str(max(h for _, h in w["projects"])) +
                    "*100).toFixed(1)+'%' }))") if w["projects"] else "[]"
        out.append(
            f"const week{idx} = {{ week: labels[{idx}], range: ranges[{idx}], "
            f"total: {js(w['total'])}, hasData: true, empty: false, "
            f"shortfall: {js(w['shortfall']).lower()}, "
            f"shortfallNote: {js(w['shortfallNote'])}, "
            f"projects: {projects}, days: {js(w['days'])} }};")
    return "\n    ".join(out)


def render_selector(weeks):
    chain = "".join(f"selIdx === {i} ? week{i} : " for i in sorted(weeks))
    return chain


def main():
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    posts = collect_posts()
    weeks, hours = collect_weeks()
    assignments = json.loads((ROOT / "content" / "assignments.json").read_text(encoding="utf-8"))

    page = template
    page = page.replace("/*__POSTS__*/", js([p for _, p in posts]))
    page = page.replace("/*__ASSIGNMENTS__*/", js(assignments))
    page = page.replace("/*__MONTHS__*/", build_months(posts))
    page = page.replace("/*__HOURS__*/",
                        "const hoursByWeek = " + js({str(k): v for k, v in sorted(hours.items())}) + ";")
    page = page.replace("/*__WEEKS__*/", render_weeks(weeks))
    page = page.replace("const sel = selIdx === 0 ? week0 : selIdx === 1 ? week1 : selIdx === 2 ? week2 : {",
                        "const sel = " + render_selector(weeks) + "{")

    if "/*__" in page:
        leftover = re.findall(r"/\*__\w+__\*/", page)
        raise SystemExit(f"unfilled markers left in the template: {leftover}")

    (ROOT / "index.html").write_text(page, encoding="utf-8")
    total = sum(hours.values())
    print(f"index.html built — {len(posts)} posts, {len(weeks)} logged weeks, "
          f"{total:g} hours total, {len(page):,} bytes")


if __name__ == "__main__":
    sys.exit(main())
