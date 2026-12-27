# Notificaciones: alta, cola, recordatorios, permisos, el service worker y el botón. El envío real se prueba con el teléfono.
import json,subprocess
from playwright.sync_api import sync_playwright
errs=[];B='http://localhost:8123/';FK=open('supabase-falso.js').read()
# suscripción imitada: el navegador de prueba no se conecta al servicio de Google
FALSO="""(()=>{const kp=Uint8Array.from({length:65},(_,i)=>i?i:4),au=new Uint8Array(16).fill(7);let s=null;const mk=k=>({endpoint:'https://fcm.googleapis.com/fcm/send/'+(localStorage.dev||=Math.random().toString(36).slice(2)),options:{applicationServerKey:k},getKey:n=>n==='auth'?au.buffer:kp.buffer,async unsubscribe(){s=null;return true}});
PushManager.prototype.getSubscription=async()=>s;PushManager.prototype.subscribe=async o=>s=mk(o.applicationServerKey);Notification.requestPermission=async()=>{window.__pidio=1;Object.defineProperty(Notification,'permission',{get:()=>'granted',configurable:true});return'granted'};Object.defineProperty(Notification,'permission',{get:()=>window.__perm||'default',configurable:true})})()"""
IPHONE='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
with sync_playwright() as pw:
    b=pw.chromium.launch()
    def dev(n,tema='dark',**o):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.6,has_touch=True,is_mobile=True,color_scheme=tema,timezone_id='America/Argentina/Cordoba',**o);c.route('**/js/supabase.js',lambda r:r.fulfill(body=FK,content_type='text/javascript'));c.add_init_script(FALSO)
        p=c.new_page();p.set_default_timeout(8000);p.on('pageerror',lambda e:errs.append(n+str(e)+(e.stack or '')[:300]));p.on('console',lambda m:errs.append(n+m.text) if m.type=='error' and 'favicon' not in m.text else None);return p
    def alta(p,n,e):p.goto(B+'#registrarse');p.wait_for_timeout(300);p.fill('[name=nombre]',n);p.fill('[name=email]',e);p.fill('[name=clave]','clave-larga-1');p.fill('[name=clave2]','clave-larga-1');p.click('form.cta .go');p.wait_for_timeout(700)
    Q=lambda p,s,a=[]:p.evaluate("async([s,a])=>{const id=JSON.parse(localStorage.fake)?.user.id,r=await __S({uid:id,sql:s,params:a});return r.error?.message||r.data}",[s,a])
    R=lambda s,a=[]:dm.evaluate("async([s,a])=>{const r=await __S({op:'raiz',sql:s,params:a});return r.error?.message||r.data}",[s,a])
    dm=dev('dm ');alta(dm,'Nahu','dn@x.com');j=dev('j ','light');alta(j,'Uli','un@x.com')
    pid=dm.evaluate("async()=>{const p=await NUBE.sb.rpc('crear_partida',{p_nombre:'Astra',p_sys:'dnd5'});await NUBE.verPartidas();return p.data.id}");cod=dm.evaluate('NUBE.partidas[0].codigo')
    print('sin clave:',end=' ');j.locator('.camp').first.click();j.wait_for_timeout(300);j.screenshot(path='/tmp/n1.png');j.click('[data-avi=siNoti]');j.wait_for_timeout(900);print(j.inner_text('.noti .mal'))
    sec=R('select secreto from privado.empuje')[0]['secreto'];k=R("select public.empuje_claves($1,$2,'{\"d\":1}')",[sec,'BP4z9KsN6nGRTbVYI_c7VJSPQTBtkgcy27mlmlMoZIIgDll6e3vCYLocInmYWAmS6TlzAC8wEqKK6PBru3jl7A8']);print('clave guardada',len(k),'no se pisa',R("select public.empuje_claves($1,'otra','{}')->>'publica' p",[sec])[0]['p'][:6])
    j.evaluate("window.__perm='default'");j.click('#avi .x');j.reload();j.wait_for_timeout(700);j.locator('.camp').first.click();j.click('[data-avi=siNoti]');j.wait_for_timeout(1200);print('activa:',j.inner_text('.noti summary'),Q(j,'select endpoint like \'https://fcm%\' ok from public.dispositivos'));j.screenshot(path='/tmp/n2.png')
    cola=lambda:[(x['aviso']['tipo'],x['aviso'].get('n')) for x in R('select * from public.empuje_cola($1)',[sec])]
    print('prueba en cola:',cola(),'timbres',R('select count(*)::int n from net.pedidos')[0]['n'],'otra enseguida:',cola());j.click('[data-avi=probar]');j.wait_for_timeout(500);print('muy seguido:',j.inner_text('.noti .mal'));R("update public.dispositivos set probado=null");j.click('[data-avi=probar]');j.wait_for_timeout(600);print('probar:',j.locator('#toast').inner_text(),cola());j.click('#avi .x')
    # avisos que llegan al teléfono; quien no lo activó no genera llamados
    j.goto(B+f'#unirse-{cod}');j.wait_for_timeout(500);j.click('[data-a=unirse]');j.wait_for_timeout(700);n0=R('select count(*)::int n from net.pedidos')[0]['n'];print('dm sin teléfono:',cola(),R("select count(*)::int n from public.avisos where empujado is null"))
    Q(dm,"select public.avisar_mesa($1,$2)",[pid,'á'*300]);Q(dm,"insert into public.citas(partida,cuando,nota) values($1,now()+interval '5 days','En lo de Ana')",[pid]);print('mensaje y fecha:',R('select count(*)::int n from net.pedidos')[0]['n']-n0,cola(),'repite:',cola())
    Q(dm,"update public.citas set cuando=now()+interval '170 minutes' where partida=$1",[pid]);cola();R('select privado.ronda()');print('ronda:',cola());R('select privado.ronda()');print('ronda otra vez:',cola());print('cron:',R('select n,c from cron.job'))
    Q(dm,"select public.avisar_mesa($1,'x')",[pid]);R("update public.avisos set creado=now()-interval '2 minutes' where empujado is null");n1=R('select count(*)::int n from net.pedidos')[0]['n'];R('select privado.ronda()');print('reintenta lo que quedó:',R('select count(*)::int n from net.pedidos')[0]['n']-n1,cola())
    # permisos
    for n,p in(('dm',dm),('jugador',j)):print(n,'| ajenos',Q(p,'select id from public.dispositivos where usuario<>auth.uid()'),'| claves',Q(p,"select public.empuje_claves('x')"),'| cola',Q(p,"select public.empuje_cola('x')"),'| secreto',Q(p,'select * from privado.empuje'),'| llaves del teléfono',Q(p,'select p256dh from public.dispositivos'),'| alta directa',Q(p,"insert into public.dispositivos(usuario,endpoint,p256dh,auth) values(auth.uid(),'https://fcm.googleapis.com/x','a','b')"))
    print('secreto malo:',R("select public.empuje_cola('x')"));P256,AU='B'+'a'*86,'b'*22
    for e in('https://malo.com/x','http://fcm.googleapis.com/x','https://fcm.googleapis.com.malo.com/x','https://web.push.apple.com/Qx','https://fcm.googleapis.com@malo.com/'):print(e,'->',str(Q(dm,'select public.alta_dispositivo($1,$2,$3,false)',[e,P256,AU]))[:60])
    print('anónimo:',dm.evaluate("async()=>[(await __S({sql:'select * from public.dispositivos',params:[]})).error?.message,(await __S({sql:'select public.clave_empuje()',params:[]})).error?.message]"))
    for i in range(14):Q(dm,'select public.alta_dispositivo($1,$2,$3,false)',[f'https://web.push.apple.com/{i}',P256,AU])
    print('tope de 10:',Q(dm,'select count(*)::int n from public.dispositivos'))
    # el service worker arma la notificación
    j.goto(B+'#cuenta');j.wait_for_timeout(500);print('sw:',j.evaluate("async()=>{const r=await navigator.serviceWorker.ready;return [r.active.state,r.scope]}"))
    # otra cuenta en el mismo teléfono, y al salir se da de baja
    print('antes de salir',Q(j,'select count(*)::int n from public.dispositivos'));j.click('[data-a=salir]');j.wait_for_timeout(900);print('al salir:',R("select count(*)::int n from public.dispositivos where endpoint like 'https://fcm%'"),j.evaluate("localStorage['gf-noti']"))
    # iPhone sin agregar al inicio
    i=dev('i ',user_agent=IPHONE);i.add_init_script("delete window.PushManager");alta(i,'Nehu','in@x.com');i.locator('.camp').first.click();i.wait_for_timeout(300);print('iphone:',i.inner_text('.noti').replace('\n',' / '));i.screenshot(path='/tmp/n3.png');i.click('#avi .x');i.goto(B+'#cuenta');i.wait_for_timeout(400);i.screenshot(path='/tmp/n4.png');w=i.evaluate('document.documentElement.scrollWidth');w>390 and print('ANCHO',w);
    # instrucciones, sin sesión
    AND='Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36'
    for n,ua,t in(('iphone',IPHONE,'gothic'),('android',AND,'neutral')):
        g=dev('g ',user_agent=ua);g.goto(B+'#notificaciones');g.wait_for_timeout(500);g.evaluate("t=>document.documentElement.dataset.astryxTheme=t",t);g.wait_for_timeout(200);print('guía',n,'|',g.inner_text('.seg .on'),'|',g.locator('.guia h2').all_inner_texts());w=g.evaluate('document.documentElement.scrollWidth');w>390 and print('ANCHO',w);g.screenshot(path=f'/tmp/g_{n}.png',full_page=True);g.locator('.seg a').nth(1 if n=='iphone' else 0).click();g.wait_for_timeout(300);print(' cambia a',g.inner_text('.seg .on'));g.evaluate('navigator.share=undefined');g.click('[data-avi=guiaC]');g.wait_for_timeout(200);print(' comparte:',g.locator('#toast').inner_text())
    b.close()
print('ERRORES',errs)
