/* Cuenta, personajes en la nube, partidas y envíos. Habla con Supabase; el resto de la app solo usa window.NUBE.
   Los personajes se guardan primero en el navegador y después en la cuenta, así la hoja anda sin conexión. */
{
const C=window.GF_CONFIG,ls=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch{return d}},sv=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch{}};
let sb=null,u=null,perfil=null,avisar=()=>{},ap=null,t=null,sinc='';
const N=window.NUBE={get yo(){return u},get perfil(){return perfil},get sb(){return sb},get listo(){return N.ini},get estado(){return sinc},ini:false,partidas:null,envios:{},
/* H: {leer, poner(id,p), sacar(id)} para tocar los personajes del navegador */
async arrancar(H,f){ap=H;avisar=f;if(!C?.url||!window.supabase){N.ini=true;return avisar()}
 sb=window.supabase.createClient(C.url,C.key);sb.auth.onAuthStateChange((ev,s)=>{const n=s?.user||null,cambio=n?.id!==u?.id;u=n;if(ev==='PASSWORD_RECOVERY')N.clave=true;if(cambio||!N.ini){N.ini=true;N.partidas=null;N.envios={};perfil=null;if(u)setTimeout(()=>entrar(),0);avisar()}});
 const{data}=await sb.auth.getSession();if(!N.ini){u=data.session?.user||null;N.ini=true;if(u)entrar();avisar()}},
/* sin esta dirección, Supabase vuelve a la raíz del dominio, que no existe */
async crear(email,clave,nombre,inv){const{data,error}=await sb.auth.signUp({email,password:clave,options:{data:{nombre},emailRedirectTo:casa()+(inv?'?i='+encodeURIComponent(inv):'')}});if(error)throw err(error);return data.session?'dentro':'mail'},
async ingresar(email,clave){const{error}=await sb.auth.signInWithPassword({email,password:clave});if(error)throw err(error)},
async olvide(email){const{error}=await sb.auth.resetPasswordForEmail(email,{redirectTo:casa()});if(error)throw err(error)},
async nuevaClave(c){const{error}=await sb.auth.updateUser({password:c});if(error)throw err(error);N.clave=false},
async salir(){await subir();const id=u?.id;if(id&&Object.keys(ls('gf-dirty-'+id,{})).length)throw Error('Hay cambios sin subir. Conectate y probá de nuevo, así no se pierden.');if(id&&Object.keys(ls('gf-mundos-dirty-'+id,{})).length)throw Error('Tu mundo tiene cambios sin subir. Abrilo un momento con conexión y después cerrá la sesión.');await window.AVISOS?.baja();await sb.auth.signOut({scope:'local'});if(id)ap.vaciar(id)},
async nombre(n){const{error}=await sb.from('perfiles').upsert({id:u.id,nombre:n.slice(0,60)});if(error)throw err(error);perfil={id:u.id,nombre:n}},
async borrarCuenta(){const id=u.id;await rpc('borrar_mi_cuenta');await sb.auth.signOut({scope:'local'});ap.vaciar(id)},
/* cada cambio de un personaje pasa por acá */
cambio(id){if(!u)return;const d=ls('gf-dirty-'+u.id,{});d[id]=1;sv('gf-dirty-'+u.id,d);clearTimeout(t);t=setTimeout(subir,1200)},
borrado(id){if(!u)return;const d=ls('gf-dirty-'+u.id,{});d[id]=0;sv('gf-dirty-'+u.id,d);clearTimeout(t);t=setTimeout(subir,300)},
subir:()=>subir(),bajar:()=>bajar(),
async verPartidas(){const[p,m]=await Promise.all([q(sb.from('partidas').select('*').order('creada',{ascending:false})),q(sb.from('miembros').select('partida,usuario'))]);N.partidas=p.map(x=>({...x,dirijo:x.dm===u.id,n:m.filter(y=>y.partida===x.id).length}));avisar();return N.partidas},
async crearPartida(n,s){const p=await rpc('crear_partida',{p_nombre:n,p_sys:s});await N.verPartidas();return p},
async borrarPartida(id){await q(sb.from('partidas').delete().eq('id',id));await N.verPartidas()},
async irme(id){await q(sb.from('miembros').delete().eq('partida',id).eq('usuario',u.id));await N.verPartidas()},
async invitacion(c){const r=await rpc('ver_invitacion',{p_codigo:c});return r?.[0]||null},
async unirme(c){const id=await rpc('unirme',{p_codigo:c});await N.verPartidas();return id},
async verEnvios(id){const e=await q(sb.from('envios').select('*').eq('partida',id).order('enviado',{ascending:false})),ids=[...new Set(e.map(x=>x.dueno))],pf=ids.length?await q(sb.from('perfiles').select('id,nombre').in('id',ids)):[];N.envios[id]=e.map(x=>({...x,de:pf.find(y=>y.id===x.dueno)?.nombre||''}));avisar();return N.envios[id]},
async enviar(partida,pj){await subir();if(ls('gf-dirty-'+u.id,{})[pj]!=null)throw Error('No pude guardar el personaje en tu cuenta. Revisá la conexión y probá otra vez.');await rpc('enviar_personaje',{p_partida:partida,p_pj:pj});await N.verEnvios(partida)},
async marcar(e,estado){await rpc('marcar_envio',{p_partida:e.partida,p_dueno:e.dueno,p_pj:e.pj,p_estado:estado});await N.verEnvios(e.partida)}};
const TX=[[/invalid login/i,'El email o la contraseña no coinciden.'],[/already registered|already been registered/i,'Ese email ya tiene cuenta. Probá entrar.'],[/not confirmed/i,'Falta confirmar tu email. Buscá el mensaje en tu casilla.'],[/at least|weak|password should/i,'La contraseña es muy corta o muy fácil. Usá 8 caracteres o más.'],[/not authorized|sending confirmation|sending recovery/i,'La app todavía no puede mandar emails. Avisale a tu DM.'],[/email rate limit/i,'La app ya mandó todos los emails que puede por ahora. No es tu cuenta: probá de nuevo en una hora.'],[/rate limit|too many/i,'Hubo muchos intentos. Esperá unos minutos.'],[/validate email|invalid.*email|email.*invalid/i,'Revisá el email.'],[/no existe el personaje/,'Ese personaje no está en tu cuenta.'],[/no existe/,'Ese código no es de ninguna partida. Pedile a tu DM que lo revise.'],[/otro sistema/,'Ese personaje es de otro sistema.'],[/no estás/,'Ya no estás en esa partida.'],[/demasiadas/,'Llegaste al máximo de partidas.'],[/máximo de personajes/,'Llegaste al máximo de personajes.'],[/fetch|network|load failed/i,'No hay conexión. Probá otra vez en un rato.']];
const casa=()=>location.origin+location.pathname.replace(/[^/]*$/,'');
const err=e=>Error(TX.find(x=>x[0].test(e?.message||''))?.[1]||'No salió. Probá otra vez en un rato.');
const q=async p=>{const{data,error}=await p;if(error)throw err(error);return data},rpc=(f,a)=>q(sb.rpc(f,a));
async function entrar(){const id=u.id;try{let p=(await q(sb.from('perfiles').select('*').eq('id',id)))[0];if(!p){p={id,nombre:String(u.user_metadata?.nombre||'').slice(0,60)};await q(sb.from('perfiles').insert(p))}if(u?.id===id)perfil=p}catch{}await bajar();avisar()}
let cola=Promise.resolve();const fila=f=>cola=cola.then(f,f);
const subir=()=>fila(async()=>{if(!u)return;const id=u.id,k='gf-dirty-'+id,d=ls(k,{}),ids=Object.keys(d);if(!ids.length)return;const L=ap.leer();sinc='subiendo';
 for(const i of ids){const p=L[i],upd=p?.upd;try{if(d[i]===0||!p)await q(sb.from('personajes').delete().eq('dueno',id).eq('id',i));else{const{env,...x}=p;await q(sb.from('personajes').upsert({dueno:id,id:i,sys:p.sys,nombre:String(p.n||'').slice(0,200),data:x,upd:p.upd||0}))}const n=ls(k,{});if(ap.leer()[i]?.upd===upd){delete n[i];sv(k,n)}}catch{sinc='pendiente';avisar(1);return}}
 sinc=Object.keys(ls(k,{})).length?'pendiente':'al día';avisar(1)});
const bajar=()=>fila(async()=>{if(!u)return;const id=u.id;let r;try{r=await q(sb.from('personajes').select('id,data,upd').eq('dueno',id))}catch{sinc='pendiente';return avisar(1)}if(u?.id!==id)return;const d=ls('gf-dirty-'+id,{}),L=ap.leer(),nube=new Set(r.map(x=>x.id));
 for(const x of r)if(d[x.id]==null&&(L[x.id]?.upd||0)!==x.upd)ap.poner(x.id,x.data);for(const i in L)if(!nube.has(i)&&d[i]==null)ap.sacar(i);sinc=Object.keys(d).length?'pendiente':'al día';avisar();if(sinc==='pendiente'){clearTimeout(t);t=setTimeout(subir,50)}});
addEventListener('online',()=>{if(u)subir()});document.addEventListener('visibilitychange',()=>{if(u&&document.visibilityState==='hidden')subir();else if(u)bajar()});
}
