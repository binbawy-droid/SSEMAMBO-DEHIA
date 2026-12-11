create extension if not exists pgcrypto;

create table if not exists public.property_hub_profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  full_name text,
  phone text,
  country_code text,
  account_type text not null default 'landlord' check (account_type in ('landlord','agent','agency')),
  business_name text,
  role text not null default 'member' check (role in ('member','moderator','admin')),
  verified boolean not null default false,
  created_at timestamptz not null default now()
);
create table if not exists public.property_hub_listings (
  id uuid primary key default gen_random_uuid(),
  owner_id uuid not null references auth.users(id) on delete cascade,
  title text not null,
  description text not null,
  listing_type text not null check (listing_type in ('rent','sale','lease')),
  property_type text not null check (property_type in ('house','apartment','land','commercial','office','short_stay','other')),
  country text not null,
  country_code text,
  city text not null,
  address text,
  currency text not null default 'USD',
  price numeric(14,2) not null check (price >= 0),
  price_period text check (price_period in ('month','week','night','year','one_time')),
  bedrooms integer check (bedrooms >= 0),
  bathrooms integer check (bathrooms >= 0),
  area_value numeric(12,2),
  area_unit text default 'sqm',
  images text[] not null default '{}',
  status text not null default 'pending' check (status in ('pending','approved','rejected','archived')),
  featured boolean not null default false,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create table if not exists public.property_hub_enquiries (
  id uuid primary key default gen_random_uuid(),
  listing_id uuid not null references public.property_hub_listings(id) on delete cascade,
  sender_id uuid references auth.users(id) on delete set null,
  name text not null,
  email text not null,
  phone text,
  message text not null,
  created_at timestamptz not null default now()
);
create index if not exists property_hub_listings_search_idx on public.property_hub_listings (status, listing_type, property_type, country, city);
create index if not exists property_hub_listings_created_idx on public.property_hub_listings (created_at desc);
create schema if not exists private;
revoke all on schema private from public;
grant usage on schema private to anon, authenticated;
create or replace function private.property_hub_is_moderator() returns boolean
language sql stable security definer set search_path = ''
as $function$ select exists (select 1 from public.property_hub_profiles where id = auth.uid() and role in ('admin','moderator')) $function$;
revoke execute on function private.property_hub_is_moderator() from public;
grant execute on function private.property_hub_is_moderator() to anon, authenticated;
alter table public.property_hub_profiles enable row level security;
alter table public.property_hub_listings enable row level security;
alter table public.property_hub_enquiries enable row level security;
drop policy if exists "Profiles readable by owner or admins" on public.property_hub_profiles;
create policy "Profiles readable by owner or admins" on public.property_hub_profiles for select using (auth.uid() = id or private.property_hub_is_moderator());
drop policy if exists "Users create own profile" on public.property_hub_profiles;
drop policy if exists "Users update own profile" on public.property_hub_profiles;
create policy "Users update own profile" on public.property_hub_profiles for update using (auth.uid() = id) with check (auth.uid() = id and role = 'member');
drop policy if exists "Public read approved listings" on public.property_hub_listings;
create policy "Public read approved listings" on public.property_hub_listings for select using (status = 'approved' or owner_id = auth.uid() or private.property_hub_is_moderator());
drop policy if exists "Authenticated users create pending listings" on public.property_hub_listings;
create policy "Authenticated users create pending listings" on public.property_hub_listings for insert to authenticated with check (owner_id = auth.uid() and status = 'pending');
drop policy if exists "Owners update own pending listings" on public.property_hub_listings;
create policy "Owners update own pending listings" on public.property_hub_listings for update to authenticated using (owner_id = auth.uid() and status in ('pending','rejected')) with check (owner_id = auth.uid() and status in ('pending','rejected'));
drop policy if exists "Moderators update listing status" on public.property_hub_listings;
create policy "Moderators update listing status" on public.property_hub_listings for update to authenticated using (private.property_hub_is_moderator()) with check (private.property_hub_is_moderator());
drop policy if exists "Anyone can submit enquiries" on public.property_hub_enquiries;
create policy "Anyone can submit enquiries" on public.property_hub_enquiries for insert with check (true);
drop policy if exists "Listing owners and moderators read enquiries" on public.property_hub_enquiries;
create policy "Listing owners and moderators read enquiries" on public.property_hub_enquiries for select using (exists (select 1 from public.property_hub_listings l where l.id = listing_id and l.owner_id = auth.uid()) or private.property_hub_is_moderator());
revoke insert, update on public.property_hub_profiles from authenticated;
grant select on public.property_hub_profiles to authenticated;
grant update (full_name, phone, country_code, business_name, account_type) on public.property_hub_profiles to authenticated;
grant select, insert, update on public.property_hub_listings to anon, authenticated;
grant select, insert on public.property_hub_enquiries to anon, authenticated;
create or replace function public.property_hub_handle_new_user() returns trigger language plpgsql security definer set search_path = public as $$
begin
 insert into public.property_hub_profiles (id, full_name, account_type)
 values (new.id, coalesce(new.raw_user_meta_data->>'full_name',''), coalesce(new.raw_user_meta_data->>'account_type','landlord'))
 on conflict (id) do nothing;
 return new;
end; $$;
revoke execute on function public.property_hub_handle_new_user() from public;
drop trigger if exists property_hub_on_auth_user_created on auth.users;
create trigger property_hub_on_auth_user_created after insert on auth.users for each row execute procedure public.property_hub_handle_new_user();