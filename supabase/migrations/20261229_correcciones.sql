-- Quien dirige devuelve un personaje para corregir. El pedido vive en el envío y se cierra cuando el jugador lo manda de nuevo.
alter table public.envios add column pedido text check (char_length(pedido) between 1 and 1500), add column pedido_el timestamptz;
alter table public.avisos drop constraint avisos_tipo_check, add constraint avisos_tipo_check check (tipo in ('pj','miembro','sumado','mensaje','cita','cambio','cancelada','recordatorio','corregir'));

create or replace function privado.al_enviar() returns trigger language plpgsql security definer set search_path = '' as $$
declare d uuid; k text := 'pj:' || new.partida || ':' || new.dueno || ':' || new.pj; c text := 'co:' || new.partida || ':' || new.pj;
begin
  select dm into d from public.partidas where id = new.partida;
  if tg_op = 'UPDATE' then
    if new.pedido is null and old.pedido is not null then delete from public.avisos where para = new.dueno and clave = c;
    elsif new.pedido is distinct from old.pedido then
      update public.avisos set leido = now() where para = d and clave = k and leido is null;
      if new.dueno <> d then perform privado.avisa(new.dueno, new.partida, 'corregir', c, jsonb_build_object('nombre', new.nombre, 'pj', new.pj, 'texto', new.pedido)); end if;
    end if;
  end if;
  if tg_op = 'UPDATE' and new.estado = 'recibido' then
    if old.estado = 'nuevo' then
      update public.avisos set leido = now() where para = d and clave = k and leido is null;
      if new.dueno <> d then perform privado.avisa(new.dueno, new.partida, 'sumado', 'su:' || new.partida || ':' || new.pj, jsonb_build_object('nombre', new.nombre, 'pj', new.pj)); end if;
    end if;
  elsif new.dueno <> d and (tg_op = 'INSERT' or new.enviado <> old.enviado) then
    perform privado.avisa(d, new.partida, 'pj', k, jsonb_build_object('nombre', new.nombre, 'de', privado.nombre(new.dueno), 'otra', tg_op = 'UPDATE', 'corrigio', tg_op = 'UPDATE' and old.pedido is not null));
  end if;
  return null;
end $$;

create or replace function public.enviar_personaje(p_partida uuid, p_pj text) returns timestamptz language plpgsql security definer set search_path = '' as $$
declare yo uuid := auth.uid(); q public.personajes; s text; t timestamptz := now();
begin
  if yo is null then raise exception 'sin sesión'; end if;
  if not (privado.es_miembro(p_partida) or privado.es_dm(p_partida)) then raise exception 'no estás en esa partida'; end if;
  select * into q from public.personajes where dueno = yo and id = p_pj;
  if q.id is null then raise exception 'no existe el personaje'; end if;
  select sys into s from public.partidas where id = p_partida;
  if s <> q.sys then raise exception 'otro sistema'; end if;
  insert into public.envios(partida, dueno, pj, nombre, data, estado, enviado) values (p_partida, yo, q.id, q.nombre, q.data, 'nuevo', t)
    on conflict (partida, dueno, pj) do update set nombre = excluded.nombre, data = excluded.data, estado = 'nuevo', enviado = t, pedido = null, pedido_el = null;
  return t;
end $$;

-- sin texto, retira el pedido
create function public.pedir_correccion(p_partida uuid, p_dueno uuid, p_pj text, p_texto text) returns void language plpgsql security definer set search_path = '' as $$
declare t text := nullif(btrim(p_texto), '');
begin
  if not privado.es_dm(p_partida) then raise exception 'solo quien dirige'; end if;
  if char_length(t) > 1500 then raise exception 'pedido muy largo'; end if;
  update public.envios set pedido = t, pedido_el = case when t is null then null else now() end where partida = p_partida and dueno = p_dueno and pj = p_pj;
  if not found then raise exception 'no existe el envío'; end if;
end $$;
revoke all on function public.pedir_correccion(uuid,uuid,text,text) from public, anon;
grant execute on function public.pedir_correccion(uuid,uuid,text,text) to authenticated;
