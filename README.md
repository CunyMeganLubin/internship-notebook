# Internship Notebook — Fall 2026

The semester record for a college internship course: a reflective **journal**, a
**time log** against a 15-hour weekly target, an **assignments** tracker, and a
**work log**. Data center operations, four sites across NY and NJ, starting
September 28, 2026.

**Live:** https://cunymeganlubin.github.io/internship-notebook/
**Feed:** https://cunymeganlubin.github.io/internship-notebook/feed.xml

## Run it locally

Run `python build.py`, then double-click `index.html`.

Without Python installed you can skip the build and push instead — the GitHub
Action builds it for you — but then you cannot preview before publishing.

If it ever shows template placeholders like `{{ post.week }}`, the runtime did not
load — serve the folder over http instead:

```sh
python -m http.server 8000     # then visit http://localhost:8000
```

## Structure

```
content/              all content, one flat folder
  YYYY-MM-DD.md       a journal entry for that date
  YYYY-MM-DD.json     a week of hours, named for that week's Monday
  assignments.json    the assignments tracker
template.html         the page itself: layout, styling, logic
build.py              renders template.html + content/ into index.html
index.html            GENERATED — do not edit, it gets overwritten
feed.xml              GENERATED — the RSS feed
support.js            the runtime that renders it
assets/
  cursors/            custom arrow and hand cursors
  patterns/           tiled pixel wallpaper, one per view
  sparkles/           twinkle layer sprites
  sprites/            pixel art: cats, bows, wings, loading GIFs
  ui/                 small hearts and stars used inline
deliverables/         slide decks, peer evaluations, course submissions
supabase/             comment storage: schema and setup guide
```

Comments are stored in Supabase, not in this repository. The project URL and
publishable key sit near the top of `index.html`; both are meant to be public.

| Doc | What it covers |
|---|---|
| `SETUP.md` | **Start here.** Getting this onto GitHub and online. |
| `REDACTION.md` | What can and cannot be written down once onsite work begins. |
| `CREDITS.md` | Where each image came from, and which ones cannot be published. |
| `DESIGN-BRIEF.md` | The brief behind how the page looks. |
| `supabase/README.md` | Wiring the comment box to a real database. |

## Editing content

**Never edit `index.html`.** It is generated and will be overwritten. Edit the
files in `content/`, then run `python build.py` — or just push, and the site
rebuilds itself.

### A journal entry

`content/2026-09-14.md`, named for the date:

```markdown
---
week: September 14
anchor: september-14
hours: 5:00
---

## Heading for the first section

A paragraph. Write it on one line; blank lines separate paragraphs.

- a bullet
- another bullet

## A second section

Sections stack, each becoming a block in the entry.
```

Inside a section you can also use:

- **Code blocks** — fence them with three backticks, optionally naming the
  language, which shows in the window's title bar:

      ```sql
      select * from public.comments order by created_at desc;
      ```

- **Screenshots** — `![caption](assets/screenshots/file.png)`, capped at 440px wide.

Paragraphs, lists, code and images render in the order you write them.

`anchor` is the permalink, so the entry can be linked as `.../#september-14`. The
displayed date — "Monday, September 14, 2026" — is generated from the filename, so
there is no `range` field to keep in step.
Add `{diagram}` after a heading to flag it for special rendering.

The all-entries index and the month grouping are generated from these files —
nothing to update by hand.

### A week of hours

`content/2026-09-14.json`, named for that week's **Monday**. Same date as a
markdown entry is fine — the extension tells them apart:

```json
{
  "hours": 5,
  "total": "5:00",
  "shortfall": true,
  "shortfallNote": "Week in progress — 10:00 to go to reach the 15:00 target.",
  "projects": [["Coursework", 5]],
  "days": [
    { "name": "Monday", "date": "Sep 14", "total": "5:00", "entries": [
      { "dur": "2:00", "project": "4900 Assignment", "task": "Built the comments section",
        "tags": ["Coursework"], "notes": "What I actually did." }
    ]}
  ]
}
```

Add `"special": true` to an entry to give it the celebration styling.

`shortfall` and `shortfallNote` show the caution banner on a short week. The
matching "target met" banner appears automatically once `hours` reaches 15 — the
wording is generated, or you can override it with a `"metNote"` field.

### Assignments

`content/assignments.json` — a list of `title`, `due`, `status`, `note`.

### Everything else

Layout, colours, sprites and the weekly target all live in `template.html`.

## Linking

Each view and each entry has its own URL, so anything here can be linked to
directly. Pasting one of these opens the site straight to that place, and the
browser's back button moves between them.

| View | Link |
|---|---|
| All entries | `https://cunymeganlubin.github.io/internship-notebook/` |
| Journal | `https://cunymeganlubin.github.io/internship-notebook/#journal` |
| Time log | `https://cunymeganlubin.github.io/internship-notebook/#log` |
| Assignments | `https://cunymeganlubin.github.io/internship-notebook/#assignments` |
| Work | `https://cunymeganlubin.github.io/internship-notebook/#work` |

Individual entries use their `anchor` value:

| Entry | Link |
|---|---|
| September 13 — Building my own repository | `https://cunymeganlubin.github.io/internship-notebook/#september-13` |
| September 11 — Slides, continued | `https://cunymeganlubin.github.io/internship-notebook/#september-11` |
| September 10 — Pivoting the coursework | `https://cunymeganlubin.github.io/internship-notebook/#september-10` |
| September 9 — ⭒ I got the job ⭒ | `https://cunymeganlubin.github.io/internship-notebook/#september-9` |
| September 8 — Second round at Uncommon Goods | `https://cunymeganlubin.github.io/internship-notebook/#september-8` |
| September 7 — On-site at Williamsburg | `https://cunymeganlubin.github.io/internship-notebook/#september-7` |
| September 6 — Prep day | `https://cunymeganlubin.github.io/internship-notebook/#september-6` |
| September 4 — An on-site, and managing expectations | `https://cunymeganlubin.github.io/internship-notebook/#september-4` |
| September 3 — Three interviews, three temperatures | `https://cunymeganlubin.github.io/internship-notebook/#september-3` |
| September 2 — A plan with a built-in exit | `https://cunymeganlubin.github.io/internship-notebook/#september-2` |
| September 1 — Homework on three fronts | `https://cunymeganlubin.github.io/internship-notebook/#september-1` |
| August 31 — Starting the sprint | `https://cunymeganlubin.github.io/internship-notebook/#august-31` |

When you add an entry, give it a new `anchor` and it becomes linkable with no
further work.

## Following along

`feed.xml` is an RSS feed, rebuilt from the entries every time the site builds.
Anyone can paste the feed URL into a reader — Feedly, NetNewsWire, Thunderbird,
Inoreader — and new entries turn up without them having to check the site. The
page advertises it, so most readers find it from the site URL alone.

Worth sending to Professor Chuang alongside the repository link: it means she sees
entries as they appear rather than remembering to look.

## Adding a week

1. Write the entries as markdown in `content/`.
2. Add or update that week's `.json` file in `content/`.
3. Commit and push. The site rebuilds and redeploys itself.

```sh
git add .
git commit -m "Week of October 5"
git push
```

**Commit weekly, not in batches.** The dates in `git log` are what show the work
happened across the semester rather than the week before grades are due. That
evidence is only as good as the habit.

## Publishing

The site is live. Pushing to `main` redeploys it within about a minute, via
`.github/workflows/publish.yml`.

The repository is private; the published site is not. Anyone with the URL can read
every entry. Two things follow from that:

- Entries about the internship stay generalized: no hostnames, no customer names,
  no internal tooling, no ticket numbers. See `REDACTION.md`.
- `CREDITS.md` lists sprites whose licensing is unresolved. They are on a public
  page now, so that list is worth working through.
