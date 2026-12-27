# Versión: recarga sola cuando no se está haciendo nada, avisa si hay algo a medias y no queda dando vueltas.
from playwright.sync_api import sync_playwright
import re,sys,time
errs=[];B='http://localhost:8123/';FK=open('supabase-falso.js').read();TH=sys.argv[1] if len(sys.argv)>1 else 'gothic'
VOLVER="document.dispatchEvent(new Event('visibilitychange'))"
with sync_playwright() as pw:
    b=pw.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True,color_scheme='dark' if TH=='gothic' else 'light')
    if TH!='gothic':c.add_init_script("localStorage['astryx-theme']='neutral'")
    c.add_init_script("{const d=Date.now.bind(Date);Date.now=()=>d()+(+sessionStorage.reloj||0)}")
    c.route('**/js/supabase.js',lambda r:r.fulfill(body=FK,content_type='text/javascript'))
    pub={'v':'','queda':''};car=[]
    def pag(r):
        # «queda»: el servidor entrega la página vieja al navegar aunque anuncie la nueva
        nav=r.request.is_navigation_request();nav and car.append(1);
        if not pub['v']:return r.continue_()# sin simular nada: si no, Chrome bloquea la base local
        o=r.fetch();t=o.text();v=(pub['queda'] if nav and pub['queda'] else pub['v']);r.fulfill(response=o,body=re.sub(r'\?v=\w+','?v='+v,t) if v else t)
    c.route(re.compile(r'8123/(index\.html|dirigir\.html)?($|[?#])'),pag)
    p=c.new_page();p.set_default_timeout(6000);p.on('pageerror',lambda e:errs.append(str(e)+(e.stack or '')[:300]))
    def pasa(ms=30000):p.evaluate(f"sessionStorage.reloj=(+sessionStorage.reloj||0)+{ms}");p.evaluate(VOLVER);p.wait_for_timeout(1500)
    n=lambda:len(car);v=lambda:p.evaluate('GF_VERSION.v');av=lambda:p.locator('#nuev').inner_text().replace('\n',' ') if p.locator('#nuev').count() else '-'
    p.goto(B);p.wait_for_timeout(1300);v0=v();print('abre sin novedades:',n(),'carga,',av())
    pasa();print('vuelve sin novedades:',n(),av())
    pub['v']='20991231a';pasa();print('vuelve con novedades: carga',n(),v(),'|',av());p.screenshot(path='/tmp/V1.png');p.wait_for_timeout(3500);print('el aviso se va:',av())
    pasa();print('ya está al día:',n(),av())
    p.evaluate("location.hash='registrarse'");p.wait_for_timeout(300);p.fill('[name=nombre]','Ana');pub['v']='20991231b';pasa();print('a medio escribir: carga',n(),'| avisa:',av(),'| sigue',p.input_value('[name=nombre]'));p.screenshot(path='/tmp/V2.png');print('ancho',p.evaluate('document.documentElement.scrollWidth'))
    p.click('[data-ver=no]');pasa();print('después no insiste:',av());pub['v']='20991231c';pasa();p.click('[data-ver=ir]');p.wait_for_timeout(1200);print('toca Actualizar:',n(),v())
    p.evaluate("location.hash=''");p.wait_for_timeout(200);pub['v']='20991231d';pub['queda']='20991231c';a=n();pasa();pasa();print('servidor atrasado: una sola recarga',n()-a,'|',av());pub['queda']=''
    p.click('[data-ver=ir]');p.wait_for_timeout(1200);pub['v']='20200101a';a=n();pasa();print('no vuelve a una más vieja:',n()-a,v())
    pub['v']='';p.evaluate("sessionStorage.clear()");p.reload();p.wait_for_timeout(900)
    # gestor: solo se fija que cargue, con su botón
    p.goto(B+'#registrarse');p.fill('[name=nombre]','DM');p.fill('[name=email]',f'v{time.time()}@x.com');p.fill('[name=clave]','clave-larga-1');p.fill('[name=clave2]','clave-larga-1');p.click('form.cta .go');p.wait_for_timeout(900)
    pid=p.evaluate("async()=>{const p=await NUBE.sb.rpc('crear_partida',{p_nombre:'Astra',p_sys:'dnd5'});await NUBE.verPartidas();return p.data.id}");p.goto(B+f'dirigir.html#mundo-{pid}');p.wait_for_timeout(1500);p.goto(B+'dirigir.html#indice');p.wait_for_timeout(300);p.click('[data-a=actua]');p.wait_for_timeout(500);print('índice:',p.inner_text('#toast'));p.locator('[data-a=actua]').scroll_into_view_if_needed();p.screenshot(path='/tmp/V3.png')
    p.goto(B+'dirigir.html#modulo-lugar');p.wait_for_timeout(200);p.click('[data-a=nuevoL][data-n=reino]');p.wait_for_timeout(200);p.locator('h1,h2,.lab').first.click();pub['v']='20991231a';a=n();pasa();print('editando una ficha:',n()-a,'|',av());print('franja:',p.evaluate("(()=>{const f=document.querySelector('.franja'),r=f.getBoundingClientRect(),s=getComputedStyle(f);return [f.parentNode.tagName,r.top,r.width,r.height,s.position,s.backgroundColor,s.webkitBackgroundClip]})()"))
    b.close()
print('ERRORES',errs)
