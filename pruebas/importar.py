# Importar un personaje: PDF con texto, foto, revisión, creación y errores. La hoja de prueba es inventada.
import sys,os,time
from playwright.sync_api import sync_playwright
errs=[];U='http://localhost:8123/index.html';FK=open('supabase-falso.js').read();T='/tmp/gf-importar/';os.makedirs(T,exist_ok=True)
HOJA='''<body style="font:15px Arial;width:680px;margin:20px"><h1>Hoja de personaje</h1><p>Nombre: Bruna Sol<br>Jugador: Mari<br>Clase y nivel: Pícara 4<br>Subclase: Ladrón<br>Especie: Mediana<br>Trasfondo: Criminal</p><table border=1 cellpadding=6><tr><th>Fuerza</th><th>Destreza</th><th>Constitución</th><th>Inteligencia</th><th>Sabiduría</th><th>Carisma</th></tr><tr><td>8 (-1)</td><td>18 (+4)</td><td>14 (+2)</td><td>12 (+1)</td><td>10 (+0)</td><td>13 (+1)</td></tr></table><p>Clase de armadura: 15 &nbsp;&nbsp;&nbsp;&nbsp; Puntos de golpe: 31</p><p>Habilidades<br>Sigilo +8<br>Juego de manos +8<br>Percepción +2<br>Acrobacias +6<br>Engaño +3<br>Investigación +3<br>Historia +1</p><p>Idiomas: Común, Mediano, Jerga de ladrones, Élfico</p><p>Equipo: Armadura de cuero, Estoque, Arco corto, 20 flechas, Mochila, 45 po</p></body>'''
extra=sys.argv[1:]
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page(viewport={'width':720,'height':900},device_scale_factor=2);g.set_content(HOJA);g.pdf(path=T+'hoja.pdf',format='A4');g.screenshot(path=T+'hoja.png');g.screenshot(path=T+'hoja.jpg',type='jpeg');g.set_content('<h1 style="margin-top:300px">Lista de compras</h1><p>Pan y leche</p>');g.screenshot(path=T+'nada.png');open(T+'mal.pdf','wb').write(b'no soy un pdf');open(T+'x.txt','w').write('hola');g.close()
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.6,has_touch=True,is_mobile=True,color_scheme='dark');c.route('**/js/supabase.js',lambda r:r.fulfill(body=FK,content_type='text/javascript'));fuera=[];c.on('request',lambda q:fuera.append(q.url) if 'localhost' not in q.url and not q.url.startswith(('data:','blob:')) else None)
    p=c.new_page();p.set_default_timeout(90000);p.on('pageerror',lambda e:errs.append(str(e)+(e.stack or '')[:300]));p.on('console',lambda m:errs.append(m.text) if m.type=='error' and 'favicon' not in m.text and 'diacritics' not in m.text else None)
    p.goto(U+'#importar');p.wait_for_timeout(500);print('sin sesión:',p.inner_text('h1'));p.goto(U+'#registrarse');p.wait_for_timeout(300)
    for k,v in(('nombre','Mari'),('email','imp@x.com'),('clave','clave-larga-1'),('clave2','clave-larga-1')):p.fill(f'[name={k}]',v)
    p.click('form.cta .go');p.wait_for_timeout(800);p.goto(U+'#nuevo');p.wait_for_timeout(400);p.click('text=Importar PDF o foto');p.wait_for_timeout(500);print('entra:',p.inner_text('h1'));p.screenshot(path=T+'1.png')
    def sube(*f):p.set_input_files('#im-f',[x if '/' in x else T+x for x in f]);p.wait_for_function("()=>!document.querySelector('.barra')",timeout=120000);p.wait_for_timeout(200)
    for f in('x.txt','mal.pdf','nada.png'):sube(f);print(f,'->',p.inner_text('[role=alert]').replace('\n',' '))
    val=lambda:p.evaluate("()=>Object.fromEntries([...document.querySelectorAll('[data-im]')].filter(e=>!/^(nota|it)$/.test(e.dataset.im)).map(e=>[e.dataset.im,e.value]))")
    on=lambda a:p.locator(f'[data-a={a}][aria-pressed=true]').all_inner_texts()
    for f in('hoja.pdf','hoja.png','hoja.jpg'):
        t=time.time();sube(f);v=val();print(f,round(time.time()-t),'s',v,'| hab',on('imS'),'| armas',on('imW'),'| idiomas',on('imI'),'| marcados',p.locator('.fd.rev').count());f!='hoja.jpg' and p.click('[data-a=imX]')
    p.screenshot(path=T+'2.png');print('ancho',p.evaluate('document.documentElement.scrollWidth'))
    # corregir a mano y crear
    p.fill('[data-im=n]','');p.click('form[data-f=importar] .go');p.wait_for_timeout(200);print('sin nombre:',p.inner_text('.mal'));p.fill('[data-im=n]','Bruna <b>Sol</b>');p.select_option('[data-im="cls.0.lv"]','5') if 0 else p.fill('[data-im="cls.0.lv"]','5');p.keyboard.press('Tab');p.click('[data-a=imS][data-id=religion]');p.wait_for_timeout(200);p.fill('#im-h','Luz');p.keyboard.press('Tab');p.wait_for_timeout(300);p.click('form[data-f=importar] .go');p.wait_for_timeout(900)
    q=p.evaluate("()=>{const p=Object.values(JSON.parse(localStorage['personajes-'+NUBE.yo.id]))[0],k=RPG.calc(p);return[p.n,RPG.linea(p),p.listo,k.pg,k.ca,[...k.sk],p.xk,p.it.map(x=>x.q+' '+x.n),p.mon,p.sp,k.a]}");print('creado:',p.evaluate('location.hash')[:4],q,'| sin inyección',p.locator('h1 b').count());p.screenshot(path=T+'3.png')
    p.wait_for_timeout(1500);print('en la cuenta:',p.evaluate("async()=>(await __S({uid:NUBE.yo.id,sql:'select nombre from public.personajes',params:[]})).data"))
    # sobre un personaje vacío: conserva su id
    p.goto(U+'#nuevo');p.wait_for_timeout(300);p.click('[data-a=crear][data-s=dnd5]');p.wait_for_timeout(600);i=p.evaluate('location.hash').replace('#crear-','');p.click('text=Importar PDF o foto');p.wait_for_timeout(300);sube('hoja.pdf');p.click('form[data-f=importar] .go');p.wait_for_timeout(700);print('mismo id:',p.evaluate('location.hash')=='#'+i)
    if extra:
        p.goto(U+'#importar');p.wait_for_timeout(300);sube(*extra);v=val();print('extra',v,'| marcados',p.locator('.fd.rev').count());p.screenshot(path=T+'4.png');p.screenshot(path=T+'4c.png',full_page=True);p.evaluate("document.documentElement.dataset.astryxTheme='neutral'");p.emulate_media(color_scheme='light');p.screenshot(path=T+'5.png')
    print('pedidos afuera:',sorted({u.split('/')[2] for u in fuera}));b.close()
print('ERRORES',errs)
