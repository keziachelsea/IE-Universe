create table if not exists users (
  id bigint generated always as identity primary key,
  name text not null,
  email text not null unique,
  signed_up timestamptz not null default now(),
  last_seen timestamptz not null default now()
);
-- blocks Supabase's public API from reading the table
alter table users enable row level security;
