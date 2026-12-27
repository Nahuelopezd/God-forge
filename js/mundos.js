/* Los mundos de quien dirige, para dirigir.html. Cada partida tiene su mundo en la tabla «fichas».
   Se guarda primero en el navegador y después sube, así una sesión no se corta si falla la conexión.
   Imita la base que usaba el gestor: doc(ruta).set, .delete, .onSnapshot y collection(nombre).onSnapshot. */
{
const C=window.GF_CONFIG,ls=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch{return d}},sv=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));return true}catch{return false}};
let sb,u,K,KD,P=[],F={},D={},lleno=false,visto=false,n=0,estado='',avisar=()=>{},rel=null;
const oyC={},oyD={},UU=/^[0-9a-f-]{36}$/,copia=o=>JSON.parse(JSON.stringify(o));
const salvar=()=>{const a=sv(K,{P,F}),b=sv(KD,D);if(!(a&&b)&&!lleno){lleno=true;avisar('lleno')}};
const pon=s=>{if(s===estado)return;estado=s;avisar(s)};
const er=e=>Object.assign(Error(e?.message||''),{code:e?.code||''}),q=async p=>{const{data,error}=await p;if(error)throw er(error);return data};
const red=e=>!e.code&&!/uuid|violates|permission|sin sesión|demasiad|lleno/i.test(e.message);
/* lectura */
const juegos=()=>P.map(p=>({id:p.id,data:()=>({name:p.nombre,sys:p.sys,created:Date.parse(p.creada)||0,...copia(F['games/'+p.id]?.d||{})})}));
const docs=c=>c==='games'?juegos():Object.keys(F).filter(k=>k.startsWith(c+'/')).map(k=>({id:k.slice(c.length+1),data:()=>copia(F[k].d)}));
const di=(o,l)=>{for(const f of l||[])f(o)};
const emite=cs=>{for(const c of cs){di({docs:docs(c),metadata:{}},oyC[c]);for(const r in oyD)if(r.startsWith(c+'/'))uno(r)}};
const uno=(r,f)=>di({exists:!!F[r],data:()=>F[r]&&copia(F[r].d),metadata:{}},f?[f]:oyD[r]);
/* escritura */
const marca=(r,x)=>{D[r]={...x,v:++n+'.'+Date.now()}};
const deQuien=(r,d)=>{const[c,id]=r.split('/');return c==='entries'?d?.c||F[r]?.p:c==='logs'?F['entries/'+id]?.p||F[r]?.p:c==='state'?id.replace(/^live-/,''):id};
function poner(r,d){const[c,id]=r.split('/');
 if(c==='games'){const{name,sys,created,...x}=d,p=P.find(y=>y.id===id);if(!p){P.push({id,nombre:name,sys,creada:new Date().toISOString(),pend:1});marca('partida/'+id,{})}else if(p.nombre!==name){p.nombre=name;marca('partida/'+id,{})}F[r]={p:id,d:x,u:F[r]?.u}}
 else F[r]={p:deQuien(r,d),d:copia(d),u:F[r]?.u};
 marca(r,{p:F[r].p});salvar();pronto(700)}
function sacar(r){const[c,id]=r.split('/');
 if(c==='games'){P=P.filter(p=>p.id!==id);for(const k in F)if(F[k].p===id)delete F[k];for(const k in D)if(D[k].p===id)delete D[k];marca('partida/'+id,{x:1})}
 else{const p=deQuien(r);delete F[r];if(!p||!P.some(y=>y.id===p))return salvar();marca(r,{p,x:1})}
 salvar();pronto(300)}
/* subir: primero las partidas nuevas, después las fichas en tandas */
let cola=Promise.resolve();const fila=f=>cola=cola.then(f,f);
const pronto=ms=>{clearTimeout(rel);rel=setTimeout(()=>fila(subir),ms)};
const listo=(r,v)=>{if(D[r]?.v===v)delete D[r]};
async function subir(){if(!Object.keys(D).length)return pon('al día');pon('subiendo');const foto={...D};
 try{
  for(const r in foto)if(r.startsWith('partida/')){const id=r.slice(8),p=P.find(y=>y.id===id);if(foto[r].x)await q(sb.from('partidas').delete().eq('id',id));else if(p?.pend){const z=await q(sb.rpc('crear_partida',{p_nombre:p.nombre,p_sys:p.sys,p_id:id}));Object.assign(p,{codigo:z.codigo,creada:z.creada});delete p.pend}else if(p)await q(sb.from('partidas').update({nombre:p.nombre}).eq('id',id));listo(r,foto[r].v);salvar()}
  const sube=[];for(const r in foto){if(r.startsWith('partida/'))continue;const[c,id]=r.split('/'),x=foto[r];if(x.x||!F[r]){await q(sb.from('fichas').delete().eq('partida',x.p).eq('col',c).eq('id',id));listo(r,x.v)}else sube.push([r,x.v,{partida:x.p,col:c,id,data:F[r].d}])}
  const manda=async l=>{const z=await q(sb.from('fichas').upsert(l.map(x=>x[2])).select('col,id,upd'));for(const x of z)if(F[x.col+'/'+x.id])F[x.col+'/'+x.id].u=x.upd;for(const x of l)listo(x[0],x[1])};
  let mal=0;for(let i=0;i<sube.length;i+=40){const l=sube.slice(i,i+40);try{await manda(l)}catch(e){if(red(e))throw e;for(const x of l)try{await manda([x])}catch(e2){if(red(e2))throw e2;if(e2.code==='42501'||e2.code==='23503'||/row-level|foreign key/.test(e2.message)){delete F[x[0]];listo(x[0],x[1])}else mal++}}}
  salvar();if(mal){pon('error');return}if(Object.keys(D).length)pronto(300);else pon('al día');emite(['games'])
 }catch(e){salvar();if(red(e)){pon('pendiente');clearTimeout(rel);rel=setTimeout(()=>fila(subir),8000)}else pon('error')}}
/* bajar: compara horas y trae solo lo que cambió */
const paginas=async f=>{const o=[];for(let i=0;;i+=1000){const l=await q(f().order('partida').order('col').order('id').range(i,i+999));o.push(...l);if(l.length<1000)return o}};
async function bajar(){const mias=await q(sb.from('partidas').select('id,nombre,sys,codigo,creada').eq('dm',u.id)),ix=await paginas(()=>sb.from('fichas').select('partida,col,id,upd'));
 const cam=ix.filter(x=>F[x.col+'/'+x.id]?.u!==x.upd&&!D[x.col+'/'+x.id]);let filas=[];
 if(cam.length>60)filas=await paginas(()=>sb.from('fichas').select('*'));else for(let i=0;i<cam.length;i+=30)filas.push(...await q(sb.from('fichas').select('*').in('id',cam.slice(i,i+30).map(x=>x.id))));
 const toco=new Set,hay=new Set(ix.map(x=>x.col+'/'+x.id)),borro=id=>D['partida/'+id]?.x;
 const P2=[...mias.filter(x=>!borro(x.id)).map(x=>D['partida/'+x.id]?{...x,nombre:P.find(y=>y.id===x.id)?.nombre||x.nombre}:x),...P.filter(x=>x.pend&&!mias.some(y=>y.id===x.id))];if(JSON.stringify(P2)!==JSON.stringify(P)){P=P2;toco.add('games')}
 for(const x of filas){const r=x.col+'/'+x.id;if(D[r]||borro(x.partida)||F[r]?.u===x.upd)continue;F[r]={p:x.partida,d:x.data,u:x.upd};toco.add(x.col)}
 for(const r in F){const p=P.some(y=>y.id===F[r].p);if(!p||(!hay.has(r)&&!D[r])){delete F[r];if(!p)delete D[r];toco.add(r.split('/')[0])}}
 salvar();if(!visto){visto=true;emite(['games','entries','logs','state'])}else emite(toco)}
const refresca=()=>fila(async()=>{try{await bajar()}catch(e){if(red(e))pon('pendiente')}if(Object.keys(D).length)await subir()});
window.GF_DB={get estado(){return estado},get yo(){return u},get sb(){return sb},partida:id=>P.find(p=>p.id===id),
 async abrir(f){avisar=f;sb=window.supabase.createClient(C.url,C.key);const{data}=await sb.auth.getSession();u=data.session?.user;if(!u)return null;
  sb.auth.onAuthStateChange((ev,s)=>{if(ev==='SIGNED_OUT'||(s&&s.user.id!==u.id))location.replace('./')});
  K='gf-mundos-'+u.id;KD='gf-mundos-dirty-'+u.id;const c=ls(K,null);D=ls(KD,{});if(c){P=c.P||[];F=c.F||{};visto=true}
  if(visto)refresca();else await fila(async()=>{await bajar()});
  addEventListener('online',refresca);document.addEventListener('visibilitychange',()=>{if(!document.hidden)refresca()});setInterval(()=>{if(!document.hidden)refresca()},60000);
  return{doc:r=>({async set(d){poner(r,d)},async delete(){sacar(r)},onSnapshot(cb){(oyD[r]??=[]).push(cb);setTimeout(()=>uno(r,cb));return()=>{oyD[r]=oyD[r].filter(x=>x!==cb)}}}),collection:c=>({onSnapshot(cb){(oyC[c]??=[]).push(cb);setTimeout(()=>cb({docs:docs(c),metadata:{}}));return()=>{oyC[c]=oyC[c].filter(x=>x!==cb)}}})}},
 refresca,
 /* sube ya, sin esperar: antes de salir a otra página */
 subeYa(){clearTimeout(rel);return fila(subir)},
 async envios(id){const e=await q(sb.from('envios').select('*').eq('partida',id).order('enviado',{ascending:false})),ids=[...new Set(e.map(x=>x.dueno))],pf=ids.length?await q(sb.from('perfiles').select('id,nombre').in('id',ids)):[];return e.map(x=>({...x,de:pf.find(y=>y.id===x.dueno)?.nombre||''}))},
 /* cuentas que se sumaron a la partida */
 async miembros(id){const m=await q(sb.from('miembros').select('usuario,desde').eq('partida',id)),pf=m.length?await q(sb.from('perfiles').select('id,nombre').in('id',m.map(x=>x.usuario))):[];return m.map(x=>({...x,nombre:pf.find(y=>y.id===x.usuario)?.nombre||''}))},
 async sacar(id,uid){await q(sb.from('miembros').delete().eq('partida',id).eq('usuario',uid))},
 async marcar(e,s){await q(sb.rpc('marcar_envio',{p_partida:e.partida,p_dueno:e.dueno,p_pj:e.pj,p_estado:s}))}};
}
