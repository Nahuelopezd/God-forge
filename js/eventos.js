/* Eventos: lo que pasa en un lugar y en una fecha del mundo (una feria, una batalla, un eclipse).
   La fecha es la del mundo, no la real: f.cuando = {d, m, a} (día, número de mes, año) y todo es opcional.
   Los nombres de los meses son de cada mundo (games.meses); si no los cambian, enero a diciembre.
   Lo usa dirigir.html: comparte sus nombres globales, igual que js/lugares.js. */
const MESES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const mesesE=()=>{const m=part().meses;return Array.isArray(m)&&m.length?m.map(String):MESES};
const cuE=e=>{const c=e?.f?.cuando,o={};if(c&&typeof c==='object')for(const k of['d','m','a']){const v=c[k];if(/^-?\d{1,7}$/.test(v)&&!Array.isArray(v))o[k]=Math.trunc(+v)}return o};
const conF=e=>Object.keys(cuE(e)).length>0;
const nomMes=m=>mesesE()[m-1]||'';
/* «12 de enero de 1024», «enero de 1024», «día 12, año 1024»: dice lo que haya */
const fechaE=e=>{const{d,m,a}=cuE(e),D=d!=null,A=a!=null;if(m!=null){const n=nomMes(m);return `${D?`${d} ${n?'de ':'del '}`:''}${n||'mes '+m}${A?' de '+a:''}`}return[D&&'día '+d,A&&'año '+a].filter(Boolean).join(', ')};
const mayE=s=>s.charAt(0).toUpperCase()+s.slice(1);
const dondeE=e=>(e.f?.donde||[]).map(ent).filter(Boolean).map(x=>x.name).join(' y ');
const subE=e=>{const t=[fechaE(e),dondeE(e)&&'en '+dondeE(e)].filter(Boolean).join(', ');return mayE(t||e.f?.tipo||plain(e.body||'')||'Sin fecha')};
/* por fecha. Sin año se toma el último que se usó, porque suele ser el año en curso; lo que no tiene fecha va al final */
const ordE=(l,atras)=>{const y=Math.max(...all('evento').map(e=>cuE(e).a??-Infinity)),k=e=>{const c=cuE(e);return[c.a??y,c.m??999,c.d??999]},cmp=(a,b)=>{for(let i=0;i<3;i++)if(a[i]!==b[i])return a[i]<b[i]?-1:1;return 0};return l.sort((a,b)=>conF(b)-conF(a)||(atras?-1:1)*cmp(k(a),k(b))||a.name.localeCompare(b.name,'es'))};
const icoE=e=>{const{d,m}=cuE(e);return d==null||m==null?'':`<span class="ico h-evento fdi" aria-hidden="true"><b>${d}</b><small>${esc((nomMes(m)||'mes').slice(0,3))}</small></span>`};
const filaE=e=>`<a class="li" href="#${e.id}" data-a="open" data-id="${e.id}">${ico(e)}<span><b>${esc(e.name)}</b><small>${esc(mayE(fechaE(e))||'Sin fecha')}</small></span>${tag(e.status)}</a>`;

/* ---------- módulo: lo que está pasando, lo que viene, lo que ya pasó ---------- */
const gruposE=l=>{const o=['En curso','Por venir','Ya pasó','Evitado'],g=s=>l.filter(e=>s?e.status===s:!o.includes(e.status));return[...o,''].map(s=>{const x=g(s);return x.length?`<section class="sec evs"><h2>${s||'Sin estado'}</h2><div class="grid">${ordE(x,s==='Ya pasó').map(e=>card(e)).join('')}</div></section>`:''}).join('')};
const vacioE=()=>`<div class="empty"><h2>Todavía no pasa nada</h2><p>Una feria, una batalla, un eclipse: anotá qué pasa, en qué fecha de tu mundo y en qué lugar.</p><button class="b go" data-a="create" data-t="evento">Crear el primer evento</button></div>`;
const mesaE=()=>{const v=s=>all('evento').filter(e=>e.status===s),l=[...ordE(v('En curso')),...ordE(v('Por venir')).slice(0,3)];return l.length?`<section class="sec"><div class="row sp"><h2>Próximos eventos</h2><a class="b q" href="#modulo-evento">Ver todos</a></div><div class="grid">${l.map(e=>card(e)).join('')}</div></section>`:''};

/* ---------- editor ---------- */
/* un evento nuevo arranca en el último año que se usó */
const nuevoE=()=>{const y=all('evento').map(e=>cuE(e).a).filter(a=>a!=null);return y.length?{cuando:{a:Math.max(...y)}}:{}};
const cuV=()=>{const e=S.draft;if(!e)return'';const{d='',m=0,a=''}=cuE(e),M=mesesE(),n=(k,l,v,x='')=>`<label class="fd"><span class="soft">${l}</span><input id="f-cu${k}" type="number" inputmode="numeric" data-num data-d="f.cuando.${k}" value="${v}" ${x}></label>`;
 return `<div class="cua">${n('d','Día',d,'min="1"')}<label class="fd"><span class="soft">Mes</span><select id="f-cum" data-num data-d="f.cuando.m"><option value="">Sin mes</option>${M.map((x,i)=>`<option value="${i+1}" ${i+1===m?'selected':''}>${esc(mayE(x))}</option>`).join('')}${m>M.length?`<option value="${m}" selected>Mes ${m}</option>`:''}</select></label>${n('a','Año',a)}</div><button type="button" class="b q" data-a="mesesE">Cambiar los meses</button>`};
const limpiaE=e=>{const c=cuE(e);if(Object.keys(c).length)e.f.cuando=c;else delete e.f.cuando};
const hojaMes=t=>sheet('Los meses de tu mundo',`<form id="mesf" class="fd" style="gap:14px"><label class="fd"><span class="lab">Uno por línea, en orden</span><textarea name="m" rows="13" spellcheck="false">${esc(t.join('\n'))}</textarea></label><p class="soft">Si cambiás un nombre, los eventos que ya están en ese mes también cambian.</p><div class="row dos"><button class="b go">Guardar</button><button type="button" class="b" data-a="mesesN">Usar los comunes</button></div></form>`);
const ACCE={mesesE(){hojaMes(mesesE())},mesesN(){$('#mesf').elements.m.value=MESES.join('\n')}};
document.addEventListener('submit',ev=>{if(ev.target.id!=='mesf')return;ev.preventDefault();const m=ev.target.elements.m.value.split('\n').map(x=>x.trim().slice(0,30)).filter(Boolean).slice(0,60);dlg.close();guardaP(S.c,g=>{if(!m.length||m.join('\n')===MESES.join('\n'))delete g.meses;else g.meses=m});toast('Meses guardados.')});
