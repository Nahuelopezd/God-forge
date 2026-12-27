// Manda al teléfono los avisos pendientes. La llama la base (privado.empujar) con un secreto que vive solo ahí.
import { cifra, claves, firma } from './cifrado.js';
const URL_ = Deno.env.get('SUPABASE_URL')!, LL = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY') || JSON.parse(Deno.env.get('SUPABASE_SECRET_KEYS') || '{}').default;
const SITIO = 'https://nahuelopezd.github.io/God-forge/';
const rpc = async (f: string, a: unknown) => {
  const r = await fetch(`${URL_}/rest/v1/rpc/${f}`, { method: 'POST', headers: { 'content-type': 'application/json', apikey: LL, ...(LL.startsWith('eyJ') ? { authorization: `Bearer ${LL}` } : {}) }, body: JSON.stringify(a) });
  if (!r.ok) throw new Error(`${f} ${r.status} ${(await r.text()).slice(0, 200)}`);
  return r.status === 204 ? null : r.json();
};
Deno.serve(async req => {
  const p_secreto = req.headers.get('x-secreto') || '';
  if (req.method !== 'POST' || !/^[0-9a-f]{64}$/.test(p_secreto)) return new Response('no', { status: 401 });
  try {
    let k = await rpc('empuje_claves', { p_secreto });
    if (!k.publica) { const n = await claves(); k = await rpc('empuje_claves', { p_secreto, p_publica: n.publica, p_privada: n.privada }) }
    const cola = await rpc('empuje_cola', { p_secreto }), muertos: string[] = [], falla: string[] = []; let ok = 0;
    await Promise.all(cola.map(async (x: any) => {
      try {
        const r = await fetch(x.endpoint, { method: 'POST', redirect: 'error', signal: AbortSignal.timeout(10000), body: await cifra(JSON.stringify(x.aviso), x.p256dh, x.auth),
          headers: { authorization: await firma(x.endpoint, k.publica, k.privada, SITIO), 'content-encoding': 'aes128gcm', 'content-type': 'application/octet-stream', ttl: '21600', urgency: 'high' } });
        if (r.ok) ok++; else { if (r.status === 404 || r.status === 410) muertos.push(x.dispositivo); falla.push(`${new URL(x.endpoint).host} ${r.status} ${(await r.text()).slice(0, 120)}`) }
      } catch (e) { falla.push(String(e).slice(0, 120)) }
    }));
    if (muertos.length) await rpc('empuje_baja', { p_secreto, p_ids: muertos });
    if (falla.length) console.error('sin entregar', falla);
    return Response.json({ ok, falla: falla.length, bajas: muertos.length });
  } catch (e) { console.error(String(e)); return new Response('error', { status: 500 }) }
});
