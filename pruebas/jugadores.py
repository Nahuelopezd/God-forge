# Jugadores: se crean al sumar un personaje, se manejan a mano, y cada personaje se asocia a uno.
from playwright.sync_api import sync_playwright
errs=[];B='http://localhost:8123/';FK=open('supabase-falso.js').read()
with sync_playwright() as pw:
    b=pw.chromium.launch()
    def dev(n,tema='dark'):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.6,has_touch=True,is_mobile=True,color_scheme=tema);c.route('**/js/supabase.js',lambda r:r.fulfill(body=FK,content_type='text/javascript'));p=c.new_page();p.set_default_timeout(8000);p.on('pageerror',lambda e:errs.append(n+str(e)+(e.stack or '')[:300]));p.on('console',lambda m:errs.append(n+m.text) if m.type=='error' and 'favicon' not in m.text else None);return p
    def alta(p,n,e):p.goto(B+'#registrarse');p.wait_for_timeout(300);p.fill('[name=nombre]',n);p.fill('[name=email]',e);p.fill('[name=clave]','clave-larga-1');p.fill('[name=clave2]','clave-larga-1');p.click('form.cta .go');p.wait_for_timeout(700)
    toast=lambda:dm.locator('#toast').inner_text().replace('\n',' ')
    filas=lambda:[(x.locator('.jh a').inner_text(),x.locator('select').input_value(),x.locator('.chips a').all_inner_texts(),x.locator('p').count()) for x in dm.locator('.jug').all()]
    def ancho(n):w=dm.evaluate('document.documentElement.scrollWidth');w>390 and print('ANCHO',n,w)
    dm=dev('dm ');alta(dm,'Nahu','dmj@x.com');u=dev('u ');alta(u,'Uli','uj@x.com');l=dev('l ');alta(l,'Lucho12','lj@x.com')
    pid=dm.evaluate("async()=>{const p=await NUBE.sb.rpc('crear_partida',{p_nombre:'Astra',p_sys:'dnd5'});await NUBE.verPartidas();return p.data.id}");cod=dm.evaluate('NUBE.partidas[0].codigo')
    for p in(u,l):p.goto(B+f'#unirse-{cod}');p.wait_for_timeout(500);p.click('[data-a=unirse]');p.wait_for_timeout(800)
    PJ="async([id,n,j,env])=>{await RPG.datos();const p=RPG.nuevoPJ('dnd5');Object.assign(p,{n,jug:j,cl:'explorador',lv:3,es:'elfo',listo:1});RPG.host.set(p);if(env){await NUBE.enviar(id,p.id)}return RPG.codigo(p)}"
    u.evaluate(PJ,[pid,'Heberon','apodo',1]);c1=l.evaluate(PJ,[pid,'Arlat','Ulises',0])
    dm.goto(B+f'dirigir.html#mundo-{pid}');dm.wait_for_timeout(1800);dm.goto(B+'dirigir.html#modulo-jugador');dm.wait_for_timeout(500);print('vacío:',dm.locator('.jav').all_inner_texts());dm.screenshot(path='/tmp/j1.png');ancho('vacío')
    # sumar crea al jugador y lo une a su cuenta
    dm.goto(B+'dirigir.html#mesa');dm.wait_for_timeout(300);dm.click('[data-a=recE]');dm.wait_for_timeout(900);dm.locator('dialog[open] [data-a=rec2]').first.click();dm.wait_for_timeout(1000);print('ficha:',dm.inner_text('.quienj').replace('\n',' '))
    # por código, con el nombre de la hoja (el caso de Arlat)
    dm.goto(B+'dirigir.html#mesa');dm.wait_for_timeout(300);dm.click('main [data-a=recibir]');dm.fill('#rx',c1);dm.click('[data-a=rec1]');dm.wait_for_timeout(900);dm.locator('dialog[open] [data-a=rec2]').first.click();dm.wait_for_timeout(1000);print('por código:',dm.inner_text('.quienj').replace('\n',' '))
    dm.goto(B+'dirigir.html#modulo-jugador');dm.wait_for_timeout(500);print(filas(),'| sueltos',dm.locator('.jav').all_inner_texts())
    dm.click('[data-a=ctaE]');dm.wait_for_timeout(200);print('unir a:',dm.locator('dialog[open] .li b').all_inner_texts());dm.click('dialog[open] [data-a=close]');dm.click('[data-a=ctaN]');dm.wait_for_timeout(400);print('agrega:',toast(),'sueltos',dm.locator('.jav').count())
    # a mano
    for n,s in(('Mari <b>x</b>','Ocasional'),('Facu','Invitado')):dm.click('[data-a=nj]');dm.fill('#njf [name=n]',n);dm.select_option('#njf [name=s]',s);dm.click('#njf .go');dm.wait_for_timeout(300)
    dm.click('[data-a=nj]');dm.fill('#njf [name=n]','facu');dm.click('#njf .go');print('repetido:',dm.inner_text('#nje'));dm.click('dialog[open] [data-a=close]')
    dm.locator('.jug:has-text("Facu") select').select_option('Inactivo');dm.wait_for_timeout(400);print('estados:',filas(),'inyección',dm.locator('.jug b').count());dm.screenshot(path='/tmp/j2.png',full_page=True);ancho('lista')
    dm.click('.scroll [data-s=Inactivo]');dm.wait_for_timeout(200);print('filtro:',[f[0] for f in filas()],dm.locator('.scroll .chip').all_inner_texts());dm.click('.scroll [data-s=""]')
    # asociar desde Personajes
    dm.goto(B+'dirigir.html#modulo-pj');dm.wait_for_timeout(400);dm.click('.plus');dm.locator('dialog >> text=Personaje').first.click();dm.wait_for_timeout(200);dm.click('dialog >> text=Solo la ficha');dm.wait_for_timeout(300);dm.fill('[data-d=name]','Rieta');dm.click('#ed [type=submit] >> nth=0');dm.wait_for_timeout(500)
    dm.goto(B+'dirigir.html#modulo-pj');dm.wait_for_timeout(400);dm.click('.scroll [data-s="-"]');dm.wait_for_timeout(200);print('sin jugador:',dm.locator('.pjc h3').all_inner_texts());dm.click('.pjc [data-a=asoc]');dm.wait_for_timeout(200);dm.screenshot(path='/tmp/j3.png');dm.locator('dialog[open] .li:has-text("Mari")').click();dm.wait_for_timeout(300);print(toast());dm.click('.scroll [data-s=""]');dm.wait_for_timeout(300);dm.screenshot(path='/tmp/j4.png',full_page=True);ancho('personajes');print('personajes:',dm.locator('.pjc>.b').all_inner_texts())
    dm.locator('.pjc:has-text("Rieta") [data-a=asoc]').click();dm.fill('#asn','Damian');dm.click('#asf .b >> nth=0');dm.wait_for_timeout(300);print(toast());dm.locator('.pjc:has-text("Heberon") [data-a=asoc]').click();dm.click('dialog[open] [data-j=""]');dm.wait_for_timeout(300);print(toast());dm.locator('.pjc:has-text("Heberon") [data-a=asoc]').click();dm.wait_for_timeout(200);print('propone crear:',dm.locator('[data-a=asoN]').count());dm.locator('dialog[open] .li:has-text("Uli") >> nth=0').click();dm.wait_for_timeout(300)
    # desde el jugador
    dm.goto(B+'dirigir.html#modulo-jugador');dm.wait_for_timeout(400);dm.locator('.jug:has-text("Lucho12") [data-a=sumaP]').click();dm.wait_for_timeout(300);dm.locator('dialog[open] .li:has-text("Rieta")').click();dm.wait_for_timeout(300);dm.click('dialog[open] [data-a=close]');dm.wait_for_timeout(200);print('pasa a Lucho12:',filas());dm.locator('.jug .jh a:has-text("Lucho12")').click();dm.wait_for_timeout(400);print('su ficha:',dm.inner_text('main').replace('\n',' / ')[:260]);dm.screenshot(path='/tmp/j5.png')
    # queda guardado, y una actualización no duplica
    dm.wait_for_timeout(900);dm.goto(B+'dirigir.html?x#modulo-jugador');dm.wait_for_timeout(1600);a=filas();u.evaluate("async id=>{const p=Object.values(JSON.parse(localStorage['personajes-'+NUBE.yo.id]))[0];p.lv=4;RPG.host.set(p);await NUBE.enviar(id,p.id)}",pid);dm.goto(B+'dirigir.html?y#mesa');dm.wait_for_timeout(1600);dm.click('[data-a=recE]');dm.wait_for_timeout(800);dm.locator('dialog[open] [data-a=rec2]').first.click();dm.wait_for_timeout(900);dm.goto(B+'dirigir.html#modulo-jugador');dm.wait_for_timeout(400);print('después de recargar y actualizar igual:',[x[0] for x in filas()]==[x[0] for x in a],len(a))
    # eliminar: los personajes quedan sin jugador y se puede deshacer
    q=lambda sql,ps:dm.evaluate("async a=>(await __S({uid:JSON.parse(localStorage.fake).user.id,sql:a[0],params:a[1]}))",[sql,ps])
    antes=filas();n=antes[0][0];t=dm.locator('.jug').first;t.locator('[data-a=delJ]').click();dm.wait_for_timeout(300);print('eliminar',n,':',dm.inner_text('dialog[open]').replace('\n',' ')[:330]);dm.screenshot(path='/tmp/j7.png');dm.click('dialog[open] [data-a=close]');print('cancelar no toca nada:',filas()==antes,'| sueltos antes',dm.locator('.jav').all_inner_texts())
    con=dm.locator('.jug:has-text("Lucho12")');con.locator('[data-a=delJ]').click();dm.wait_for_timeout(300);dm.click('[data-a=delJ2]');dm.wait_for_timeout(500);print(toast(),'| sigue',con.count(),'| se ofrece de nuevo',dm.locator('.jav').count());dm.click('#toast button');dm.wait_for_timeout(500);print('deshacer:',filas()==antes)
    con.locator('[data-a=delJ]').click();dm.wait_for_timeout(300);dm.check('#djc');dm.click('[data-a=delJ2]');dm.wait_for_timeout(1200);print(toast(),'| se ofrece',dm.locator('.jav').count())
    dm.goto(B+'dirigir.html?z#modulo-jugador');dm.wait_for_timeout(1600);print('recargado:',[x[0] for x in filas()],'sueltos',dm.locator('.jav').count(),'miembros',q('select count(*) from public.miembros where partida=$1',[pid]))
    dm.goto(B+'dirigir.html#modulo-pj');dm.wait_for_timeout(400);dm.click('.scroll [data-s="-"]');dm.wait_for_timeout(200);print('sin jugador:',dm.locator('.pjc h3').all_inner_texts());dm.goto(B+'dirigir.html#modulo-jugador');dm.wait_for_timeout(300)
    dm.locator('.jug .jh a').first.click();dm.wait_for_timeout(400);dm.locator('main [data-a=del]').first.click();dm.wait_for_timeout(200);dm.click('[data-a=delJ2]');dm.wait_for_timeout(500);print('desde la ficha:',toast(),dm.evaluate('location.hash'))
    dm.evaluate("document.documentElement.dataset.astryxTheme='neutral'");dm.wait_for_timeout(200);dm.screenshot(path='/tmp/j6.png',full_page=True);b.close()
print('ERRORES',errs)
