create table public.shortlist (
 id bigint generated always as identity primary key,
 owner_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
 title text not null check (length(title) between 1 and 300),
 url text not null check (url like 'https://%'),
 notes text,
 created_at timestamptz not null default now(),
 unique (owner_id,url)
);
alter table public.shortlist enable row level security;
revoke all on public.shortlist from anon;
grant select, insert, update, delete on public.shortlist to authenticated;
create policy own_rows on public.shortlist for all to authenticated
 using ((select auth.uid()) = owner_id) with check ((select auth.uid()) = owner_id);
