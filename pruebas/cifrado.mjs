// El cifrado contra el ejemplo oficial del RFC 8291, y la firma VAPID contra su clave pública.
import{cifra,claves,firma,b64,de64}from'../supabase/functions/empujar/cifrado.js';
const EC={name:'ECDH',namedCurve:'P-256'},pub='BP4z9KsN6nGRTbVYI_c7VJSPQTBtkgcy27mlmlMoZIIgDll6e3vCYLocInmYWAmS6TlzAC8wEqKK6PBru3jl7A8',x=de64(pub);
const jwk={kty:'EC',crv:'P-256',x:b64(x.slice(1,33)),y:b64(x.slice(33)),d:'yfWPiYE-n46HLnH0KqZOF1fJJU3MYrct3AELtAQ-oRw'};
const par={publicKey:await crypto.subtle.importKey('raw',x,EC,true,[]),privateKey:await crypto.subtle.importKey('jwk',jwk,EC,true,['deriveBits'])};
const r=b64(await cifra('When I grow up, I want to be a watermelon','BCVxsr7N_eNgVRqvHtD0zTZsEc6-VV-JvLexhqUzORcxaOzi6-AYWXvTBHm4bjyPjs7Vd8pZGH6SRpkNtoIAiw4','BTBZMqHH6r4Tts7J_aSIgg',par,de64('DGv6ra1nlYgDCS1FRnbzlw')));
console.log('RFC 8291:',r==='DGv6ra1nlYgDCS1FRnbzlwAAEABBBP4z9KsN6nGRTbVYI_c7VJSPQTBtkgcy27mlmlMoZIIgDll6e3vCYLocInmYWAmS6TlzAC8wEqKK6PBru3jl7A_yl95bQpu6cVPTpK4Mqgkf1CXztLVBSt2Ks3oZwbuwXPXLWyouBWLVWGNWQexSgSxsj_Qulcy4a-fN');
const k=await claves(),f=await firma('https://fcm.googleapis.com/x/y',k.publica,k.privada,'https://a.b/'),[h,c,s]=f.match(/t=([^,]+)/)[1].split('.');
console.log('VAPID:',await crypto.subtle.verify({name:'ECDSA',hash:'SHA-256'},await crypto.subtle.importKey('raw',de64(k.publica),{name:'ECDSA',namedCurve:'P-256'},false,['verify']),de64(s),new TextEncoder().encode(h+'.'+c)),Buffer.from(c,'base64url').toString());
