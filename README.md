# Comments

The comment box on the site writes to a Supabase table, so comments persist and
everyone sees the same ones. Before it is configured, the box still renders and
says "comments are not configured yet" instead of pretending to work.

## Setup, about ten minutes

### 1. Create the project

Sign up at [supabase.com](https://supabase.com) — the free tier is enough — and
create a new project. Save the database password somewhere; you will not need it
for this, but you will if you ever want direct database access.

Give it a minute to finish provisioning.

### 2. Create the table

In the dashboard, open **SQL Editor** → **New query**. Paste the entire contents of
`schema.sql` from this folder and click **Run**. It should report success.

This creates the table, switches on row-level security, and adds two policies:
anyone can read, anyone can post, nobody can edit or delete. Length limits are
enforced by the database itself, so they hold even against something posting
directly to the API.

### 3. Get your keys

**Project Settings** → **Data API**. Copy two values:

- **Project URL** — looks like `https://abcdefgh.supabase.co`
- **anon public** key — a long string starting `eyJ...`

### 4. Paste them into the page

Open `index.html` and find this near the top:

```js
window.SB_URL = 'PASTE_YOUR_PROJECT_URL';
window.SB_KEY = 'PASTE_YOUR_ANON_KEY';
```

Replace both placeholders, keeping the quote marks. Save, commit, push.

That is everything. Open the site and post a comment; refresh and it should still
be there. You can watch rows appear under **Table Editor** → **comments**.

## Is it safe to put the anon key in public code?

Yes — it is designed for exactly this. The anon key identifies your project but
grants no permissions on its own. Everything it can do is defined by the policies
in `schema.sql`: read comments, insert comments, nothing else. It cannot read other
tables, change anything, or see your account.

The key to never publish is the **service_role** key, on the same settings page.
That one bypasses row-level security entirely. Do not put it in `index.html`, and
do not commit it anywhere.

## Replies

Comments can be replied to. A reply is a normal row with `parent_id` pointing at
the comment it answers; a top-level comment has `parent_id` null.

If your table was created before this existed, run `add-threading.sql` once in the
SQL Editor to add the column. `schema.sql` already includes it for a fresh setup.

Deleting a parent deletes its replies, because the foreign key is declared
`on delete cascade`. No orphaned replies pointing at comments that no longer exist.

To see a conversation in SQL:

```sql
select id, parent_id, name, text, created_at
from public.comments
order by coalesce(parent_id, id), id;
```

That groups each reply under its parent rather than sorting everything by time.

## Moderating

**Table Editor** → **comments** shows every row. Delete anything unwanted with the
row menu.

To turn comments off completely while keeping existing ones, run this in the SQL
Editor:

```sql
drop policy "post comments" on public.comments;
```

Posting then fails and the box shows an error. Re-run the `create policy` block
from `schema.sql` to reopen.

## Worth knowing

**Anyone who finds the site can comment.** There is no login and no CAPTCHA. That
is fine for a site nobody has linked to, and becomes a spam problem the moment it
gets indexed. If that happens, close posting with the SQL above and either add
Supabase Auth or switch to giscus, which requires a GitHub account to comment.

**Free projects pause after a week of inactivity.** They wake on the next request,
but the first load afterwards can take a few seconds. Posting anything once a week
keeps it warm.

**Comments are not in the repository.** They live in Supabase, so they are not part
of the git history and are not backed up by pushing. If they matter, export the
table occasionally from the Table Editor.
