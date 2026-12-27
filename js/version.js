/* La web se actualiza sola. Instalada en el teléfono queda abierta días y no tiene botón de recargar.
   Al abrirla, y cada vez que se vuelve a ella, mira el ?v= de la página publicada (si no cambió, la respuesta es un 304 y casi no gasta datos).
   Si hay una versión más nueva y no se está haciendo nada, recarga; si no, avisa con un botón. Lo usan index.html y dirigir.html. */
{
const V=document.currentScript.src.match(/[?&]v=(\w+)/)?.[1]||'',ss=(k,v)=>{try{if(v===undefined)return sessionStorage.getItem(k);v===null?sessionStorage.removeItem(k):sessionStorage.setItem(k,v)}catch{return null}};
let nueva='',ult=0,dejada='',yendo=null;
const caja=(t,b)=>{let c=document.getElementById('nuev');if(!t)return c?.remove();if(!c){c=document.createElement('div');c.id='nuev';c.setAttribute('role','status');document.body.append(c)}c.innerHTML=`<span>${t}</span>${b?`<button type="button" class="b go" data-ver="ir">Actualizar</button><button type="button" class="x" data-ver="no" aria-label="Después">${icono('cerrar')}</button>`:''}`};
/* algo a medio hacer: una hoja abierta, un campo con el foco o una pantalla con cambios sin guardar */
const ocupada=()=>!!document.querySelector('dialog[open]')||/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName)||/^#(editar-|crear-|importar|en-vivo|nuevo|registr|iniciar|olvid|clave|mesa-)/.test(location.hash);
const ir=()=>{ss('gf-act',nueva);location.reload()};
async function mirar(sola){if(yendo)return yendo;yendo=(async()=>{try{ult=Date.now();const r=await fetch(location.pathname,{cache:'no-cache'});if(!r.ok)return null;const v=(await r.text()).match(/js\/version\.js\?v=(\w+)/)?.[1]||'';
 if(!(v>V))return false;nueva=v;
 /* una sola recarga por versión: si el servidor todavía entrega la anterior, no queda dando vueltas */
 if(sola&&!ocupada()&&ss('gf-act')!==v)ir();else if(dejada!==v)caja('Hay una versión nueva de God Forge.',1);return true}catch{return null}finally{yendo=null}})();return yendo}
document.addEventListener('click',e=>{const b=e.target.closest('[data-ver]');if(!b)return;if(b.dataset.ver==='ir')ir();else{dejada=nueva;caja()}});
const vuelve=()=>{if(!document.hidden&&Date.now()-ult>20000)mirar(1)};
document.addEventListener('visibilitychange',vuelve);addEventListener('pageshow',e=>{if(e.persisted)vuelve()});
/* abierta mucho rato: solo avisa */
setInterval(()=>{if(!document.hidden&&Date.now()-ult>9e5)mirar(0)},60000);
if(ss('gf-act')===V){ss('gf-act',null);caja('God Forge se actualizó.');setTimeout(()=>caja(),4000)}
setTimeout(()=>mirar(1),600);
window.GF_VERSION={v:V,mirar:()=>mirar(1)};
}
