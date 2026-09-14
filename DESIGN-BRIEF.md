# Design brief: internship notebook

Paste this whole file into Claude Design as the brief. Everything needed to design
the page is here, including the real content.

---

## What this is

A private single-page website that serves as the semester-long record for a college
internship course. It has two jobs:

1. **A journal.** Weekly written entries about the work — the blog half.
2. **A time log.** Weekly hours with a 15-hour-per-week target, broken down by day
   and by project.

## Who reads it

- **Megan**, the student, weekly. She adds a week's entry and hours and wants the
  act of keeping it up to feel pleasant rather than like admin.
- **Professor Chuang**, occasionally. She agreed to this page in place of contacting
  Megan's workplace supervisor for feedback. She needs to see, quickly, that the
  work is real and sustained — that entries were written across the semester rather
  than assembled at the end.

So the page has to do two things at once: be nice enough that Megan actually keeps
it up, and be legible enough that a busy professor can scan a semester in thirty
seconds.

## Context that shapes the content

The internship is **data center operations** — hardware installs, cabling,
incident response, asset documentation — across four sites in NY and NJ, rotating
across day, afternoon, night, and weekend shifts. It runs on a production
environment with customer data, so entries are deliberately generalized: "replaced a
failed power supply on a production server," never a hostname or a customer name.
Entries will sometimes look thin for that reason, and that is correct, not lazy.

The internship starts **September 28, 2026**. Weeks before that are coursework,
interviews, and relocation. The semester runs 16 weeks, Aug 31 to Dec 14.

---

## Aesthetic direction

The client has picked this direction already. Follow it rather than proposing a
different one.

**Stationery, not dashboard.** It should read like a nice paper notebook — a grid or
dot-grid page, soft neutral paper, warm dark-brown ink instead of black. Reference
points are Japanese/Korean stationery and bullet-journal spreads.

**Cats.** Simple black-line doodle cats, single uniform stroke weight, round heads,
dot eyes, curled tails — the style of minimal cat doodle packs. They line up along
the bottom edge of the page header, sitting on a shared baseline, like a row of cats
along the bottom of a sheet of paper.

**Important constraint on the cats:** the final art will be licensed image files
that Megan supplies, dropped into `assets/cats/`. **Do not draw finished cats in the
design.** Use simple placeholder silhouettes or grey boxes at the right sizes and
positions. What's needed from the design is: how tall is the row, how many cats fit,
what spacing, how does it sit relative to the title, and what happens on a phone.

**Current palette**, as a starting point rather than a rule:

| Role | Hex |
|---|---|
| Paper | `#FBFCFD` |
| Grid line, fine | `#DCE7F1` |
| Grid line, major | `#C6DAEA` |
| Card | `#FFFEFB` |
| Ink | `#3C352F` |
| Soft text | `#7C6F65` |
| Faint text | `#A79C90` |
| Mauve panel | `#E4DBD9` |
| Clay accent | `#C9764B` |
| Sage | `#8F9E88` |

The mauve came from an earlier dotted-paper reference and the blue grid from a later
graph-paper one. They may not belong together — resolving that is a real decision to
make, not a detail.

Current type is Fraunces for headings and Nunito for body. Open to replacing both.

---

## Structure

One page, two views, toggled by tabs. No routing, no scrolling between them.

### Header

Sits directly on the paper — no card, no border. Title, a one-line subtitle, a
one-sentence summary, then the row of cats along the bottom.

Real content:

> **Internship notebook**
> Data center operations, fall 2026
> 23:30 logged across 1 week. Onsite work begins Monday, September 28.

### View 1 — Journal

The blog. Posts newest first, each on its own card. Per post:

- Week date as the heading ("August 31")
- Full date range, smaller ("August 31 to September 6, 2026")
- Hours logged, as a small pill
- The entry body: h3 subheadings, paragraphs, bullet lists, occasional blockquote
- A small cat perched on the top corner of the card

A real entry, abridged — design against this, not lorem ipsum:

> ### What I worked on
> - Interview prep for four roles, split across mock questions, company research, and technical review
> - Bloomberg superday: one technical and three behavioral interviews in a single sitting
>
> ### One thing in detail
> The superday was four interviews back to back, and the split in how they went was
> clear. The behavioral rounds felt good. The technical round was where I came up
> short, and afterward I could name exactly which answers were thin rather than
> having a vague sense that it went badly. That's the useful part.
>
> ### What I got wrong or found hard
> - Underestimated the technical depth relative to the behavioral portion, and
>   budgeted my prep time the other way around.

Entries have a "what I got wrong" section by design. The page should treat that as
normal content, not something to hide or flag.

### View 2 — Time log

Two columns: a week list on the left, a detail sheet on the right.

**Week list** — all 16 weeks, each showing:
- Label ("Sep 28"), with a marker on the week the internship starts
- Hours, or a dash if nothing logged
- A bar comparing that week's hours against the 15-hour target, with the target
  marked on the bar
- Selected state, and a visibly dimmer treatment for weeks with no data

Most of these will be empty for most of the semester. An almost-entirely-empty week
list in September should still look intentional.

**Detail sheet** for the selected week:
- Week heading and date range, total hours large
- If under 15 hours: a note stating the shortfall
- Project totals as horizontal bars — real example: Bloomberg 9:30, Uncommon Goods
  5:00, Apple Specialist 4:00, NRI 3:00, Advising 2:00
- Entries grouped by day, with a per-day total. Each entry has duration, project,
  task, tags, and a notes field that runs 1–3 sentences

A real entry row:

> **3:00** · Bloomberg · Superday interview · *Interview*
> 1 technical, 3 behavioral interviews in 1 sitting. Felt like I needed to work on
> some of my technical answers. Overall, the behavioral interviews felt good, though.

Note the imbalance to design around: some weeks have 14 entries with long notes,
some have three short ones, most have none.

---

## Constraints

**The page is generated.** A Python script reads CSV files and markdown files from
the repository and writes a single self-contained `index.html`. So:

- Everything must be plain HTML and CSS. No build step, no framework, no Tailwind.
- Web fonts load from Google Fonts, or use system fonts.
- Content length is unpredictable — the design has to survive a 14-entry week and a
  one-line entry equally well.
- It opens by double-clicking a file. No server.

**States that need designing, not just the happy path:**
- A week with no hours logged
- A week with hours but no journal entry
- A week under the 15-hour target
- The journal with zero entries
- `assets/cats/` empty, so no cat images exist yet

**Quality floor:** works down to a phone, visible keyboard focus, readable contrast,
respects reduced motion.

**Privacy:** this is never deployed publicly. No share buttons, no social metadata,
no analytics, no external anything beyond the font files.

---

## What to hand back

Specific decisions, not a picture. The build script needs values:

1. **Palette** — final hex values by role, and a verdict on whether mauve and blue
   grid coexist or one goes.
2. **Type** — families, and sizes/weights/line-heights for: page title, post
   heading, in-post subheading, body, entry text, small meta text, numerals.
3. **Grid** — cell size, line colors, whether there's a major/minor distinction.
4. **Header** — cat row height, spacing, alignment, and mobile behavior.
5. **Card** — background, border, radius, padding, and spacing between posts.
6. **Week list** — row height, bar height and treatment, how selected and empty
   states read, how the target marker is drawn.
7. **Entry row** — column widths and what stacks on mobile.
8. **Anything cut.** If something in the current build is clutter, say so.

The single most useful thing: **one memorable element.** Right now the page is
pleasant but nothing about it is striking. If there's one place to spend boldness —
the header, the way weeks are visualized, the way a post is framed — pick it and
make the rest quiet around it.
