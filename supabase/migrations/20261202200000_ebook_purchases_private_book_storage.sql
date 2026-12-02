create table if not exists public.ebook_purchases (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  product_slug text not null default 'the-chameleon-of-east-africa',
  amount numeric(12,2) not null check (amount > 0),
  currency text not null check (currency in ('UGX','USD')),
  payment_provider text not null check (payment_provider in ('manual','mtn_momo','airtel_money','flutterwave','pesapal','marzpay')),
  provider_reference text unique,
  payment_status text not null default 'pending' check (payment_status in ('pending','paid','failed','refunded','reversed')),
  paid_at timestamptz,
  created_at timestamptz not null default now(),
  metadata jsonb not null default '{}'::jsonb
);

create index if not exists ebook_purchases_user_product_status_idx
  on public.ebook_purchases(user_id, product_slug, payment_status);

alter table public.ebook_purchases enable row level security;
revoke all on public.ebook_purchases from anon, authenticated;
grant select on public.ebook_purchases to authenticated;

drop policy if exists "Buyers can view their own ebook purchases" on public.ebook_purchases;
create policy "Buyers can view their own ebook purchases"
  on public.ebook_purchases for select to authenticated
  using ((select auth.uid()) = user_id);

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('books', 'books', false, 15728640, array['application/pdf'])
on conflict (id) do update
set public = false,
    file_size_limit = 15728640,
    allowed_mime_types = array['application/pdf'];

drop policy if exists "Paid ebook buyers can read book PDF" on storage.objects;
create policy "Paid ebook buyers can read book PDF"
  on storage.objects for select to authenticated
  using (
    bucket_id = 'books'
    and name = 'the-chameleon-of-east-africa-final.pdf'
    and exists (
      select 1
      from public.ebook_purchases p
      where p.user_id = (select auth.uid())
        and p.product_slug = 'the-chameleon-of-east-africa'
        and p.payment_status = 'paid'
    )
  );