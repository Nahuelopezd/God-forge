# El mundo de quien dirige: crear, escribir, sin conexión, otro equipo, envíos, permisos y borrar.
import json
from playwright.sync_api import sync_playwright
errs=[];B='http://localhost:8123/';FK=open('supabase-falso.js').read()
with sync_playwright() as pw:
    b=pw.chromium.launch()
    def dev(n,tema='dark'):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.6,has_touch=True,is_mobile=True,color_scheme=tema,accept_downloads=True,permissions=['clipboard-read','clipboard-write']);c.route('**/js/supabase.js',lambda r:r.fulfill(body=FK,content_type='text/javascript'))
        p=c.new_page();p.set_default_timeout(8000);p.on('pageerror',lambda e:errs.append(n+str(e)+(e.stack or '')[:300]));p.on('console',lambda m:errs.append(n+m.text) if m.type=='error' and 'favicon' not in m.text else None);return p
    def alta(p,n,e):p.goto(B+'#registrarse');p.wait_for_timeout(300);p.fill('[name=nombre]',n);p.fill('[name=email]',e);p.fill('[name=clave]','clave-larga-1');p.fill('[name=clave2]','clave-larga-1');p.click('form.cta .go');p.wait_for_timeout(700)
    def entra(p,e):p.goto(B+'#iniciar-sesion');p.wait_for_timeout(300);p.fill('[name=email]',e);p.fill('[name=clave]','clave-larga-1');p.click('form.cta .go');p.wait_for_timeout(900)
    Q=lambda p,s,a=[]:p.evaluate("async([s,a])=>{const id=JSON.parse(localStorage.fake)?.user.id,r=await __S({uid:id,sql:s,params:a});return r.error?.message||r.data}",[s,a])
    toast=lambda p:p.locator('#toast').inner_text().replace('\n',' ')
    a=dev('a ');a.goto(B+'dirigir.html');a.wait_for_timeout(700);print('sin sesión:',a.url[-20:],a.inner_text('h1'))
    dm=dev('dm ');alta(dm,'Nahu','dm2@x.com');dm.goto(B+'#nueva-partida');dm.wait_for_timeout(300);dm.fill('form[data-f=partida] [name=nombre]','Mundo Uno');dm.click('form[data-f=partida] button');dm.wait_for_timeout(700);dm.click('text=Abrir el mundo');dm.wait_for_timeout(1200);print('mundo:',dm.evaluate('location.hash'),dm.inner_text('.pbar b'),'|',dm.inner_text('.hero h1'))
    pid=dm.evaluate("localStorage.partida")
    # restaurar una copia del gestor viejo (mundo original sin id)
    viejo={'v':2,'games':{},'logs':{},'entries':{'npc-a':{'type':'npc','name':'Ana','status':'Vivo','f':{},'body':'Conoce a [[Beto]]','secret':'','rels':[],'tags':[]},'npc-b':{'type':'npc','name':'Beto','status':'Vivo','f':{},'body':'','secret':'x','rels':[],'tags':[]}}}
    dm.goto(B+'dirigir.html#indice');dm.wait_for_timeout(600);dm.set_input_files('#imp',files=[{'name':'c.json','mimeType':'application/json','buffer':json.dumps(viejo).encode()}]);dm.wait_for_timeout(2600)
    dm.goto(B+'dirigir.html?a#inicio');dm.wait_for_timeout(900);print('mundos:',dm.locator('.pcs').first.locator('h2').all_inner_texts());print('en la base:',Q(dm,"select p.nombre,f.col,f.id from public.fichas f join public.partidas p on p.id=f.partida order by 1,2,3"))
    dm.click('text=Astra Synestra');dm.wait_for_timeout(500);dm.goto(B+'dirigir.html?b#npc-a');dm.wait_for_timeout(900);print('ficha:',dm.inner_text('h1'),'enlaces',dm.locator('a.lk').all_inner_texts())
    # crear, sin conexión, otro equipo
    dm.route('**localhost:8124**',lambda r:r.abort());dm.goto(B+'dirigir.html?c#npc-a');dm.wait_for_timeout(900)
    dm.click('.top >> text=Editar') if dm.locator('.top >> text=Editar').count() else dm.goto(B+'dirigir.html?c#editar-npc-a');dm.wait_for_timeout(300);dm.fill('[data-d=name]','Ana Sol');dm.click('#ed [type=submit] >> nth=0');dm.wait_for_timeout(1300);print('sin red:',dm.evaluate('GF_DB.estado'),'|',toast(dm))
    dm.goto(B+'dirigir.html?d#npc-a');dm.wait_for_timeout(900);print('recarga sin red:',dm.inner_text('h1'));dm.goto(B+'#cuenta');dm.wait_for_timeout(500);dm.click('[data-a=salir]');dm.wait_for_timeout(400);print('salir:',toast(dm))
    dm.unroute('**localhost:8124**');dm.goto(B+'dirigir.html?e#npc-a');dm.wait_for_timeout(1300);print('vuelve:',dm.evaluate('GF_DB.estado'),Q(dm,"select data->>'name' n from public.fichas where id='npc-a'"))
    errs[:]=[e for e in errs if 'ERR_FAILED' not in e]
    k=dev('k ','light');entra(k,'dm2@x.com');print('inicio en otro equipo:',k.locator('.lado').nth(1).locator('.li b').all_inner_texts() or k.locator('.lado .li b').all_inner_texts());k.goto(B+'dirigir.html#npc-a');k.wait_for_timeout(1200);print('ahí:',k.inner_text('h1'));k.goto(B+'dirigir.html#editar-npc-b');k.wait_for_timeout(500);k.fill('[data-d=name]','Beto Luz');k.click('#ed [type=submit] >> nth=0');k.wait_for_timeout(1300);dm.evaluate('GF_DB.refresca()');dm.wait_for_timeout(700);dm.goto(B+'dirigir.html#npc-b');dm.wait_for_timeout(300);print('sincroniza:',dm.inner_text('h1'))
    # crear mundo adentro del gestor
    dm.goto(B+'dirigir.html#nuevo-mundo');dm.wait_for_timeout(400);dm.fill('#np-n','Mundo Tres');dm.click('#np .go');dm.wait_for_timeout(1500);print('nuevo:',dm.inner_text('.pbar b'),'código',len(dm.evaluate("GF_DB.partida(localStorage.partida).codigo||''")))
    # link personal, con cuenta nueva
    dm.evaluate("location.hash='inicio'");dm.wait_for_timeout(300);dm.click('.pc >> text=Astra Synestra');dm.wait_for_timeout(500);dm.goto(B+'dirigir.html?f#mesa');dm.wait_for_timeout(1000);dm.click('.plus');dm.wait_for_timeout(200);dm.locator('dialog >> text=Personaje').first.click();dm.wait_for_timeout(200);dm.click('dialog >> text=Mandarle un link');dm.wait_for_timeout(200);dm.fill('#pj','Uli');dm.click('[data-a=pedC]');dm.wait_for_timeout(300);m=dm.evaluate('navigator.clipboard.readText()');print(m);link=[x for x in m.split() if x.startswith('http')][0]
    dm.keyboard.press('Escape');dm.wait_for_timeout(1200)
    j=dev('j ');j.goto(link);j.wait_for_timeout(700);print('invitado:',j.inner_text('.portada').replace('\n',' '));j.fill('[name=nombre]','Uli');j.fill('[name=email]','uli2@x.com');j.fill('[name=clave]','clave-larga-1');j.fill('[name=clave2]','clave-larga-1');j.click('form.cta .go');j.wait_for_timeout(900);print('email vuelve a',j.evaluate('__vuelve'));j.click('[data-a=unirse]');j.wait_for_timeout(1200);print('crea:',j.evaluate('location.hash')[:9],j.locator('.crea').count())
    j.evaluate("()=>{const L=JSON.parse(localStorage['personajes-'+NUBE.yo.id]),p=Object.values(L)[0];Object.assign(p,{n:'Lia',cl:'explorador',lv:3,su:'x-expl-drakewarden',es:'elfo',bg:'acolito',listo:1});RPG.host.set(p);location.hash=p.id}");j.wait_for_timeout(1700);j.click('[data-a=enviar]');j.wait_for_timeout(500);j.locator('dialog [data-a=mandar]').first.click();j.wait_for_timeout(900);print(toast(j))
    dm.goto(B+'dirigir.html?g#mesa');dm.wait_for_timeout(1500);print('llega:',dm.inner_text('.pilaE').replace('\n',' '));dm.locator('.pilaE').scroll_into_view_if_needed();dm.screenshot(path='/tmp/m1.png');dm.click('[data-a=recE]');dm.wait_for_timeout(700);dm.screenshot(path='/tmp/m2.png');dm.locator('dialog [data-a=rec2]').first.click();dm.wait_for_timeout(1500);print('sumado:',dm.inner_text('h1'),'|',toast(dm),'| quedan',dm.locator('.pilaE').count(),Q(dm,'select estado from public.envios'),'fichas pj',Q(dm,"select id,data->>'name' n,data->>'status' s from public.fichas where data->>'type'='pj'"))
    # ingresar un personaje en una ficha sin hoja, borrarla sin querer y volver a ingresarlo; después con código
    def ficha(n):dm.goto(B+'dirigir.html?n'+n+'#mesa');dm.wait_for_timeout(900);dm.click('.plus');dm.wait_for_timeout(200);dm.locator('dialog >> text=Personaje').first.click();dm.wait_for_timeout(200);dm.click('dialog >> text=Solo la ficha');dm.wait_for_timeout(400);dm.fill('[data-d=name]',n);dm.click('#ed [type=submit] >> nth=0');dm.wait_for_timeout(700);return dm.evaluate('location.hash.slice(1)')
    def borra():dm.click('[data-a=del]');print('  ',dm.inner_text('dialog[open] p')[:200]);dm.click('[data-a=del2]');dm.wait_for_timeout(900)
    borra();eid=ficha('Esdran');dm.wait_for_timeout(300);dm.screenshot(path='/tmp/i1.png');print('ficha sin hoja:',dm.locator('.empty button').all_inner_texts())
    dm.click('.empty [data-a=recibir]');dm.wait_for_timeout(300);dm.screenshot(path='/tmp/i2.png');print('ingresar:',dm.inner_text('dialog[open]').replace('\n',' / ')[:300]);dm.click('dialog[open] [data-a=recE]');dm.wait_for_timeout(900);dm.evaluate("document.querySelector('dialog[open]').scrollTo(0,9e4)");dm.screenshot(path='/tmp/i3.png');print('destino:',dm.locator('#rv>p').first.inner_text());dm.locator('dialog[open] [data-a=rec2]').first.click();dm.wait_for_timeout(1200);print('quedó:',dm.inner_text('h1'),dm.evaluate('location.hash')=='#'+eid,dm.locator('.hoja').count(),'|',toast(dm))
    borra();nid=ficha('Lia Dos');cg=j.evaluate("async()=>RPG.codigo(RPG.limpio(Object.values(JSON.parse(localStorage['personajes-'+NUBE.yo.id]))[0]))");dm.click('.empty [data-a=armar]');dm.wait_for_timeout(700);dm.screenshot(path='/tmp/i4.png');print('al armar:',dm.locator('[data-a=recibir]').all_inner_texts());dm.click('[data-a=recibir]');dm.wait_for_timeout(200);dm.fill('#rx','Hola! '+cg);dm.click('[data-a=rec1]');dm.wait_for_timeout(900);print('con código:',dm.locator('#rv>p').first.inner_text());dm.locator('dialog[open] [data-a=rec2]').first.click();dm.wait_for_timeout(1000);print('quedó:',dm.inner_text('h1'),dm.evaluate('location.hash')=='#'+nid)
    dm.goto(B+'dirigir.html?i#mesa');dm.wait_for_timeout(1200);dm.click('[data-a=invitar]');dm.wait_for_timeout(200);print('al invitar:',dm.locator('dialog[open] [data-a=recibir]').count());dm.keyboard.press('Escape')
    # con la muesca del iPhone
    cd=dm.context.new_cdp_session(dm);cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':59,'bottom':34}});dm.goto(B+'dirigir.html?i#'+nid);dm.wait_for_timeout(1000);dm.screenshot(path='/tmp/i5.png');dm.evaluate('scrollTo(0,300)');dm.wait_for_timeout(200);dm.screenshot(path='/tmp/i6.png');cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':{}})
    # permisos
    x=dev('x ');alta(x,'Otro','otro2@x.com');ap=dm.evaluate('localStorage.partida')
    for n,p in(('intruso',x),('jugador',j)):print(n,'lee',Q(p,'select id from public.fichas'),'escribe',Q(p,"insert into public.fichas(partida,col,id,data) values($1,'entries','z','{}')",[ap]),'cambia',Q(p,"update public.fichas set data='{}' returning id"),'borra',Q(p,'delete from public.fichas returning id'))
    print('anónimo',dm.evaluate("async()=>(await __S({sql:'select * from public.fichas',params:[]})).error?.message"));print('mover a partida ajena',Q(x,"select id from public.crear_partida('robo','dnd5',$1)",[ap]))
    # en vivo, aprender, copia
    dm.goto(B+'dirigir.html#aprender-dagger');dm.wait_for_timeout(400);dm.locator('[data-a=crearOS]').first.click();dm.wait_for_timeout(5000);print('one-shot:',dm.inner_text('h1'));dm.click('[data-a=play] >> nth=0');dm.wait_for_timeout(700);
    if dm.locator('dialog[open]').count():dm.locator('dialog .go').first.click();dm.wait_for_timeout(700)
    print('en vivo',dm.evaluate('location.hash'),dm.evaluate('GF_DB.estado'))
    dm.wait_for_timeout(1000);dm.goto(B+'dirigir.html#indice');dm.wait_for_timeout(500)
    with dm.expect_download() as dl:dm.click('[data-a=export]')
    o=json.load(open(dl.value.path()));print('copia:',len(o['entries']),'fichas',len(o['games']),'mundos',len(o['logs']),'registros |',dm.inner_text('.sinc'))
    for n,p in(('oscuro',dm),('claro',k)):
        p.evaluate("t=>document.documentElement.dataset.astryxTheme=t",'gothic' if n=='oscuro' else 'neutral')
        for h in('inicio','mesa','indice','modulo-npc'):p.goto(B+'dirigir.html#'+h);p.wait_for_timeout(400);w=p.evaluate('document.documentElement.scrollWidth');w>390 and print('ANCHO',n,h,w);p.screenshot(path=f'/tmp/m_{n}_{h}.png')
    # borrar
    dm.goto(B+'dirigir.html#inicio');dm.wait_for_timeout(400);n0=len(Q(dm,'select id from public.partidas'));dm.locator('.pc:has-text("Astra") [data-a=opP]').click();dm.click('[data-a=delP]');dm.click('[data-a=delP2]');dm.wait_for_timeout(1300);print('borrado',n0,'->',len(Q(dm,'select id from public.partidas')),'fichas de ese mundo',len(Q(dm,'select id from public.fichas where partida=$1',[ap])))
    dm.goto(B+'#cuenta');dm.wait_for_timeout(500);dm.click('[data-a=salir]');dm.wait_for_timeout(700);print('al salir:',dm.evaluate("Object.keys(localStorage)"));b.close()
print('ERRORES',errs)
