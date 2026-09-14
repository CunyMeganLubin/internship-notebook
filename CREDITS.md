# Credits and asset licensing

Every image in `assets/`, where it came from, and whether it can be published.
**This file needs to be settled before the site goes public.** It is fine as-is for
a private repository or a page opened locally.

---

## Needs resolving before publishing

These are recognisable characters owned by companies that enforce their rights.
Using them on a public site is copyright and trademark infringement, regardless of
the site being non-commercial or academic.

### `assets/sprites/pusheen.png`

Pusheen the Cat, owned by Pusheen Corp. Registered trademark, actively enforced,
and licensed commercially. A pixel-art redraw does not change this — it is still a
derivative of a protected character.

**Options:** remove it, or replace it with a generic grey tabby that is not Pusheen.

### `assets/sprites/usagi-shades.png`

Usagi Tsukino from Sailor Moon, owned by Naoko Takeuchi, Kodansha and Toei
Animation. Toei is known for issuing takedowns over fan use.

**Options:** remove it, or replace with a non-character pixel sprite.

### `assets/sprites/moon-cat.png`

Artemis or Luna from Sailor Moon — the crescent on the forehead is the identifying
mark. Same rights holders as the two Sailor Moon assets below. The source file was
named `toppng_com-sailor-moon-luna-...`, so the origin is not ambiguous.

**Options:** remove it, or recolour to a plain cat with the crescent taken off.

### `assets/sprites/star-compact.png`

The Crystal Star compact from Sailor Moon — same rights holders as the Usagi
sprite above, and just as recognisable.

**Options:** remove it, or replace with a generic pixel locket or star.

### `assets/sprites/thumbs-up.png`

A pixel rendering of the Facebook "like" thumb. The icon and the blue mark are
Meta trademarks; the pixel version is still a derivative of a protected mark.

**Options:** remove it, or replace with a plain thumbs-up that is not the Facebook
one — different colour, no blue sleeve.

### `assets/sprites/bongo-cat.gif`

Bongo Cat, originally drawn by StrayRogue with the animation by DitzyFlama. Widely
shared as a meme, which is not the same as being licence-free. The original artists
have asked for credit and have restricted commercial use.

**Options:** credit both artists and hope that suffices, or remove it.

---

## Known source, licence recorded

### `assets/sprites/hourglass.gif`

- **Title:** Hourglass, sandglass
- **Artist:** alex dev20 (@alex-dev20)
- **Source:** https://lospec.com/gallery/alex-dev20/hourglass-sandglass
- **Licence:** **Not established.** Lospec's gallery showcases work by individual
  artists and grants no reuse licence. The artist holds the rights.
- **Status:** Permission not yet requested. Credited in the page footer as a
  courtesy, which is not a substitute for permission.

### `assets/sprites/caution.png`

- **Title:** Caution
- **Artist:** Dooder, from the *Pixel Business Elements* pack
- **Source:** https://www.flaticon.com/free-icon/caution_6514911
- **Licence:** Flaticon Free License — free for personal and commercial use,
  **attribution required**
- **Required credit:** Caution icon by Dooder — Flaticon
  (https://www.flaticon.com/free-icons/caution)
- **Status:** In use, credited in the page footer. Licence satisfied.

---

### `assets/sprites/speech-bubble.png`

- **Title:** Pixel speech bubble
- **Artist:** unknown
- **Source:** **Not recorded.** Added from an image file with no link.
- **Licence:** Unknown.
- **Status:** In use. Generic enough that it is unlikely to be anyone's protected
  character, but the source still needs tracing before this can be called settled.

## Where credits appear

The page footer carries the attributions that licences require, and links back to
each source. Entries marked "not recorded" or "needs resolving" above are not
covered by that footer — a credit line is not a licence.

## Source not recorded

Everything else in `assets/` — the cursors, patterns, sparkles, bows, wings,
hearts, stars, cake, teacup, calendar, and the other cat sprites — came from
somewhere, and right now this file cannot say where. That is the gap to close.

```
cursors/cursor-arrow-dark.png     patterns/pattern-index.png
cursors/cursor-hand-dark.png      patterns/pattern-journal.png
sparkles/sparkle-pink.png         patterns/pattern-log.png
sparkles/sparkle-purple.png       sprites/beating-heart.gif
sparkles/sparkle-yellow.png       sprites/big-pink-bow.png
sprites/cake.png                  sprites/calendar.png
sprites/click-sparkles.png        sprites/journal-book.gif
sprites/speech-bubble.png
sprites/pink-bow.png              sprites/pinkwing-left.png
sprites/pinkwing-right.png        sprites/purple-bow.png
sprites/retro-pc.gif              sprites/rolling-cat.gif
sprites/sleepy-cat.png            sprites/teacup.png
sprites/twin-hearts.png           sprites/wing-left.png
sprites/wing-right.png            ui/pixel-heart.png
ui/pixel-star.png
```

For each: note where it was downloaded and under what terms. If a file cannot be
traced, the safe assumption is that it is someone's work and cannot be published.

## Format for entries

```
### assets/path/to/file.png

- Title:
- Artist:
- Source:
- Licence:            CC0 / CC BY 4.0 / Flaticon Free / purchased / my own work
- Attribution text:   the exact wording required, if any
- Status:             in use / permission requested / permission granted / remove
```

## Where credits appear on the site

Licences that require attribution need the credit **visible on the page**, not only
in this file. Add a footer line in `index.html`. A note in the repository does not
satisfy a licence that asks for visible credit.

## Quick reference

- **Flaticon free** — usable, attribution required.
- **Vecteezy free** — usable, attribution required.
- **Adobe Stock** — requires a purchased licence.
- **Lospec gallery** — showcase only, no licence granted, ask the artist.
- **Pusheen, Sailor Moon, and other franchise characters** — not usable publicly
  under any circumstances without a licence.
- **Memes** — still have authors.
