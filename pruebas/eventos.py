# Eventos: fecha del mundo, orden, meses propios, relación con lugares, Mesa y compatibilidad con fichas raras.
from playwright.sync_api import sync_playwright
import json,sys,time
errs=[];B='http://localhost:8123/';FK=open('supabase-falso.js').read();TH=sys.argv[1] if len(sys.argv)>1 else 'gothic'
with sync_playwright() as pw:
    b=pw.chromium.launch()
    def dev(w=390,h=844):
        m=w<700;c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if m else 1,has_touch=m,is_mobile=m,color_scheme='dark' if TH=='gothic' else 'light');c.route('**/js/supabase.js',lambda r:r.fulfill(body=FK,content_type='text/javascript'));p=c.new_page();p.set_default_timeout(6000);p.on('pageerror',lambda e:errs.append(str(e)+(e.stack or '')[:300]));p.on('console',lambda m:errs.append(m.text) if m.type=='error' and 'favicon' not in m.text else None)
        if TH!='gothic':c.add_init_script("localStorage['astryx-theme']='neutral'")
        return p
    n=[0]
    def foto(p,t,full=False):n[0]+=1;p.wait_for_timeout(450);W=p.viewport_size['width'];w=p.evaluate('document.documentElement.scrollWidth');p.screenshot(path=f'/tmp/E{n[0]:02d}.png',full_page=full);w>W and print('ANCHO',t,w)
    p=dev();p.goto(B+'#registrarse');p.fill('[name=nombre]','DM');mail=f'e{time.time()}@x.com';p.fill('[name=email]',mail);p.fill('[name=clave]','clave-larga-1');p.fill('[name=clave2]','clave-larga-1');p.click('form.cta .go');p.wait_for_timeout(900)
    pid=p.evaluate("async()=>{const p=await NUBE.sb.rpc('crear_partida',{p_nombre:'Astra',p_sys:'dnd5'});await NUBE.verPartidas();return p.data.id}")
    SQL="async a=>__S({uid:JSON.parse(localStorage.fake).user.id,sql:a[0],params:a[1]})"
    def pon(i,t,nom,f={},st='Vivo',**k):
        r=p.evaluate(SQL,['insert into public.fichas(partida,col,id,data) values($1,$2,$3,$4::jsonb)',[pid,'entries',i,json.dumps({'type':t,'c':pid,'name':nom,'status':st,'f':f,'body':'','secret':'','rels':[],'tags':[],**k})]]);r.get('error') and print(r)
    pon('lugar-merida','lugar','Merida',{'niv':'reino'},'Conocido');pon('lugar-puerto','lugar','Puerto Corona',{'niv':'ciudad','en':['lugar-merida']},'Conocido');pon('npc-elia','npc','Reina Elia',{'lugar':['lugar-puerto']});pon('sesion-1','sesion','El festival',{'num':3,'camp':'Temporada 1','fecha':'2027-01-09'},'Planeada')
    p.goto(B+f'dirigir.html#mundo-{pid}');p.wait_for_timeout(1500)
    print('mesa sin eventos: sección',p.locator('h2:has-text("Próximos eventos")').count(),'| carta',p.locator('.taro .a-evento b').inner_text(),p.locator('.taro .car').count())
    p.locator('.taro .a-evento').scroll_into_view_if_needed();foto(p,'mesa con la carta');p.click('.taro .a-evento');foto(p,'vacío')
    # crear, con meses propios
    p.click('.empty [data-a=create]');p.wait_for_timeout(300);p.fill('#e-name','Festival de las Rosas');p.fill('#f-cud','12');p.select_option('#f-cum','3');p.fill('#f-cua','1024');p.select_option('#f-tipo','Fiesta o feria');foto(p,'editor');p.screenshot(path='/tmp/EA.png',full_page=True)
    p.click('[data-a=mesesE]');p.wait_for_timeout(200);foto(p,'meses');p.fill('[name=m]','Hielo\nDeshielo\n Floral \n\nFuego');p.click('#mesf .go');p.wait_for_timeout(400);print('meses:',p.locator('#f-cum option').all_inner_texts(),'| elegido',p.locator('#f-cum').evaluate('s=>s.selectedOptions[0].text'),'| nombre sigue:',p.input_value('#e-name'))
    p.click('[data-a=ref][data-k=donde]');p.wait_for_timeout(200);p.click('dialog[open] .li:has-text("Puerto Corona")');p.click('dialog[open] [data-a=close]');p.click('[data-a=ref][data-k=quien]');p.wait_for_timeout(200);p.click('dialog[open] .li:has-text("Reina Elia")');p.click('dialog[open] [data-a=close]');p.click('[data-a=ref][data-k=ses]');p.wait_for_timeout(200);p.click('dialog[open] .li:has-text("El festival")');p.click('dialog[open] [data-a=close]')
    p.fill('#t-f-sino','El duque anuncia el compromiso y [[Reina Elia]] queda sola.');p.fill('#t-body','Tres días de música en el puerto.');p.click('#ed [type=submit]');p.wait_for_timeout(500);foto(p,'ficha');p.screenshot(path='/tmp/EB.png',full_page=True);print('ficha:',p.inner_text('h1'),'|',[x.replace('\n',': ') for x in p.locator('.dl > div').all_inner_texts()])
    fid=p.evaluate("cur");p.wait_for_timeout(1200);print('en la base:',p.evaluate(SQL,["select data->'f'->'cuando' c,data->>'status' s from public.fichas where id=$1",[fid]])['data'],p.evaluate(SQL,["select data->'meses' m from public.fichas where col='games' and partida=$1",[pid]])['data'])
    # desde un lugar: hereda el año y vuelve al lugar
    p.goto(B+'dirigir.html#lugar-puerto');p.wait_for_timeout(300);print('en el puerto:',p.locator('.fi .li').all_inner_texts());p.click('[data-a=creaEn][data-t=evento]');p.wait_for_timeout(300);print('año que propone:',p.input_value('#f-cua'),'| lugar',p.locator('[data-r=ref-donde] .chip').first.inner_text());p.fill('#e-name','Llega la flota');p.fill('#f-cud','2');p.select_option('#f-cum','1');p.select_option('#e-status','En curso');p.click('#ed [type=submit]');p.wait_for_timeout(500);foto(p,'lugar',True);print('vuelve a',p.inner_text('h1'),p.locator('.fi .li b').all_inner_texts())
    # orden y rarezas
    for i,(nom,st,c) in enumerate((('Guerra Sagrada','Ya pasó',{'a':-300}),('Coronación','Ya pasó',{'a':1020,'m':2,'d':1}),('Eclipse','Por venir',{'m':4}),('Torneo','Por venir',{'a':1024,'m':3,'d':3}),('Visita del rey','Por venir',{'a':1025}),('Sin fecha','Por venir',None),('Ataque al faro','Evitado',{'d':9}),('Mes que ya no existe','Por venir',{'m':11,'d':5}),('Raro','Por venir','<img src=x onerror=alert(1)>'),('Raro 2','Por venir',{'d':'<b>','m':'x','a':[1]}))):
        pon(f'evento-{i}','evento',nom,{'cuando':c} if c is not None else {},st)
    p.reload();p.wait_for_timeout(1700);p.goto(B+'dirigir.html#modulo-evento');foto(p,'módulo');p.screenshot(path='/tmp/EC.png',full_page=True)
    for s in p.locator('.evs').all():print(' ',s.locator('h2').inner_text(),list(zip(s.locator('h3').all_inner_texts(),s.locator('.card p').all_inner_texts())))
    p.click('[data-a=flt][data-s="Ya pasó"]');print('filtro:',p.locator('.evs h3').all_inner_texts());p.click('[data-a=flt][data-s=""]');p.fill('#mq','floral');p.wait_for_timeout(150);print('busca floral:',p.locator('.evs h3').all_inner_texts());p.fill('#mq','')
    p.goto(B+'dirigir.html#mesa');p.wait_for_timeout(400);p.locator('h2:has-text("Próximos eventos")').scroll_into_view_if_needed();foto(p,'mesa');print('mesa:',p.locator('.sec:has(h2:has-text("Próximos eventos")) h3').all_inner_texts())
    p.goto(B+'dirigir.html#lugar-merida');p.wait_for_timeout(300);print('Merida, adentro:',[x.replace('\n',' / ') for x in p.locator('.fi .li').all_inner_texts()])
    p.click('.plus');p.wait_for_timeout(300);foto(p,'crear');print('crear:',p.locator('dialog[open] .mod').count());p.click('dialog[open] [data-a=close]')
    # estado, duplicar, borrar y deshacer; cancelar sin tocar no avisa
    p.goto(B+'dirigir.html#evento-1');p.wait_for_timeout(300);p.click('[data-a=status]');p.click('dialog[open] [data-s="Evitado"]');p.wait_for_timeout(200);print('estado:',p.locator('[data-a=status]').inner_text());p.click('[data-a=edit]');p.wait_for_timeout(200);p.click('.top [data-a=cancel]');p.wait_for_timeout(300);print('cancelar sin cambios:',p.evaluate('cur'),p.locator('dialog[open]').count())
    p.click('[data-a=del]');p.click('[data-a=del2]');p.wait_for_timeout(300);print('borrado:',p.evaluate("all('evento').length"));p.click('#toast button');p.wait_for_timeout(300);print('deshacer:',p.evaluate("all('evento').length"),p.inner_text('h1'))
    # meses comunes otra vez, y un lugar «plaza» usa la ilustración nueva
    p.goto(B+'dirigir.html#modulo-evento');p.click('[data-a=mesesE]');p.click('[data-a=mesesN]');p.click('#mesf .go');p.wait_for_timeout(300);print('comunes:',p.evaluate("[part().meses,fechaE(ent(all('evento').find(e=>e.name==='Festival de las Rosas').id)),fechaE({f:{cuando:{m:13,d:2}}}),fechaE({f:{cuando:{d:3,a:9}}})]"),'| plaza:',p.evaluate("arteE({id:'q',type:'lugar',name:'Plaza mayor',f:{niv:'loc'}})"))
    d=dev(1280,800);d.goto(B+'#iniciar-sesion');d.fill('[name=email]',mail);d.fill('[name=clave]','clave-larga-1');d.click('form.cta .go');d.wait_for_timeout(900);d.goto(B+f'dirigir.html#mundo-{pid}');d.wait_for_timeout(1300);foto(d,'compu mesa',True);d.goto(B+'dirigir.html#modulo-evento');foto(d,'compu módulo',True);d.goto(B+'dirigir.html#lugar-puerto');foto(d,'compu lugar',True);d.set_viewport_size({'width':1500,'height':900});d.goto(B+'dirigir.html#mesa');foto(d,'compu ancha',True)
    b.close()
print('ERRORES',errs)
