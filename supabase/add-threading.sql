-- add-threading.sql
-- Lets a comment be a reply to another comment, one level deep.
--
-- How to run: Supabase dashboard > SQL Editor > New query, paste all of this,
-- press Run. Safe to run more than once; it skips anything already done.
-- If the editor says "Failed to fetch", try a private window or turn off
-- ad blockers for supabase.com. That error comes from the browser, not the SQL.
--
-- The page already works with or without this. Once it has run, the reply
-- buttons start saving instead of falling back.
--
-- What it does NOT change: the read and insert policies. Visitors still
-- cannot update or delete anything. Moderation stays in the table editor.


-- 1. parent_id: the comment this one replies to, or null for a top-level comment.
--    Its type is copied from comments.id, whatever that turned out to be.
do $$
declare
  id_type text;
begin
  if not exists (
    select 1 from information_schema.columns
    where table_schema = 'public' and table_name = 'comments' and column_name = 'parent_id'
  ) then
    select format_type(a.atttypid, a.atttypmod) into id_type
    from pg_attribute a
    where a.attrelid = 'public.comments'::regclass
      and a.attname = 'id' and not a.attisdropped;

    if id_type is null then
      raise exception 'public.comments has no id column, so replies have nothing to point at';
    end if;

    execute format('alter table public.comments add column parent_id %s', id_type);
  end if;
end $$;


-- 2. A reply has to point at a comment that exists. Deleting a comment in the
--    table editor takes its replies with it, so nothing is left orphaned.
do $$
begin
  if not exists (
    select 1 from pg_constraint
    where conrelid = 'public.comments'::regclass and conname = 'comments_parent_id_fkey'
  ) then
    alter table public.comments
      add constraint comments_parent_id_fkey
      foreign key (parent_id) references public.comments (id) on delete cascade;
  end if;
end $$;


-- 3. Replies are loaded by parent, so index it.
create index if not exists comments_parent_id_idx on public.comments (parent_id);


-- 4. Keep threads one level deep, which is all the page can display.
--    Someone posting straight to the API cannot reply to a reply.
create or replace function public.comments_one_level_replies()
returns trigger
language plpgsql
set search_path = public
as $$
begin
  if new.parent_id is null then
    return new;
  end if;
  if new.parent_id = new.id then
    raise exception 'a comment cannot reply to itself';
  end if;
  if exists (select 1 from public.comments p
             where p.id = new.parent_id and p.parent_id is not null) then
    raise exception 'replies can only be made to top-level comments';
  end if;
  return new;
end $$;

drop trigger if exists comments_one_level_replies on public.comments;
create trigger comments_one_level_replies
  before insert on public.comments
  for each row execute function public.comments_one_level_replies();


-- 5. Tell the Supabase API about the new column now, rather than whenever
--    it next refreshes. Without this the page can keep reporting it missing.
notify pgrst, 'reload schema';


-- Check: this should list parent_id alongside the other columns.
select column_name, data_type, is_nullable
from information_schema.columns
where table_schema = 'public' and table_name = 'comments'
order by ordinal_position;
