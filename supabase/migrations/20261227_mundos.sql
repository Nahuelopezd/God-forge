-- El mundo de cada partida: fichas, registros, sesión en vivo y ajustes. Solo lo ve quien la dirige.
create table public.fichas (
  partida uuid not null references public.partidas(id) on delete cascade,
  col text not null check (col in ('entries','logs','state','games')),
  id text not null check (id ~ '^[A-Za-z0-9_-]{1,80}$'),
  data jsonb not null check (jsonb_typeof(data) = 'object' and octet_length(data::text) <= 200000),
  upd timestamptz not null default clock_timestamp(),
  primary key (partida, col, id)
);
alter table public.fichas enable row level security;
revoke all on public.fichas from anon, authenticated;
grant select, insert, update, delete on public.fichas to authenticated;
create policy "el mundo que dirijo" on public.fichas for all to authenticated using (privado.es_dm(partida)) with check (privado.es_dm(partida));

-- la hora la pone la base, para que cada dispositivo sepa qué cambió; y hay un tope por partida
create function privado.sello() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  new.upd := clock_timestamp();
  if tg_op = 'INSERT' and (select count(*) from public.fichas where partida = new.partida) >= 5000 then raise exception 'mundo lleno'; end if;
  return new;
end $$;
create trigger sello before insert or update on public.fichas for each row execute function privado.sello();
revoke all on function privado.sello() from public, anon, authenticated;

-- crear una partida con el id elegido en el dispositivo, para poder empezar a escribir enseguida
create function public.crear_partida(p_nombre text, p_sys text, p_id uuid) returns public.partidas language plpgsql security definer set search_path = '' as $$
declare r public.partidas; yo uuid := auth.uid();
begin
  if yo is null then raise exception 'sin sesión'; end if;
  select * into r from public.partidas where id = p_id and dm = yo;
  if r.id is not null then return r; end if;
  if (select count(*) from public.partidas where dm = yo) >= 50 then raise exception 'demasiadas partidas'; end if;
  insert into public.partidas(id, dm, nombre, sys, codigo) values (p_id, yo, btrim(p_nombre), p_sys, privado.codigo()) returning * into r;
  return r;
end $$;
revoke all on function public.crear_partida(text, text, uuid) from public, anon;
grant execute on function public.crear_partida(text, text, uuid) to authenticated;
