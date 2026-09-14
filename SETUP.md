# Setup

Getting this from a folder on your laptop to a live site, once. After that, adding
a week is three files and a push.

---

## Before anything else: decide what is public

**A GitHub Pages site is public. There is no half-public.** A private repository
keeps the *source* private, but the published Pages site is still a public URL that
anyone with the link can read, and search engines can find. Access control for Pages
is an Enterprise-only feature.

That is fine right now — everything written so far is coursework and interviews.
It stops being automatically fine on **September 28**, when entries start describing
a production environment with customer data.

Two workable answers:

**Publish, and hold the line on redaction.** This is what Professor Chuang suggested
and it is a normal thing that engineers do. It means `REDACTION.md` is not a
formality: no hostnames, no customer names, no internal tooling, no ticket numbers,
no site specifics. Write the skill, not the system. Confirm with your manager that a
redacted public journal is acceptable before the first onsite entry.

Publishing also means settling `CREDITS.md` first. Several sprites in `assets/` are
recognisable licensed characters, and a public page is where that stops being
theoretical.

**Keep it unpublished.** Private repository, no Pages. Open `index.html` locally,
and send Professor Chuang a repository invite so she reads it on GitHub. You lose
the nice URL and keep every option open. You can always publish later; you cannot
unpublish something that has been indexed.

If you are unsure on the 28th, the safe order is: stay private, ask your manager,
publish afterwards.

---

## 1. Install what you need

You need **git** and **Python 3**.

```bash
git --version
python3 --version
```

If either is missing: on macOS run `xcode-select --install`, on Windows install
[Git for Windows](https://gitforwindows.org) and Python from
[python.org](https://python.org). Then:

```bash
pip3 install pillow
```

Pillow is only used to read image dimensions. The build works without it.

## 2. Make it a repository

From inside this folder:

```bash
cd path/to/internship-journal
git init
git add .
git commit -m "Set up internship repository"
git branch -M main
```

## 3. Create the GitHub repository

On github.com, create a **new empty repository** named `internship-journal`. Do not
add a README, .gitignore, or licence — the folder already has them.

Choose **Private**. You can still publish the site from a private repository if you
have GitHub Pro, which is free for students through the
[GitHub Student Developer Pack](https://education.github.com/pack). Sign up with
your CUNY email. If you would rather not wait for that, choose Public and re-read
the section at the top of this file first.

Then connect it, substituting your username:

```bash
git remote add origin https://github.com/YOUR-USERNAME/internship-journal.git
git push -u origin main
```

## 4. Turn on the live site

In the repository on GitHub: **Settings → Pages → Build and deployment → Source**,
and choose **GitHub Actions**.

That is the whole setup. The workflow in `.github/workflows/publish.yml` runs on
every push and publishes `index.html` exactly as committed — your Claude Design
export, untouched. Your site appears at:

```
https://YOUR-USERNAME.github.io/internship-journal/
```

The first build takes a minute or two. Watch it under the **Actions** tab. If it
fails, the log tells you which step and why.

## 5. Give Professor Chuang access

- **Repository:** Settings → Collaborators → Add people. This is the part that
  matters, because the commit history is the evidence of sustained work.
- **Site:** send her the Pages URL.

Send both. The site is the readable version; the repository is the proof.

---

## Adding a week, from here on

1. Add the week's entries and hours in `index.html` — directly, or by exporting a
   fresh copy from Claude Design.
2. Commit and push:

```bash
git add .
git commit -m "Week of October 5"
git push
```

The site updates itself. To check it first, serve the folder locally:

```bash
python3 -m http.server 8000
```

**Commit as you go, not in batches.** The timestamps in `git log` are what show
Professor Chuang the work happened across the semester rather than the week before
grades. That evidence is only as good as your habit of pushing weekly.

---

## If something breaks

**The Actions run failed.** Open the Actions tab, click the red run, read the failed
step. The usual cause is a missing `index.html` — the export did not land in the
repository root.

**The page shows `{{ post.week }}` and similar.** The runtime did not load. Almost
always because the file was opened from disk instead of served over http. Run
`python3 -m http.server 8000` and use `http://localhost:8000`. On the live site
this does not happen.

**Sprites are missing but text renders.** The `assets/` folder did not get pushed,
or a filename's capitalisation differs — GitHub Pages is case-sensitive where your
laptop may not be.

**The page looks unstyled.** Fonts load from Google Fonts, so it falls back to
system fonts offline.

**You need to take the site down now.** Settings → Pages → Source → None. Then
delete the deployment under Actions. Assume anything already indexed persists.
