// Web Push sin dependencias: cifrado aes128gcm (RFC 8291 y 8188) y firma VAPID (RFC 8292). Anda igual en Deno y en Node.
const te = new TextEncoder(), S = crypto.subtle;
export const b64 = b => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
export const de64 = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const une = (...l) => { const o = new Uint8Array(l.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of l) { o.set(x, i); i += x.length } return o };
const EC = { name: 'ECDH', namedCurve: 'P-256' };
const hkdf = async (sal, ikm, info, n) => new Uint8Array(await S.deriveBits({ name: 'HKDF', hash: 'SHA-256', salt: sal, info }, await S.importKey('raw', ikm, 'HKDF', false, ['deriveBits']), n * 8));

export async function cifra(texto, p256dh, auth, par, sal) {
  const ua = de64(p256dh); par ??= await S.generateKey(EC, true, ['deriveBits']); sal ??= crypto.getRandomValues(new Uint8Array(16));
  const as = new Uint8Array(await S.exportKey('raw', par.publicKey));
  const ecdh = new Uint8Array(await S.deriveBits({ name: 'ECDH', public: await S.importKey('raw', ua, EC, false, []) }, par.privateKey, 256));
  const ikm = await hkdf(de64(auth), ecdh, une(te.encode('WebPush: info\0'), ua, as), 32);
  const cek = await hkdf(sal, ikm, te.encode('Content-Encoding: aes128gcm\0'), 16), iv = await hkdf(sal, ikm, te.encode('Content-Encoding: nonce\0'), 12);
  const c = new Uint8Array(await S.encrypt({ name: 'AES-GCM', iv }, await S.importKey('raw', cek, 'AES-GCM', false, ['encrypt']), une(te.encode(texto), new Uint8Array([2]))));
  return une(sal, new Uint8Array([0, 0, 16, 0, as.length]), as, c);
}
export async function claves() {
  const k = await S.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
  return { publica: b64(await S.exportKey('raw', k.publicKey)), privada: await S.exportKey('jwk', k.privateKey) };
}
export async function firma(endpoint, publica, privada, sub) {
  const k = await S.importKey('jwk', privada, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']), j = o => b64(te.encode(JSON.stringify(o)));
  const t = j({ typ: 'JWT', alg: 'ES256' }) + '.' + j({ aud: new URL(endpoint).origin, exp: Math.floor(Date.now() / 1000) + 12 * 3600, sub });
  return `vapid t=${t}.${b64(await S.sign({ name: 'ECDSA', hash: 'SHA-256' }, k, te.encode(t)))}, k=${publica}`;
}
