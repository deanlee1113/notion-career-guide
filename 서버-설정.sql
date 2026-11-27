-- 노션 강의 가이드: 접속 현황 저장 (Supabase)
-- 표는 바깥에서 직접 못 읽게 막고, 아래 함수 세 개로만 드나든다.
create extension if not exists pgcrypto with schema extensions;

create table public.nc_people (
  nick text primary key check (char_length(nick) between 1 and 12),
  pin_hash text not null,
  token uuid not null unique default gen_random_uuid(),
  joined_at timestamptz not null default now()
);
create table public.nc_checks (
  nick text not null references public.nc_people(nick) on delete cascade,
  key text not null check (key ~ '^d[12]-[1-5]-[0-9]$'),
  primary key (nick, key)
);
alter table public.nc_people enable row level security;
alter table public.nc_checks enable row level security;

create or replace function public.nc_join(p_nick text, p_pin text) returns json
language plpgsql security definer set search_path = public, extensions as $$
declare r public.nc_people;
begin
  p_nick := btrim(p_nick);
  if char_length(p_nick) not between 1 and 12 or p_pin !~ '^[0-9]{4}$' then raise exception 'bad_input'; end if;
  select * into r from nc_people where nick = p_nick;
  if found then
    if r.pin_hash <> crypt(p_pin, r.pin_hash) then raise exception 'wrong_pin'; end if;
  else
    if (select count(*) from nc_people) >= 60 then raise exception 'full'; end if;
    insert into nc_people(nick, pin_hash) values (p_nick, crypt(p_pin, gen_salt('bf', 6))) returning * into r;
  end if;
  return json_build_object('nick', r.nick, 'token', r.token);
end $$;

create or replace function public.nc_check(p_token uuid, p_key text, p_on boolean) returns void
language plpgsql security definer set search_path = public as $$
declare n text;
begin
  select nick into n from nc_people where token = p_token;
  if n is null then raise exception 'no_user'; end if;
  if p_on then insert into nc_checks(nick, key) values (n, p_key) on conflict do nothing;
  else delete from nc_checks where nick = n and key = p_key; end if;
end $$;

create or replace function public.nc_state(p_token uuid default null) returns json
language sql stable security definer set search_path = public as $$
  select json_build_object(
    'people', coalesce((select json_agg(json_build_object('nick', p.nick, 'done',
        coalesce((select json_object_agg(l, c) from (select substring(key from '^d[12]-[1-5]') l, count(*) c from nc_checks k where k.nick = p.nick group by 1) x), '{}'::json))
        order by p.joined_at) from nc_people p), '[]'::json),
    'mine', (select coalesce(json_agg(k.key) filter (where k.key is not null), '[]'::json) from nc_people p left join nc_checks k on k.nick = p.nick where p.token = p_token group by p.nick));
$$;

revoke all on function public.nc_join(text, text), public.nc_check(uuid, text, boolean), public.nc_state(uuid) from public;
grant execute on function public.nc_join(text, text), public.nc_check(uuid, text, boolean), public.nc_state(uuid) to anon;
