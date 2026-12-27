# La campana: llega un personaje, se suma alguien, mensajes, fechas, recordatorios, permisos y el detalle de un hechizo.
from datetime import datetime,timedelta
from playwright.sync_api import sync_playwright
errs=[];B='http://localhost:8123/';FK=open('supabase-falso.js').read()
with sync_playwright() as pw:
    b=pw.chromium.launch()
    def dev(n,tema='dark'):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.6,has_touch=True,is_mobile=True,color_scheme=tema,accept_downloads=True,timezone_id='America/Argentina/Cordoba',permissions=['clipboard-read','clipboard-write']);c.route('**/js/supabase.js',lambda r:r.fulfill(body=FK,content_type='text/javascript'))
        p=c.new_page();p.set_default_timeout(8000);p.on('pageerror',lambda e:errs.append(n+str(e)+(e.stack or '')[:300]));p.on('console',lambda m:errs.append(n+m.text) if m.type=='error' and 'favicon' not in m.text else None);return p
    def alta(p,n,e):p.goto(B+'#registrarse');p.wait_for_timeout(300);p.fill('[name=nombre]',n);p.fill('[name=email]',e);p.fill('[name=clave]','clave-larga-1');p.fill('[name=clave2]','clave-larga-1');p.click('form.cta .go');p.wait_for_timeout(700)
    Q=lambda p,s,a=[]:p.evaluate("async([s,a])=>{const id=JSON.parse(localStorage.fake)?.user.id,r=await __S({uid:id,sql:s,params:a});return r.error?.message||r.data}",[s,a])
    toast=lambda p:p.locator('#toast').inner_text().replace('\n',' ')
    def ref(p):p.evaluate('AVISOS.refresca()');p.wait_for_timeout(400)
    def cuenta(p):return p.locator('.camp').first.get_attribute('aria-label')
    def panel(p,foto=None):
        p.locator('.camp').first.click();p.wait_for_timeout(300);t=p.locator('#avi').inner_text().replace('\n',' / ');foto and p.screenshot(path=foto);p.wait_for_timeout(1000);p.click('#avi .x');return t
    def ancho(p,n):w=p.evaluate('document.documentElement.scrollWidth');w>390 and print('ANCHO',n,w)
    s=dev('s ');s.goto(B);s.wait_for_timeout(500);print('sin sesión, campanas:',s.locator('.camp').count())
    dm=dev('dm ');alta(dm,'Nahu','dm3@x.com');j=dev('j ','light');alta(j,'Uli','uli3@x.com');x=dev('x ');alta(x,'Otro','otro3@x.com')
    pid=dm.evaluate("async()=>{const p=await NUBE.sb.rpc('crear_partida',{p_nombre:'Mesa <b>Norte</b>',p_sys:'dnd5'});await NUBE.verPartidas();return p.data.id}");cod=dm.evaluate('NUBE.partidas[0].codigo')
    print('vacío:',panel(dm));print('sin jugadores:',end=' ');dm.goto(B+f'#partida-{pid}');dm.wait_for_timeout(600);dm.click('[data-avi=msj]');dm.fill('#avi textarea','Hola');dm.click('#avi .go');dm.wait_for_timeout(400);print(dm.inner_text('#avi .mal'));dm.click('#avi .x')
    # se suma y manda personaje
    j.goto(B+f'#unirse-{cod}');j.wait_for_timeout(600);j.click('[data-a=unirse]');j.wait_for_timeout(900)
    j.evaluate("async id=>{await RPG.datos();const p=RPG.nuevoPJ('dnd5');Object.assign(p,{n:'Arlat',cl:'bardo',lv:3,su:'saber',es:'mediano',bg:'artista',listo:1,sp:[...RPG.D.hi.values()].filter(h=>(h.c+'').toLowerCase().includes('bardo')&&h.l<2).slice(0,6).map(h=>h.i)});RPG.host.set(p);location.hash='partida-'+id}",pid)
    j.wait_for_timeout(1500);r=j.evaluate("async id=>{const p=Object.values(JSON.parse(localStorage['personajes-'+NUBE.yo.id]))[0];try{return await (RPG.host.set(p),NUBE.enviar(id,p.id))??'ok'}catch(e){return e.message}}",pid);print('envía:',r)
    ref(dm);print('dm:',cuenta(dm),'| toast',toast(dm),'| título',dm.title()[:5]);dm.goto(B+'#');dm.wait_for_timeout(700);print(panel(dm,'/tmp/a1.png'));print('después:',cuenta(dm),Q(dm,'select tipo,leido is not null l from public.avisos order by 1'))
    j.evaluate("async id=>{const p=Object.values(JSON.parse(localStorage['personajes-'+NUBE.yo.id]))[0];p.lv=4;await new Promise(r=>setTimeout(r,20));return (RPG.host.set(p),NUBE.enviar(id,p.id))}",pid);ref(dm);print('reenvía:',cuenta(dm),Q(dm,"select count(*) n from public.avisos where tipo='pj'"),panel(dm))
    # gestor
    dm.goto(B+f'dirigir.html#mundo-{pid}');dm.wait_for_timeout(1800);dm.screenshot(path='/tmp/a2.png');dm.locator('[data-avi=cita]').first.scroll_into_view_if_needed();dm.screenshot(path='/tmp/a3.png');ancho(dm,'mesa')
    dm.locator('[data-avi=cita]').first.click();dm.wait_for_timeout(300);print('fecha vacía:',end=' ');dm.fill('#avi [name=cuando]','');dm.click('#avi .go');print(dm.inner_text('#avi .mal'))
    f=(datetime.utcnow()-timedelta(hours=3)+timedelta(days=5)).replace(hour=21,minute=0);dm.fill('#avi [name=cuando]',f.strftime('%Y-%m-%dT%H:%M'));dm.fill('#avi [name=nota]','En lo de Ana, llevar dados');dm.screenshot(path='/tmp/a4.png');dm.click('#avi .go');dm.wait_for_timeout(700);print('pone:',toast(dm));dm.locator('.cita').first.scroll_into_view_if_needed();dm.screenshot(path='/tmp/a5.png')
    dm.click('[data-avi=msj]');dm.fill('#avi textarea','Traigan la hoja <img src=x onerror=alert(1)> con nivel 4');dm.click('#avi .go');dm.wait_for_timeout(500);print(toast(dm))
    ref(j);print('jugador:',cuenta(j));j.goto(B+'?a#');j.wait_for_timeout(900);j.screenshot(path='/tmp/a6.png');ancho(j,'inicio');print(panel(j,'/tmp/a7.png'));print('inyección',j.locator('#avi img').count())
    j.goto(B+f'#partida-{pid}');j.wait_for_timeout(700);j.evaluate("document.documentElement.dataset.astryxTheme='neutral'");j.wait_for_timeout(200);j.locator('.camp').first.click();j.wait_for_timeout(300);j.screenshot(path='/tmp/a11.png');j.click('#avi .x');j.screenshot(path='/tmp/a8.png');ancho(j,'partida');print('jugador ve botones de dm:',j.locator('[data-avi=cita],[data-avi=msj]').count())
    j.locator('[data-avi=cal]').first.click();j.wait_for_timeout(200);j.screenshot(path='/tmp/a9.png');print('google:',j.locator('#avi a').get_attribute('href')[:160])
    with j.expect_download() as dl:j.click('[data-avi=ics]')
    print(open(dl.value.path()).read().replace('\r\n',' | '));j.click('#avi .x')
    # cambia, recordatorio, cancela
    cid=Q(dm,'select id from public.citas')[0]['id'];dm.locator('[data-avi=cita][data-id]').first.click();dm.wait_for_timeout(200);dm.fill('#avi [name=cuando]',(datetime.utcnow()-timedelta(hours=3)+timedelta(hours=2)).strftime('%Y-%m-%dT%H:%M'));dm.click('#avi .go');dm.wait_for_timeout(700);print('cambia:',toast(dm))
    ref(j);ref(j);print('jugador:',panel(j));ref(j);print('recordatorios:',Q(j,"select tipo,datos->>'dirige' d from public.avisos where tipo='recordatorio'"),'| dm:',Q(dm,"select datos->>'dirige' d from public.avisos where tipo='recordatorio'"))
    dm.locator('[data-avi=cita][data-id]').first.click();dm.wait_for_timeout(200);dm.click('[data-avi=comp]');dm.wait_for_timeout(300);print('comparte:',dm.evaluate('navigator.clipboard.readText()').replace('\n',' / '));dm.locator('[data-avi=cita][data-id]').first.click();dm.wait_for_timeout(200);dm.click('[data-avi=borraC]');dm.click('[data-avi=borraC]');dm.wait_for_timeout(700);print('cancela:',toast(dm));ref(j);print(panel(j))
    # detalle de hechizo en un personaje recibido
    dm.click('[data-a=recE]');dm.wait_for_timeout(900);dm.evaluate("document.querySelectorAll('dialog[open] details').forEach(d=>d.open=true)");h=dm.locator('dialog[open] .previa [data-h=ver]');print('hechizos en la vista:',h.count())
    if h.count():
        n=h.first.inner_text();h.first.click();dm.wait_for_timeout(300);print('detalle de',n,':',dm.locator('#hzd').inner_text().replace('\n',' / ')[:260]);print('botones que cambian:',dm.locator('#hzd [data-h]').count());dm.screenshot(path='/tmp/a10.png');dm.click('#hzd [data-hzx]');print('sigue abierto lo de abajo:',dm.locator('#sheet[open],dialog[open]').count())
    # pedir una corrección, corregir y volver a enviar
    dm.screenshot(path='/tmp/c1.png');dm.click('dialog[open] [data-a=corrR]');dm.wait_for_timeout(300);dm.screenshot(path='/tmp/c2.png');print('detalle a enviar:',dm.locator('#avi').inner_text().replace('\n',' / '));dm.locator('#avi [name=r]').last.uncheck();dm.fill('#avi textarea','Elegí un <b>instrumento</b>\nMandame la historia');dm.click('#avi .go');dm.wait_for_timeout(700);print('pide:',toast(dm),'| mesa:',dm.inner_text('.pilaE').replace('\n',' '),Q(dm,'select estado,pedido from public.envios'))
    ref(j);print('jugador:',cuenta(j),panel(j));j.goto(B+'?b#');j.wait_for_timeout(900);j.screenshot(path='/tmp/c3.png');ancho(j,'corregir');j.goto(B+f'#partida-{pid}');j.wait_for_timeout(700);j.screenshot(path='/tmp/c4.png');j.locator('.pilas a:has-text("Corregir")').click();j.wait_for_timeout(600);print('corrige en:',j.evaluate('location.hash')[:9],j.locator('.crea').count())
    pj=j.evaluate("location.hash.slice(7)");j.goto(B+'#'+pj);j.wait_for_timeout(500);print('cartel en la hoja:',j.locator('.corr').count(),'inyección',j.locator('.corr li b').count());print('jugador no puede pedir:',Q(j,"select public.pedir_correccion($1,$2,$3,'x')",[pid,j.evaluate('NUBE.yo.id'),pj]),'| intruso:',Q(x,"select public.pedir_correccion($1,$2,$3,'x')",[pid,j.evaluate('NUBE.yo.id'),pj]))
    j.locator('.corr [data-a=mandar]').click();j.wait_for_timeout(1200);print('reenvía:',toast(j),'| carteles',j.locator('.corr').count(),Q(j,'select estado,pedido from public.envios'));ref(dm);print('dm:',panel(dm));dm.wait_for_timeout(500);print('mesa:',dm.inner_text('.pilaE').replace('\n',' '))
    # retirar un pedido
    dm.click('[data-a=recE]');dm.wait_for_timeout(700);dm.click('dialog[open] [data-a=corrR]');dm.click('#avi .go');dm.wait_for_timeout(700);dm.click('[data-a=recE]');dm.wait_for_timeout(700);dm.click('dialog[open] [data-a=corrR]');dm.click('[data-avi=retira]');dm.wait_for_timeout(700);ref(j);print('retira:',toast(dm),Q(dm,'select pedido from public.envios'),'le queda al jugador',Q(j,"select count(*) n from public.avisos where tipo='corregir'"));dm.click('[data-a=recE]');dm.wait_for_timeout(700)
    dm.locator('dialog[open] [data-a=rec2]').first.click();dm.wait_for_timeout(1500);print('suma:',toast(dm));print('en la ficha:',dm.locator('[data-a=corrF]').count());dm.screenshot(path='/tmp/c5.png');dm.locator('[data-a=corrF]').first.click();dm.wait_for_timeout(200);dm.click('#avi .go');dm.wait_for_timeout(700);print(toast(dm));ref(j);print('jugador:',panel(j))
    dm.goto(B+f'?z#partida-{pid}');dm.wait_for_timeout(900);dm.locator('[data-a=verE]').first.click();dm.wait_for_timeout(600);dm.evaluate("document.querySelectorAll('dialog[open] details').forEach(d=>d.open=true)");dm.locator('dialog[open] .previa [data-h=ver]').first.click();dm.wait_for_timeout(200);print('en la web:',dm.locator('#hzd h2').inner_text().replace('\n',' / '));dm.click('#hzd [data-hzx]');dm.keyboard.press('Escape')
    # bardo: Aprendiz de mucho y repaso antes de sumar
    print('bardo:',j.evaluate("""async()=>{await RPG.datos();const f=(o)=>{const q=RPG.nuevoPJ('dnd5');Object.assign(q,o);return RPG.calc(q)},o=[1,2,5,9,17].map(lv=>[lv,f({cl:'bardo',lv}).pro('historia')]);const p=RPG.nuevoPJ('dnd5');Object.assign(p,{cl:'bardo',lv:3,su:'colegio-del-conocimiento',bg:'otro',sk:['persuasion','engano','acrobacias','arcanos','interpretacion','investigacion','percepcion','sigilo'],xk:['persuasion','engano'],we:['estoque']});const k=RPG.calc(p);return JSON.stringify([o,'guerrero',f({cl:'guerrero',lv:9}).pro('historia'),'multi',f({cl:'guerrero',lv:3,mc:[{cl:'bardo',lv:2}]}).pro('historia'),k.hf.map(f=>[f.id,f.v.length]),k.pro('persuasion'),k.pro('sigilo'),k.pro('historia'),RPG.repaso(p)])}"""))
    # permisos
    uj=j.evaluate('NUBE.yo.id')
    for n,p in(('intruso',x),('jugador',j)):print(n,'lee ajenos',Q(p,'select id from public.avisos where para<>auth.uid()'),'fechas',Q(p,"insert into public.citas(partida,cuando) values($1,now()+interval '1 day')",[pid]),'mensaje',Q(p,"select public.avisar_mesa($1,'x')",[pid]),'inventa',Q(p,"insert into public.avisos(para,tipo) values($1,'mensaje')",[uj]),'edita',Q(p,"update public.avisos set datos='{}'"),'función',Q(p,"select privado.avisa($1,$2,'mensaje','k','{}')",[uj,pid]))
    print('intruso ve fechas',Q(x,'select id from public.citas'),'| anónimo',dm.evaluate("async()=>[(await __S({sql:'select * from public.avisos',params:[]})).error?.message,(await __S({sql:'select * from public.mis_avisos()',params:[]})).error?.message]"))
    print('tope:',[Q(dm,"select public.avisar_mesa($1,'x')",[pid]) for _ in range(21)][-1])
    # borrar todos, salir, borrar la partida con fechas
    j.locator('.camp').first.click();j.wait_for_timeout(200);j.click('[data-avi=limpia]');j.click('[data-avi=limpia]');j.wait_for_timeout(400);print('borra todos:',Q(j,'select count(*) n from public.avisos'));j.click('#avi .x')
    Q(dm,"insert into public.citas(partida,cuando) values($1,now()+interval '2 hour')",[pid]);ref(j);panel(j);j.locator('.camp').first.click();j.click('[data-avi=limpia]');j.click('[data-avi=limpia]');j.wait_for_timeout(400);j.click('#avi .x');ref(j);print('recordatorio vigente tras borrar:',cuenta(j),Q(j,"select tipo from public.avisos"))
    print('borra partida:',Q(dm,'delete from public.partidas where id=$1 returning id',[pid]),Q(dm,'select count(*) n from public.avisos'),Q(j,'select count(*) n from public.avisos'))
    x.goto(B+'#cuenta');x.wait_for_timeout(500);x.click('[data-a=salir]');x.wait_for_timeout(700);print('al salir, campanas:',x.locator('.camp').count());b.close()
print('ERRORES',errs)
