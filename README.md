# Internship Notebook — Fall 2026

The semester record for a college internship course: a reflective **journal**, a
**time log** against a 15-hour weekly target, an **assignments** tracker, and a
**work log**. Data center operations, four sites across NY and NJ, starting
September 28, 2026.

Y2K pixel aesthetic inside a CRT monitor shell.

## Run it

Serve the folder rather than opening the file directly:

```sh
python3 -m http.server 8000     # then visit http://localhost:8000
```

Double-clicking `index.html` may leave template placeholders like `{{ post.week }}`
on screen, because browsers restrict how the runtime loads over `file://`. Serving
over http fixes it, and so does GitHub Pages.

## Structure

```
index.html            the site — markup and content in one readable file
support.js            the runtime that renders it
assets/
  cursors/            custom arrow and hand cursors
  patterns/           tiled pixel wallpaper, one per view
  sparkles/           twinkle layer sprites
  sprites/            pixel art: cats, bows, wings, loading GIFs
  ui/                 small hearts and stars used inline
deliverables/         slide decks, peer evaluations, course submissions
```

| Doc | What it covers |
|---|---|
| `SETUP.md` | **Start here.** Getting this onto GitHub and online. |
| `REDACTION.md` | What can and cannot be written down once onsite work begins. |
| `CREDITS.md` | Where each image came from, and which ones cannot be published. |
| `DESIGN-BRIEF.md` | The brief behind how the page looks. |

## Editing content

All content lives in `index.html`, in the logic class at the bottom:

| What | Where |
|---|---|
| Journal entries | `posts: [...]` — `week`, `anchor`, `range`, `hours`, `sections` |
| All-entries index | `buildMonths()` |
| Time log | `hoursByWeek`, `weekData` |
| Assignments | `assignments: [...]` |
| Weekly target | `weekTarget`, default 15 |

Each entry's `sections` take a heading plus paragraphs or bullets. The `anchor`
values are the in-page link targets used by the all-entries list.

## Adding a week

1. Add the entries and hours in `index.html`.
2. Commit and push. The site redeploys itself.

```sh
git add .
git commit -m "Week of October 5"
git push
```

**Commit weekly, not in batches.** The dates in `git log` are what show the work
happened across the semester rather than the week before grades are due. That
evidence is only as good as the habit.

## Before publishing

- `CREDITS.md` lists sprites that cannot go on a public site. Settle those first.
- Entries about the internship stay generalized: no hostnames, no customer names,
  no internal tooling. See `REDACTION.md`.
- A GitHub Pages site is public even when the repository is private.
