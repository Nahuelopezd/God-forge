// sw.js fuera del navegador: qué notificación arma y adónde lleva el toque.
import vm from'vm';import fs from'fs';process.env.TZ='America/Argentina/Cordoba';
const ev={},vis=[],L=n=>fs.readFileSync(new URL('../'+n,import.meta.url),'utf8');let abre=[],ventanas=[];
const s={console,Date,Math,URL,Promise,JSON,registration:{scope:'https://x.io/God-forge/',showNotification:async(t,o)=>vis.push([t,o.body,o.data.va,o.tag])},navigator:{setAppBadge:async n=>vis.push(['insignia',n])},clients:{claim(){},matchAll:async()=>ventanas,openWindow:async u=>abre.push(u)},skipWaiting(){},addEventListener:(n,f)=>ev[n]=f};
s.self=s;s.importScripts=f=>vm.runInContext(L(f),s);vm.createContext(s);vm.runInContext(L('sw.js'),s);
const push=async a=>{let p;ev.push({data:a?{json:()=>a}:null,waitUntil:x=>p=x});await p},toca=async va=>{let p;ev.notificationclick({notification:{close(){},data:{va}},waitUntil:x=>p=x});await p};
const d={mesa:'Astra Synestra',nombre:'Feidon Row',de:'Nehuén'},c=new Date(Date.now()+18e4*60).toISOString();
await push({tipo:'prueba',clave:'prueba',datos:{}});await push({tipo:'recordatorio',clave:'rec:1',partida:'abc',n:2,datos:{...d,cuando:c,nota:'En lo de Ana'}});await push({tipo:'pj',clave:'pj:1',partida:'abc',datos:{...d,otra:true,corrigio:true}});await push({tipo:'corregir',clave:'co:1',partida:'abc',datos:{...d,texto:'Faltan 2 hechizos.'}});await push(null);
vis.forEach(v=>console.log(JSON.stringify(v)));
await toca('dirigir.html#mundo-abc');ventanas=[{url:'https://x.io/God-forge/#wiki',focus:async()=>abre.push('foco'),navigate:async u=>abre.push('va a '+u)}];await toca('./#partida-abc');console.log(abre);
