# Internship Notebook — Fall 2026

The semester record for a college internship course: a reflective **journal**, a
**time log** against a 15-hour weekly target, an **assignments** tracker, and a
**work log**. Data center operations, four sites across NY and NJ, starting
September 28, 2026.

**Live:** https://cunymeganlubin.github.io/internship-notebook/

## Run it locally

Double-click `index.html`. It opens in the browser and works as-is.

If it ever shows template placeholders like `{{ post.week }}`, the runtime did not
load — serve the folder over http instead:

```sh
python -m http.server 8000     # then visit http://localhost:8000
```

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

All content lives in `index.html`, in the logic class at the bottom:

| What | Where |
|---|---|
| Journal entries | `posts: [...]` — `week`, `anchor`, `range`, `hours`, `sections` |
| All-entries index | `buildMonths()` |
| Time log | `hoursByWeek`, and the `week0` / `week1` objects |
| Assignments | `assignments: [...]` |
| Weekly target | `weekTarget`, default 15 |

Each entry's `sections` take a heading plus paragraphs or bullets. The `anchor`
values are the in-page link targets used by the all-entries list.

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

## Publishing

The site is live. Pushing to `main` redeploys it within about a minute, via
`.github/workflows/publish.yml`.

The repository is private; the published site is not. Anyone with the URL can read
every entry. Two things follow from that:

- Entries about the internship stay generalized: no hostnames, no customer names,
  no internal tooling, no ticket numbers. See `REDACTION.md`.
- `CREDITS.md` lists sprites whose licensing is unresolved. They are on a public
  page now, so that list is worth working through.
