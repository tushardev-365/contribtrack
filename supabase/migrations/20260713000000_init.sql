-- contribtrack schema
-- Run in the Supabase SQL editor (or via supabase db push with the local stack).

create table if not exists contributions (
    id bigint generated always as identity primary key,
    org text not null,
    repo text not null,
    kind text not null check (kind in ('issue', 'pr', 'comment', 'review')),
    number int not null,
    title text not null,
    url text not null,
    status text not null default 'open' check (status in ('open', 'merged', 'closed', 'draft')),
    opened_on date,
    notes text,
    created_at timestamptz not null default now(),
    unique (org, repo, kind, number)
);

grant select, insert, update, delete on contributions to anon, authenticated;

alter table contributions enable row level security;

-- Single-user tracker for now; tighten to per-user policies once auth lands.
create policy "api full access" on contributions
    for all to anon, authenticated using (true) with check (true);
