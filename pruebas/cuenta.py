import json
from playwright.sync_api import sync_playwright
errs=[];U='http://localhost:8123/index.html';FK=open('supabase-falso.js').read()
with sync_playwright() as pw:
    b=pw.chromium.launch()
    def dev(n):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.6,has_touch=True,is_mobile=True,color_scheme='dark',permissions=['clipboard-read','clipboard-write']);c.route('**/js/supabase.js',lambda r:r.fulfill(body=FK,content_type='text/javascript'))
        p=c.new_page();p.set_default_timeout(8000);p.on('pageerror',lambda e:errs.append(n+str(e)+(e.stack or '')[:300]));p.on('console',lambda m:errs.append(n+m.text) if m.type=='error' and 'favicon' not in m.text else None);p.goto(U);p.wait_for_timeout(500);return p
    toast=lambda p:p.locator('#toast').inner_text().replace('\n',' ')
    def crear(p,n,e,cl='clave-larga-1'):
        x=p.locator('[data-a=modo][data-m=crear]');x.count() and x.click();p.fill('[name=nombre]',n);p.fill('[name=email]',e);p.fill('[name=clave]',cl);p.fill('[name=clave2]',cl);p.click('form.cta .go');p.wait_for_timeout(700)
    dm=dev('dm ');dm.goto(U+'#partidas');dm.wait_for_timeout(200)
    dm.click('[data-a=modo][data-m=crear]');dm.fill('[name=nombre]','Nahu');dm.fill('[name=email]','dm@x.com');dm.fill('[name=clave]','corta');dm.click('form.cta .go');dm.wait_for_timeout(100);print('corta:',dm.inner_text('.mal'));dm.fill('[name=clave]','clave-larga-1');dm.click('form.cta .go');print('sin repetir:',dm.inner_text('.mal'));dm.fill('[name=clave2]','clave-larga-2');dm.click('form.cta .go');dm.wait_for_timeout(100);print('distinta:',dm.inner_text('.mal'),'cuenta',dm.evaluate('!!NUBE.yo'))
    O=dm.locator('.ojo button');O.nth(0).tap();print('ojo:',dm.get_attribute('[name=clave]','type'),dm.get_attribute('[name=clave2]','type'),O.nth(0).get_attribute('aria-label'),dm.input_value('[name=clave]'));dm.screenshot(path='/tmp/r_oscuro.png');O.nth(1).tap()
    dm.evaluate("document.documentElement.dataset.astryxTheme='neutral'");dm.emulate_media(color_scheme='light');dm.screenshot(path='/tmp/r_claro.png');dm.emulate_media(color_scheme='dark');dm.evaluate("document.documentElement.dataset.astryxTheme='gothic'")
    dm.fill('[name=clave2]','clave-larga-1');print('coincide:',repr(dm.inner_text('.mal')));dm.click('form.cta .go');dm.wait_for_timeout(900)
    dm.click('a[href="#nueva-partida"]');dm.wait_for_timeout(200);dm.fill('form[data-f=partida] [name=nombre]','Prueba');dm.click('form[data-f=partida] button');dm.wait_for_timeout(700);print('partida',dm.evaluate('location.hash')[:9],dm.inner_text('h1'));dm.click('[data-a=copL]');dm.wait_for_timeout(100);inv=dm.evaluate('navigator.clipboard.readText()');print(inv);link=inv.split(' ')[-1]
    # jugador: ya tenía un personaje local, entra por el link
    j=dev('j ');j.evaluate("async()=>{await RPG.datos();const p=RPG.nuevoPJ('dnd5',{n:'Prueba',cl:'explorador',lv:3,su:'x-expl-drakewarden',es:'elfo',bg:'acolito',listo:1,upd:5});localStorage.personajes=JSON.stringify({[p.id]:p})}")
    j.goto(link);j.reload();j.wait_for_timeout(700);print('invitado:',j.inner_text('.portada').replace('\n',' '));crear(j,'Uli','uli@x.com');j.wait_for_timeout(300);j.click('[data-a=unirse]');j.wait_for_timeout(1200);print('en',j.inner_text('h1'))
    j.goto(U+'#');j.wait_for_timeout(500);print('suelto:',j.locator('.falta').first.inner_text().replace('\n',' '));j.click('[data-a=pasar]');j.wait_for_timeout(1800);print('nube',j.evaluate("NUBE.estado"),'local viejo',j.evaluate('localStorage.personajes'))
    j.goto(U+'#partidas');j.wait_for_timeout(400);j.click('a.li');j.wait_for_timeout(900);j.click('[data-a=mandar]');j.wait_for_timeout(900);print(toast(j))
    dm.click('[data-a=refr]');dm.wait_for_timeout(700);print('bandeja:',dm.locator('.pilas').inner_text().replace('\n',' '))
    dm.click('[data-a=verE]');dm.wait_for_timeout(200);print('hoja dm:',dm.locator('dialog').inner_text().replace('\n',' ')[:120]);dm.keyboard.press('Escape')
    # segundo dispositivo del jugador
    k=dev('k ');k.goto(U+'#iniciar-sesion');k.wait_for_timeout(200);k.fill('[name=email]','uli@x.com');k.fill('[name=clave]','mal-mal-mal');k.click('form.cta .go');k.wait_for_timeout(300);print('mala:',k.inner_text('.mal'));k.fill('[name=clave]','clave-larga-1');k.click('form.cta .go');k.wait_for_timeout(1200);print('otro equipo:',k.locator('.lado').first.locator('.li b').all_inner_texts())
    k.evaluate("()=>{const p=RPG.host.get(Object.keys(JSON.parse(localStorage['personajes-'+NUBE.yo.id]))[0]);p.lv=4;RPG.host.set(p)}");k.wait_for_timeout(1800);j.evaluate('NUBE.bajar()');j.wait_for_timeout(500);print('sincroniza nivel',j.evaluate("Object.values(JSON.parse(localStorage['personajes-'+NUBE.yo.id]))[0].lv"))
    # sin conexión
    k.route('**localhost:8124**',lambda r:r.abort());k.evaluate("()=>{const p=RPG.host.get(Object.keys(JSON.parse(localStorage['personajes-'+NUBE.yo.id]))[0]);p.lv=5;RPG.host.set(p)}");k.wait_for_timeout(1700);print('sin red',k.evaluate('NUBE.estado'));k.unroute('**localhost:8124**');k.evaluate('NUBE.subir()');k.wait_for_timeout(500);print('vuelve',k.evaluate('NUBE.estado'))
    errs[:]=[e for e in errs if 'ERR_FAILED' not in e]
    # intruso
    x=dev('x ');x.goto(U+'#iniciar-sesion');x.wait_for_timeout(200);crear(x,'Otro','otro@x.com');x.wait_for_timeout(400)
    pid=dm.evaluate("NUBE.partidas[0].id");uli=j.evaluate('NUBE.yo.id');pj=j.evaluate("Object.keys(JSON.parse(localStorage['personajes-'+NUBE.yo.id]))[0]")
    Q=lambda p,s,a=[]:p.evaluate("async([s,a])=>{const r=await __S({uid:NUBE.yo?.id,sql:s,params:a});return r.error?.message||r.data}",[s,a])
    print('--- permisos');print('intruso ve personajes',Q(x,'select id from public.personajes'),'envíos',Q(x,'select pj from public.envios'),'partidas',Q(x,'select id from public.partidas'),'perfiles',len(Q(x,'select id from public.perfiles')),'miembros',Q(x,'select * from public.miembros'))
    print('intruso envía:',Q(x,'select public.enviar_personaje($1,$2)',[pid,pj]));print('intruso escribe ajeno:',Q(x,"insert into public.personajes(dueno,id,sys,data) values($1,'pj-z','dnd5','{}')",[uli]));print('intruso marca:',Q(x,"select public.marcar_envio($1,$2,$3,'nuevo')",[pid,uli,pj]));print('intruso se mete directo:',Q(x,'insert into public.miembros(partida,usuario) values($1,$2)',[pid,x.evaluate('NUBE.yo.id')]))
    print('dm ve personajes del jugador (tabla)',Q(dm,'select id from public.personajes'),'envíos',len(Q(dm,'select pj from public.envios')));print('jugador renombra partida:',Q(j,"update public.partidas set nombre='x' returning id"),'| cambia código dm:',Q(dm,"update public.partidas set codigo='AAAAAAAA'"));print('jugador borra partida:',Q(j,'delete from public.partidas returning id'));print('helper privado:',Q(x,'select privado.codigo()'))
    print('anónimo:',x.evaluate("async()=>[(await __S({sql:'select * from public.personajes',params:[]})).error?.message,(await __S({sql:\"select public.crear_partida('a','dnd5')\",params:[]})).error?.message]"))
    j.goto(U+'#partida-'+pid);j.wait_for_timeout(600);j.click('[data-a=irme]');j.wait_for_timeout(600);print('se fue',j.evaluate('location.hash'),j.evaluate('NUBE.partidas.length'))
    # salir limpia
    j.goto(U+'#cuenta');j.wait_for_timeout(300);j.click('[data-a=salir]');j.wait_for_timeout(700);print('al salir',j.evaluate("Object.keys(localStorage).filter(k=>/personajes-/.test(k))"),j.locator('.pc').count())
    # sin sesión: solo consulta
    s=dev('s ');print('afuera:',s.locator('.navj a').count(),s.locator('.acc a').all_inner_texts(),[x for x in s.locator('.sec .li b').all_inner_texts()])
    for h in('personajes','nuevo','partidas','nueva-partida','partida-'+pid,'cuenta','crear-pj-x','pj-x','mesa-dnd5-abc-mi-mundo','nuevo-dnd5-abc-mi-mundo.ficha1.ana.lia'):
        s.goto(U+'?'+h[:9]+'#'+h);s.wait_for_timeout(300);print('  ',h[:20],'|',s.inner_text('h1'),'| form',s.locator('form.cta').count(),'| hoja',s.locator('.crea,.hoja,.pc').count())
    for h in('wiki','wiki-dnd5-hechizos','aprender','aprender-dnd5'):s.goto(U+'#'+h);s.wait_for_timeout(400);print('  ',h,'|',s.inner_text('h1'),s.locator('form.cta').count())
    s.goto(U+'?z#nuevo-dnd5-abc-mi-mundo.ficha1.ana.lia');s.wait_for_timeout(300);crear(s,'Ana','ana@x.com');s.wait_for_timeout(700);print('link viejo tras registrarse:',s.evaluate('location.hash')[:9],s.locator('.crea').count(),s.locator('[data-hf=n]').input_value())
    # link de email vencido, e invitación que se recuerda al confirmar
    v=dev('v ');v.goto(U+'?v#error=access_denied&error_code=otp_expired&error_description=x');v.wait_for_timeout(500);print('vencido:',v.inner_text('.falta')[:32],v.evaluate('location.hash'))
    v.goto(link);v.wait_for_timeout(600);v.goto(U+'?w#iniciar-sesion');v.wait_for_timeout(400);crear(v,'Vera','vera@x.com');v.wait_for_timeout(500);print('el email vuelve a:',v.evaluate('__vuelve'));print('vuelve a la invitación:',v.evaluate('location.hash')[:8],v.locator('[data-a=unirse]').count(),'recordada',repr(v.evaluate("localStorage.getItem('gf-invita')")))
    k.goto(U+'#cuenta');k.wait_for_timeout(300);k.click('[data-a=borrarC]');k.click('[data-a=borrarC2]');k.wait_for_timeout(700);print('cuenta borrada',toast(k),Q(dm,'select pj from public.envios'))
    dm.goto(U+'#aprender');dm.wait_for_timeout(200);print('ancho',dm.evaluate('document.documentElement.scrollWidth'));b.close()
print('ERRORES',errs)
