-- Per-user ownership and attachments.

alter table contributions
    add column user_id uuid not null default auth.uid() references auth.users (id),
    add column attachment_path text;

drop policy "api full access" on contributions;

create policy "users manage own contributions" on contributions
    for all to authenticated
    using (user_id = auth.uid())
    with check (user_id = auth.uid());

insert into storage.buckets (id, name)
values ('attachments', 'attachments')
on conflict (id) do nothing;

create policy "authenticated manage attachments" on storage.objects
    for all to authenticated
    using (bucket_id = 'attachments')
    with check (bucket_id = 'attachments');
