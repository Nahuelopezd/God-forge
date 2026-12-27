-- Avisos (la campana), fechas de partida y recordatorios.
create table public.citas (
  id uuid primary key default gen_random_uuid(),
  partida uuid not null references public.partidas(id) on delete cascade,
  cuando timestamptz not null,
  nota text not null default '' check (char_length(nota) <= 200),
  recordar int[] not null default '{1440,180}' check (cardinality(recordar) <= 4 and recordar <@ '{60,180,1440,2880}'::int[]),
  creada timestamptz not null default now()
);
create index citas_partida on public.citas(partida, cuando);
create table public.avisos (
  id uuid primary key default gen_random_uuid(),
  para uuid not null references auth.users(id) on delete cascade,
  partida uuid references public.partidas(id) on delete cascade,
  tipo text not null check (tipo in ('pj','miembro','sumado','mensaje','cita','cambio','cancelada','recordatorio')),
  clave text,
  datos jsonb not null default '{}',
  creado timestamptz not null default now(),
  leido timestamptz
);
create unique index avisos_clave on public.avisos(para, clave);
create index avisos_para on public.avisos(para, creado desc);
create index avisos_partida on public.avisos(partida);

alter table public.citas enable row level security;
alter table public.avisos enable row level security;
revoke all on public.citas, public.avisos from anon, authenticated;
grant select, insert, update, delete on public.citas to authenticated;
grant select, delete on public.avisos to authenticated;
grant update (leido) on public.avisos to authenticated;
create policy "ver las fechas de mi mesa" on public.citas for select to authenticated using (privado.es_dm(partida) or privado.es_miembro(partida));
create policy "poner fechas si dirijo" on public.citas for insert to authenticated with check (privado.es_dm(partida));
create policy "cambiar fechas si dirijo" on public.citas for update to authenticated using (privado.es_dm(partida)) with check (privado.es_dm(partida));
create policy "borrar fechas si dirijo" on public.citas for delete to authenticated using (privado.es_dm(partida));
create policy "ver mis avisos" on public.avisos for select to authenticated using (para = (select auth.uid()));
create policy "marcar mis avisos" on public.avisos for update to authenticated using (para = (select auth.uid())) with check (para = (select auth.uid()));
-- un recordatorio vigente no se borra: si no, la próxima consulta lo crearía otra vez
create policy "borrar mis avisos" on public.avisos for delete to authenticated using (para = (select auth.uid()) and (tipo <> 'recordatorio' or (datos->>'cuando')::timestamptz < now()));

-- Nadie escribe avisos a mano: salen de lo que pasa en la mesa. La misma clave no se repite, se renueva.
create function privado.avisa(p_para uuid, p_partida uuid, p_tipo text, p_clave text, p_datos jsonb) returns void language plpgsql security definer set search_path = '' as $$
declare m text;
begin
  select nombre into m from public.partidas where id = p_partida;
  if m is null or p_para is null then return; end if;
  insert into public.avisos(para, partida, tipo, clave, datos) values (p_para, p_partida, p_tipo, p_clave, p_datos || jsonb_build_object('mesa', m))
    on conflict (para, clave) do update set tipo = excluded.tipo, datos = excluded.datos, creado = now(), leido = null;
  delete from public.avisos where id in (select a.id from public.avisos a where a.para = p_para order by a.creado desc offset 200);
end $$;
create function privado.nombre(u uuid) returns text language sql stable security definer set search_path = '' as
$$ select coalesce((select nombre from public.perfiles where id = u), '') $$;

create function privado.al_enviar() returns trigger language plpgsql security definer set search_path = '' as $$
declare d uuid; k text := 'pj:' || new.partida || ':' || new.dueno || ':' || new.pj;
begin
  select dm into d from public.partidas where id = new.partida;
  if tg_op = 'UPDATE' and new.estado = 'recibido' then
    if old.estado = 'nuevo' then
      update public.avisos set leido = now() where para = d and clave = k and leido is null;
      if new.dueno <> d then perform privado.avisa(new.dueno, new.partida, 'sumado', 'su:' || new.partida || ':' || new.pj, jsonb_build_object('nombre', new.nombre, 'pj', new.pj)); end if;
    end if;
  elsif new.dueno <> d and (tg_op = 'INSERT' or new.enviado <> old.enviado) then
    perform privado.avisa(d, new.partida, 'pj', k, jsonb_build_object('nombre', new.nombre, 'de', privado.nombre(new.dueno), 'otra', tg_op = 'UPDATE'));
  end if;
  return null;
end $$;
create trigger avisa_envio after insert or update on public.envios for each row execute function privado.al_enviar();

create function privado.al_sumarse() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  perform privado.avisa((select dm from public.partidas where id = new.partida), new.partida, 'miembro', 'mi:' || new.partida || ':' || new.usuario, jsonb_build_object('de', privado.nombre(new.usuario)));
  return null;
end $$;
create trigger avisa_miembro after insert on public.miembros for each row execute function privado.al_sumarse();

create function privado.al_agendar() returns trigger language plpgsql security definer set search_path = '' as $$
declare c public.citas := case when tg_op = 'DELETE' then old else new end; t text := case tg_op when 'INSERT' then 'cita' when 'UPDATE' then 'cambio' else 'cancelada' end; u uuid;
begin
  if tg_op = 'UPDATE' and new.cuando = old.cuando and new.nota = old.nota then return null; end if;
  if tg_op <> 'INSERT' then delete from public.avisos where partida = c.partida and starts_with(clave, 'rec:' || c.id); end if;
  if c.cuando < now() then return null; end if;
  for u in select usuario from public.miembros where partida = c.partida loop
    perform privado.avisa(u, c.partida, t, 'cita:' || c.id, jsonb_build_object('cuando', c.cuando, 'nota', c.nota));
  end loop;
  return null;
end $$;
create trigger avisa_cita after insert or update or delete on public.citas for each row execute function privado.al_agendar();

create function privado.tope_citas() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  if (select count(*) from public.citas where partida = new.partida and cuando > now()) >= 30 then raise exception 'demasiadas fechas'; end if;
  return new;
end $$;
create trigger tope before insert on public.citas for each row execute function privado.tope_citas();

-- Recordatorios que ya tocan. Si pasaron varios, vale solo el más cercano a la partida.
create function privado.recordar(p_para uuid) returns void language plpgsql security definer set search_path = '' as $$
declare r record;
begin
  for r in select c.id, c.partida, c.cuando, c.nota, p.dm = p_para as dirige, (select min(x) from unnest(c.recordar) x where c.cuando - make_interval(mins => x) <= now()) as m
    from public.citas c join public.partidas p on p.id = c.partida
    where c.cuando > now() and c.cuando < now() + interval '2 days 1 hour' and (p.dm = p_para or exists (select 1 from public.miembros b where b.partida = p.id and b.usuario = p_para)) loop
    if r.m is not null and not exists (select 1 from public.avisos where para = p_para and clave = 'rec:' || r.id || ':' || r.m) then
      perform privado.avisa(p_para, r.partida, 'recordatorio', 'rec:' || r.id || ':' || r.m, jsonb_build_object('cuando', r.cuando, 'nota', r.nota, 'dirige', r.dirige));
    end if;
  end loop;
end $$;
create function public.mis_avisos() returns setof public.avisos language plpgsql security definer set search_path = '' as $$
declare yo uuid := auth.uid();
begin
  if yo is null then raise exception 'sin sesión'; end if;
  perform privado.recordar(yo);
  return query select * from public.avisos where para = yo order by creado desc limit 60;
end $$;
-- mensaje de quien dirige a toda su mesa
create function public.avisar_mesa(p_partida uuid, p_texto text) returns int language plpgsql security definer set search_path = '' as $$
declare u uuid; n int := 0; k text := 'msj:' || gen_random_uuid(); t text := btrim(p_texto);
begin
  if not privado.es_dm(p_partida) then raise exception 'solo quien dirige'; end if;
  if char_length(t) not between 1 and 300 then raise exception 'mensaje vacío o muy largo'; end if;
  if (select count(distinct clave) from public.avisos where partida = p_partida and tipo = 'mensaje' and creado > now() - interval '1 hour') >= 20 then raise exception 'demasiados avisos'; end if;
  for u in select usuario from public.miembros where partida = p_partida loop
    perform privado.avisa(u, p_partida, 'mensaje', k, jsonb_build_object('texto', t)); n := n + 1;
  end loop;
  return n;
end $$;
revoke all on function privado.avisa(uuid,uuid,text,text,jsonb), privado.nombre(uuid), privado.al_enviar(), privado.al_sumarse(), privado.al_agendar(), privado.tope_citas(), privado.recordar(uuid) from public, anon, authenticated;
revoke all on function public.mis_avisos(), public.avisar_mesa(uuid,text) from public, anon;
grant execute on function public.mis_avisos(), public.avisar_mesa(uuid,text) to authenticated;
