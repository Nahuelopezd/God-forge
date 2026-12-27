/* Recibe las notificaciones con la web cerrada. No guarda páginas: todo se sigue bajando de la red. */
importScripts('js/avisos.js');
addEventListener('install',()=>skipWaiting());
addEventListener('activate',e=>e.waitUntil(clients.claim()));
addEventListener('push',e=>{let a={};try{a=e.data.json()}catch{}
 const[t,x]=GF_TX.dice(a);
 e.waitUntil(Promise.all([registration.showNotification(t,{body:x,tag:a.clave||'aviso',renotify:true,icon:'img/icono-192.png',badge:'img/insignia.png',lang:'es-AR',data:{va:GF_TX.va(a)||'./'}}),a.n&&navigator.setAppBadge?.(a.n).catch(()=>{})]))});
addEventListener('notificationclick',e=>{e.notification.close();const u=new URL(e.notification.data?.va||'./',registration.scope).href;
 e.waitUntil((async()=>{const l=await clients.matchAll({type:'window',includeUncontrolled:true}),c=l.find(w=>w.url===u)||l.find(w=>w.url.startsWith(registration.scope));
  if(c)try{await c.focus();if(c.url!==u)await c.navigate(u);return}catch{}
  return clients.openWindow(u)})())});
