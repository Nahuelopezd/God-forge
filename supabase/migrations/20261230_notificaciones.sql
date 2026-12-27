-- Notificaciones al teléfono (Web Push). Las claves se crean solas adentro de la base y no salen de ahí.
create extension if not exists pg_net with schema extensions;
create extension if not exists pg_cron;

create table public.dispositivos (
  id uuid primary key default gen_random_uuid(),
  usuario uuid not null references auth.users(id) on delete cascade,
  -- solo servicios de notificaciones conocidos: la función no llama a cualquier dirección
  endpoint text not null unique check (char_length(endpoint) <= 1000 and endpoint ~ '^https://(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|([a-z0-9-]+\.)+push\.apple\.com|([a-z0-9-]+\.)+notify\.windows\.com)/'),
  p256dh text not null check (p256dh ~ '^[A-Za-z0-9_-]{87}$'),
  auth text not null check (auth ~ '^[A-Za-z0-9_-]{22}$'),
  probar boolean not null default false,
  probado timestamptz,
  creado timestamptz not null default now()
);
create index dispositivos_usuario on public.dispositivos(usuario);
alter table public.dispositivos enable row level security;
revoke all on public.dispositivos from anon, authenticated;
grant select (id, usuario, endpoint, creado), delete on public.dispositivos to authenticated;
create policy "ver mis dispositivos" on public.dispositivos for select to authenticated using (usuario = (select auth.uid()));
create policy "borrar mis dispositivos" on public.dispositivos for delete to authenticated using (usuario = (select auth.uid()));

create table privado.empuje (
  uno boolean primary key default true check (uno),
  url text not null,
  secreto text not null default encode(extensions.gen_random_bytes(32), 'hex'),
  publica text,
  privada jsonb
);
alter table privado.empuje enable row level security;
revoke all on privado.empuje from public, anon, authenticated;
insert into privado.empuje(url) values ('https://cmchrtbymgcprsopkvfw.supabase.co/functions/v1/empujar');

alter table public.avisos add column empujado timestamptz;
create or replace function privado.avisa(p_para uuid, p_partida uuid, p_tipo text, p_clave text, p_datos jsonb) returns void language plpgsql security definer set search_path = '' as $$
declare m text;
begin
  select nombre into m from public.partidas where id = p_partida;
  if m is null or p_para is null then return; end if;
  insert into public.avisos(para, partida, tipo, clave, datos) values (p_para, p_partida, p_tipo, p_clave, p_datos || jsonb_build_object('mesa', m))
    on conflict (para, clave) do update set tipo = excluded.tipo, datos = excluded.datos, creado = now(), leido = null, empujado = null;
  delete from public.avisos where id in (select a.id from public.avisos a where a.para = p_para order by a.creado desc offset 200);
end $$;

-- le toca el timbre a la función; si falla, el aviso queda igual en la campana
create function privado.empujar() returns void language plpgsql security definer set search_path = '' as $$
declare e privado.empuje;
begin
  select * into e from privado.empuje;
  perform net.http_post(url := e.url, body := '{}'::jsonb, headers := jsonb_build_object('content-type', 'application/json', 'x-secreto', e.secreto), timeout_milliseconds := 20000);
exception when others then raise warning 'empujar: %', sqlerrm;
end $$;
create function privado.al_avisar() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  if exists (select 1 from public.dispositivos where usuario = new.para) then perform privado.empujar(); end if;
  return null;
end $$;
create trigger empuja after insert or update of creado on public.avisos for each row execute function privado.al_avisar();

create function public.clave_empuje() returns text language sql stable security definer set search_path = '' as $$ select publica from privado.empuje $$;
-- un teléfono pertenece a la última cuenta que lo activó; hasta 10 por persona
create function public.alta_dispositivo(p_endpoint text, p_p256dh text, p_auth text, p_probar boolean) returns void language plpgsql security definer set search_path = '' as $$
declare yo uuid := auth.uid(); d uuid;
begin
  if yo is null then raise exception 'sin sesión'; end if;
  insert into public.dispositivos as x (usuario, endpoint, p256dh, auth) values (yo, p_endpoint, p_p256dh, p_auth)
    on conflict (endpoint) do update set usuario = yo, p256dh = excluded.p256dh, auth = excluded.auth returning x.id into d;
  delete from public.dispositivos where id in (select x.id from public.dispositivos x where x.usuario = yo and x.id <> d order by x.creado desc offset 9);
  if p_probar then
    if (select count(*) from public.dispositivos where usuario = yo and probado > now() - interval '15 seconds') > 0 then raise exception 'demasiados'; end if;
    update public.dispositivos set probar = true, probado = now() where id = d;
    perform privado.empujar();
  end if;
end $$;

-- lo que usa la función «empujar»: solo con la llave de servicio y el secreto
create function privado.vale(s text) returns void language plpgsql stable security definer set search_path = '' as $$
begin if s is null or s is distinct from (select secreto from privado.empuje) then raise exception 'no autorizado'; end if; end $$;
create function public.empuje_claves(p_secreto text, p_publica text default null, p_privada jsonb default null) returns jsonb language plpgsql security definer set search_path = '' as $$
begin
  perform privado.vale(p_secreto);
  if p_publica is not null then update privado.empuje set publica = p_publica, privada = p_privada where publica is null; end if;
  return (select jsonb_build_object('publica', publica, 'privada', privada) from privado.empuje);
end $$;
create function public.empuje_cola(p_secreto text) returns table(dispositivo uuid, endpoint text, p256dh text, auth text, aviso jsonb) language plpgsql security definer set search_path = '' as $$
#variable_conflict use_column
begin
  perform privado.vale(p_secreto);
  return query
  with toca as (select id from public.avisos where empujado is null and creado > now() - interval '6 hours' for update skip locked),
       van as (update public.avisos a set empujado = now() from toca where a.id = toca.id returning a.*),
       pru as (update public.dispositivos p set probar = false from (select id from public.dispositivos where probar for update skip locked) t where p.id = t.id returning p.*)
  select d.id, d.endpoint, d.p256dh, d.auth, jsonb_build_object('tipo', v.tipo, 'partida', v.partida, 'clave', v.clave, 'datos', case when v.datos ? 'texto' then v.datos || jsonb_build_object('texto', left(v.datos->>'texto', 400)) else v.datos end,
         'n', (select count(*) from public.avisos s where s.para = v.para and s.leido is null))
    from van v join public.dispositivos d on d.usuario = v.para where v.leido is null
  union all
  select pru.id, pru.endpoint, pru.p256dh, pru.auth, '{"tipo":"prueba","clave":"prueba","datos":{}}'::jsonb from pru;
end $$;
create function public.empuje_baja(p_secreto text, p_ids uuid[]) returns void language plpgsql security definer set search_path = '' as $$
begin perform privado.vale(p_secreto); delete from public.dispositivos where id = any(p_ids); end $$;

-- cada 5 minutos: recordatorios de quien tiene teléfono, y lo que haya quedado sin mandar
create function privado.ronda() returns void language plpgsql security definer set search_path = '' as $$
declare u uuid;
begin
  for u in select distinct d.usuario from public.dispositivos d where exists (select 1 from public.citas c join public.partidas p on p.id = c.partida
      where c.cuando between now() and now() + interval '2 days 1 hour' and (p.dm = d.usuario or exists (select 1 from public.miembros m where m.partida = p.id and m.usuario = d.usuario))) loop
    perform privado.recordar(u);
  end loop;
  if exists (select 1 from public.avisos a join public.dispositivos d on d.usuario = a.para where a.empujado is null and a.leido is null and a.creado between now() - interval '6 hours' and now() - interval '1 minute') then perform privado.empujar(); end if;
end $$;

revoke all on function privado.empujar(), privado.al_avisar(), privado.vale(text), privado.ronda() from public, anon, authenticated;
revoke all on function public.clave_empuje(), public.alta_dispositivo(text,text,text,boolean), public.empuje_claves(text,text,jsonb), public.empuje_cola(text), public.empuje_baja(text,uuid[]) from public, anon, authenticated;
grant execute on function public.clave_empuje(), public.alta_dispositivo(text,text,text,boolean) to authenticated;
grant execute on function public.empuje_claves(text,text,jsonb), public.empuje_cola(text), public.empuje_baja(text,uuid[]) to service_role;

select cron.schedule('avisos', '*/5 * * * *', 'select privado.ronda()');
select cron.schedule('avisos-limpieza', '17 7 * * 0', $$delete from cron.job_run_details where end_time < now() - interval '7 days'$$);
