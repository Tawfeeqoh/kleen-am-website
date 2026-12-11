-- KLEEN AM! Supabase schema. Run in the Supabase SQL editor.
-- Creates the bookings table with Row Level Security:
--   anonymous visitors can INSERT a booking (public form)
--   only authenticated users (the owner, signed in) can SELECT/UPDATE/DELETE.
-- Never put the service_role key in frontend code.

create table if not exists public.bookings (
  id uuid primary key default gen_random_uuid(),
  reference text not null unique,
  name text not null,
  phone text not null,
  email text not null,
  service text not null,
  area text not null,
  date date,
  time text,
  details text,
  notes text,
  status text not null default 'Received'
    check (status in ('Received','Confirmed','Completed','Cancelled')),
  source text default 'website',
  created_at timestamptz not null default now()
);

alter table public.bookings enable row level security;

drop policy if exists "Public can insert bookings" on public.bookings;
create policy "Public can insert bookings"
  on public.bookings for insert
  to anon
  with check (true);

drop policy if exists "Owner can read bookings" on public.bookings;
create policy "Owner can read bookings"
  on public.bookings for select
  to authenticated
  using (true);

drop policy if exists "Owner can update bookings" on public.bookings;
create policy "Owner can update bookings"
  on public.bookings for update
  to authenticated
  using (true)
  with check (true);

drop policy if exists "Owner can delete bookings" on public.bookings;
create policy "Owner can delete bookings"
  on public.bookings for delete
  to authenticated
  using (true);

create index if not exists bookings_phone_date_idx on public.bookings (phone, date);
create index if not exists bookings_created_idx on public.bookings (created_at desc);
