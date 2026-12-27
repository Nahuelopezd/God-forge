# Botón al Caldero de ideas: aparece solo con el link en el mundo, lleva al personaje y avisa si falta la historia.
from playwright.sync_api import sync_playwright
import json,sys,time
errs=[];B='http://localhost:8123/';FK=open('supabase-falso.js').read();TH=sys.argv[1] if len(sys.argv)>1 else 'gothic';URL='https://claude.ai/artifact/Prueba123'
with sync_playwright() as pw:
    b=pw.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True,color_scheme='dark' if TH=='gothic' else 'light');c.route('**/js/supabase.js',lambda r:r.fulfill(body=FK,content_type='text/javascript'));c.route('https://claude.ai/**',lambda r:r.fulfill(body='<p>caldero</p>',content_type='text/html'))
    if TH!='gothic':c.add_init_script("localStorage['astryx-theme']='neutral'")
    p=c.new_page();p.set_default_timeout(6000);p.on('pageerror',lambda e:errs.append(str(e)+(e.stack or '')[:300]))
    p.goto(B+'#registrarse');p.fill('[name=nombre]','DM');p.fill('[name=email]',f'c{time.time()}@x.com');p.fill('[name=clave]','clave-larga-1');p.fill('[name=clave2]','clave-larga-1');p.click('form.cta .go');p.wait_for_timeout(900)
    pid=p.evaluate("async()=>{const p=await NUBE.sb.rpc('crear_partida',{p_nombre:'Astra',p_sys:'dnd5'});await NUBE.verPartidas();return p.data.id}");SQL="async a=>__S({uid:JSON.parse(localStorage.fake).user.id,sql:a[0],params:a[1]})"
    def pon(col,i,d):r=p.evaluate(SQL,['insert into public.fichas(partida,col,id,data) values($1,$2,$3,$4::jsonb) on conflict (partida,col,id) do update set data=excluded.data',[pid,col,i,json.dumps(d)]]);r.get('error') and print(r)
    for i,n,x in(('pj-feidon-row','Feidon Row','Lo dejaron de bebé en la puerta del Barón.'),('pj-7k71bj','Arlat','')):pon('entries',i,{'type':'pj','c':pid,'name':n,'status':'Activo','f':{'clase':'Bardo'},'body':x,'secret':'','rels':[],'tags':[]})
    def ficha(i):p.goto(B+'dirigir.html#mundo-'+pid);p.reload();p.wait_for_timeout(1700);p.goto(B+'dirigir.html#'+i);p.wait_for_timeout(300)
    bot=p.locator('text=Ideas con su historia');ficha('pj-feidon-row');print('sin link:',bot.count());pon('games',pid,{'desc':'','caldero':'javascript:alert(1)'});ficha('pj-feidon-row');print('link raro:',bot.count())
    pon('games',pid,{'desc':'','anillos':True,'caldero':URL});ficha('pj-feidon-row');print('con link:',bot.count(),bot.get_attribute('href'));p.screenshot(path='/tmp/K1.png');print('ancho',p.evaluate('document.documentElement.scrollWidth'))
    with c.expect_page() as n:bot.click()
    print('abre:',n.value.url);n.value.close();p.wait_for_timeout(900);d=p.evaluate(SQL,["select data from public.fichas where col='games' and partida=$1",[pid]])['data'][0]['data'];print('en la base:',{k:(v if k!='calderoPj' else v['id']) for k,v in d.items()})
    p.goto(B+'dirigir.html#pj-7k71bj');p.wait_for_timeout(300);bot.click();p.wait_for_timeout(200);print('sin historia:',p.inner_text('dialog[open] p'));p.screenshot(path='/tmp/K2.png');p.click('dialog[open] .go');p.wait_for_timeout(300);print('va a',p.evaluate('cur'));p.goto(B+'dirigir.html#indice');p.wait_for_timeout(300);print('índice:',p.locator('text=Abrir el Caldero').get_attribute('href'))
    b.close()
print('ERRORES',errs)
