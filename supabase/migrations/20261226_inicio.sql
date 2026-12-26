-- God Forge: cuentas, personajes, partidas y envíos al DM.
create schema if not exists privado;
revoke all on schema privado from public, anon;
grant usage on schema privado to authenticated;

create table public.perfiles (
  id uuid primary key references auth.users(id) on delete cascade,
  nombre text not null default '' check (char_length(nombre) <= 60),
  creado timestamptz not null default now()
);
create table public.personajes (
  dueno uuid not null default auth.uid() references auth.users(id) on delete cascade,
  id text not null check (id ~ '^pj-[A-Za-z0-9_-]{1,30}$'),
  sys text not null check (sys in ('dnd5','leyenda','pbta','dagger','libre')),
  nombre text not null default '' check (char_length(nombre) <= 200),
  data jsonb not null check (jsonb_typeof(data) = 'object' and octet_length(data::text) <= 200000),
  upd bigint not null default 0,
  primary key (dueno, id)
);
create table public.partidas (
  id uuid primary key default gen_random_uuid(),
  dm uuid not null default auth.uid() references auth.users(id) on delete cascade,
  nombre text not null check (char_length(btrim(nombre)) between 1 and 80),
  sys text not null check (sys in ('dnd5','leyenda','pbta','dagger','libre')),
  codigo text not null unique,
  creada timestamptz not null default now()
);
create index partidas_dm on public.partidas(dm);
create table public.miembros (
  partida uuid not null references public.partidas(id) on delete cascade,
  usuario uuid not null references auth.users(id) on delete cascade,
  desde timestamptz not null default now(),
  primary key (partida, usuario)
);
create index miembros_usuario on public.miembros(usuario);
create table public.envios (
  partida uuid not null references public.partidas(id) on delete cascade,
  dueno uuid not null references auth.users(id) on delete cascade,
  pj text not null,
  nombre text not null default '',
  data jsonb not null check (jsonb_typeof(data) = 'object' and octet_length(data::text) <= 200000),
  estado text not null default 'nuevo' check (estado in ('nuevo','recibido')),
  enviado timestamptz not null default now(),
  primary key (partida, dueno, pj)
);
create index envios_dueno on public.envios(dueno);

-- ayudas para los permisos: evitan que una política se llame a sí misma
create function privado.es_dm(p uuid) returns boolean language sql stable security definer set search_path = '' as
$$ select exists (select 1 from public.partidas where id = p and dm = (select auth.uid())) $$;
create function privado.es_miembro(p uuid) returns boolean language sql stable security definer set search_path = '' as
$$ select exists (select 1 from public.miembros where partida = p and usuario = (select auth.uid())) $$;
create function privado.comparte(u uuid) returns boolean language sql stable security definer set search_path = '' as
$$ select exists (select 1 from public.partidas p left join public.miembros m on m.partida = p.id
   where (p.dm = (select auth.uid()) and m.usuario = u)
      or (p.dm = u and exists (select 1 from public.miembros x where x.partida = p.id and x.usuario = (select auth.uid())))) $$;
create function privado.codigo() returns text language sql volatile set search_path = '' as
$$ select string_agg(substr('ABCDEFGHJKMNPQRSTUVWXYZ23456789', 1 + get_byte(b, i) % 31, 1), '') from (select extensions.gen_random_bytes(8) b) x, generate_series(0, 7) i $$;
revoke all on all functions in schema privado from public, anon;
grant execute on function privado.es_dm(uuid), privado.es_miembro(uuid), privado.comparte(uuid) to authenticated;

alter table public.perfiles enable row level security;
alter table public.personajes enable row level security;
alter table public.partidas enable row level security;
alter table public.miembros enable row level security;
alter table public.envios enable row level security;
revoke all on public.perfiles, public.personajes, public.partidas, public.miembros, public.envios from anon, authenticated;
grant select, insert, update on public.perfiles to authenticated;
grant select, insert, update, delete on public.personajes to authenticated;
grant select, delete on public.partidas to authenticated;
grant update (nombre) on public.partidas to authenticated;
grant select, delete on public.miembros to authenticated;
grant select, delete on public.envios to authenticated;

create policy "ver mi perfil y el de mi mesa" on public.perfiles for select to authenticated using (id = (select auth.uid()) or privado.comparte(id));
create policy "crear mi perfil" on public.perfiles for insert to authenticated with check (id = (select auth.uid()));
create policy "cambiar mi perfil" on public.perfiles for update to authenticated using (id = (select auth.uid())) with check (id = (select auth.uid()));
create policy "mis personajes" on public.personajes for all to authenticated using (dueno = (select auth.uid())) with check (dueno = (select auth.uid()));
create policy "ver mis partidas" on public.partidas for select to authenticated using (dm = (select auth.uid()) or privado.es_miembro(id));
create policy "renombrar la partida que dirijo" on public.partidas for update to authenticated using (dm = (select auth.uid())) with check (dm = (select auth.uid()));
create policy "borrar la partida que dirijo" on public.partidas for delete to authenticated using (dm = (select auth.uid()));
create policy "ver quién está" on public.miembros for select to authenticated using (usuario = (select auth.uid()) or privado.es_dm(partida));
create policy "irme, o sacar a alguien" on public.miembros for delete to authenticated using (usuario = (select auth.uid()) or privado.es_dm(partida));
create policy "ver lo que envié o recibí" on public.envios for select to authenticated using (dueno = (select auth.uid()) or privado.es_dm(partida));
create policy "retirar un envío" on public.envios for delete to authenticated using (dueno = (select auth.uid()) or privado.es_dm(partida));

-- acciones
create function public.crear_partida(p_nombre text, p_sys text) returns public.partidas language plpgsql security definer set search_path = '' as $$
declare r public.partidas; yo uuid := auth.uid();
begin
  if yo is null then raise exception 'sin sesión'; end if;
  if (select count(*) from public.partidas where dm = yo) >= 50 then raise exception 'demasiadas partidas'; end if;
  insert into public.partidas(dm, nombre, sys, codigo) values (yo, btrim(p_nombre), p_sys, privado.codigo()) returning * into r;
  return r;
end $$;
create function public.ver_invitacion(p_codigo text) returns table (nombre text, sys text) language sql stable security definer set search_path = '' as
$$ select p.nombre, p.sys from public.partidas p where p.codigo = upper(btrim(p_codigo)) $$;
create function public.unirme(p_codigo text) returns uuid language plpgsql security definer set search_path = '' as $$
declare v uuid; d uuid; yo uuid := auth.uid();
begin
  if yo is null then raise exception 'sin sesión'; end if;
  select id, dm into v, d from public.partidas where codigo = upper(btrim(p_codigo));
  if v is null then raise exception 'no existe'; end if;
  if d <> yo then insert into public.miembros(partida, usuario) values (v, yo) on conflict do nothing; end if;
  return v;
end $$;
create function public.enviar_personaje(p_partida uuid, p_pj text) returns timestamptz language plpgsql security definer set search_path = '' as $$
declare yo uuid := auth.uid(); q public.personajes; s text; t timestamptz := now();
begin
  if yo is null then raise exception 'sin sesión'; end if;
  if not (privado.es_miembro(p_partida) or privado.es_dm(p_partida)) then raise exception 'no estás en esa partida'; end if;
  select * into q from public.personajes where dueno = yo and id = p_pj;
  if q.id is null then raise exception 'no existe el personaje'; end if;
  select sys into s from public.partidas where id = p_partida;
  if s <> q.sys then raise exception 'otro sistema'; end if;
  insert into public.envios(partida, dueno, pj, nombre, data, estado, enviado) values (p_partida, yo, q.id, q.nombre, q.data, 'nuevo', t)
    on conflict (partida, dueno, pj) do update set nombre = excluded.nombre, data = excluded.data, estado = 'nuevo', enviado = t;
  return t;
end $$;
create function public.marcar_envio(p_partida uuid, p_dueno uuid, p_pj text, p_estado text) returns void language plpgsql security definer set search_path = '' as $$
begin
  if not privado.es_dm(p_partida) then raise exception 'solo quien dirige'; end if;
  update public.envios set estado = p_estado where partida = p_partida and dueno = p_dueno and pj = p_pj;
end $$;
create function public.borrar_mi_cuenta() returns void language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'sin sesión'; end if;
  delete from auth.users where id = auth.uid();
end $$;
revoke all on function public.crear_partida(text,text), public.ver_invitacion(text), public.unirme(text), public.enviar_personaje(uuid,text), public.marcar_envio(uuid,uuid,text,text), public.borrar_mi_cuenta() from public, anon;
grant execute on function public.crear_partida(text,text), public.ver_invitacion(text), public.unirme(text), public.enviar_personaje(uuid,text), public.marcar_envio(uuid,uuid,text,text), public.borrar_mi_cuenta() to authenticated;
-- antes de tener cuenta, quien recibe el link ve solo el nombre y el sistema de la partida
grant execute on function public.ver_invitacion(text) to anon;

-- tope de personajes por cuenta
create function privado.tope() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  if (select count(*) from public.personajes where dueno = new.dueno) >= 200 then raise exception 'llegaste al máximo de personajes'; end if;
  return new;
end $$;
create trigger tope before insert on public.personajes for each row execute function privado.tope();
revoke all on function privado.tope() from public, anon, authenticated;
