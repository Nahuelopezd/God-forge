/* Estandartes en pixel art para reinos y países, y las ilustraciones de sus cartas (window.EST).
   Un estandarte es {t tela, c corte, b bordado, e emblema, p principal, s secundario, d color del bordado, k color del emblema}.
   Se guardan claves, nunca colores ni dibujos: lo que no existe se reemplaza en EST.limpio. Emblemas: js/emblemas.js. */
(()=>{
const COL={rojo:['Rojo','#a92a33'],carmesi:['Carmesí','#6d1a2c'],naranja:['Naranja','#c9652a'],oro:['Oro','#d8a340'],amarillo:['Amarillo','#e9d162'],crema:['Crema','#e9ddbd'],blanco:['Blanco','#f2f1ea'],plata:['Plata','#a7b2bd'],gris:['Gris','#59626e'],negro:['Negro','#1f2027'],marron:['Marrón','#6c442c'],oliva:['Oliva','#6b7537'],verde:['Verde','#2f6e41'],bosque:['Bosque','#1c4535'],jade:['Jade','#3b9b84'],celeste:['Celeste','#6bafd6'],azul:['Azul','#2c56a3'],marino:['Marino','#1b2b57'],violeta:['Violeta','#5d3b91'],purpura:['Púrpura','#8b3075'],rosa:['Rosa','#d6859d']};
const W=48,CX=23.5,CY=33,tri=(n,p)=>Math.abs((((n%p)+p)%p)-p/2),par=n=>Math.floor(n)&1;
/* x va de 0 a 47 e y baja desde el palo; el emblema está centrado en CY. Devuelve si el punto lleva el color secundario */
const TELAS=[['liso','Liso',()=>0],['partido','Partido',x=>x>CX],['cortado','Cortado',(x,y)=>y>CY],['cuartelado','Cuartelado',(x,y)=>(x>CX)!==(y>CY)],['jefe','Banda superior',(x,y)=>y<14],['faja','Banda al medio',(x,y)=>Math.abs(y-CY)<10],['palo','Franja vertical',x=>Math.abs(x-CX)<10],['flancos','Costados',x=>Math.abs(x-CX)>15],['franjas','Franjas',(x,y)=>par(y/8)],['bastones','Bastones',x=>par(x/8)],['banda','Banda cruzada',(x,y)=>Math.abs(x-CX-(y-CY)*.75)<8],['diagonales','Diagonales',(x,y)=>par((x-y+900)/9)],['cheuron','Cheurón',(x,y)=>{const d=y-(12+Math.abs(x-CX)*.95);return d>=0&&d<13}],['zigzag','Zigzag',(x,y)=>par((y+tri(x,12)*1.2)/9)],['cruz','Cruz',(x,y)=>Math.abs(x-CX)<5||Math.abs(y-CY)<5],['aspa','Aspa',(x,y)=>Math.abs(Math.abs(x-CX)-Math.abs(y-CY)*.75)<5],['cuadros','Cuadriculado',(x,y)=>par(x/8)^par(y/8)],['cuadritos','Cuadrícula fina',(x,y)=>par(x/4)^par(y/4)],['rombos','Rombos',(x,y)=>par((x+y*.6)/12)^par((x-y*.6+96)/12)],['jirones','Jirones',(x,y)=>par((Math.atan2(y-CY,x-CX)/Math.PI+1)*4+.001)],['cuna','Cuña',(x,y)=>y<62-Math.abs(x-CX)*2.4],['ondas','Ondas',(x,y)=>par((y+Math.sin(x/W*Math.PI*4)*3.2+8)/9)],['escamas','Escamas',(x,y)=>{const f=Math.floor(y/7),r=Math.hypot(tri(x+(f&1)*6,12)-0,y%7);return r>4.6&&r<6.6}],['sembrado','Sembrado',(x,y)=>tri(x+(Math.floor(y/9)&1)*6,12)+tri(y,9)<2.6],['marco','Marco',(x,y,d)=>d<8]];
const CORTES=[['recto','Recto',(x,y)=>y<72],['punta','En punta',(x,y)=>y<54+(24-Math.abs(x-CX))*.92],['golondrina','Cola de golondrina',(x,y)=>y<77-(24-Math.abs(x-CX))*.95],['redondo','Redondo',(x,y)=>y<52||Math.hypot(x-CX,y-52)<24.2],['ondas','Ondulado',(x,y)=>y<64+Math.sqrt(Math.max(0,38-((x%12)-5.5)**2))],['picos','Dentado',(x,y)=>y<62+(6-Math.abs((x%12)-5.5))*2],['escalones','Escalonado',(x,y)=>y<54+6*Math.floor((23.9-Math.abs(x-CX))/6)],['colas','Tres colas',(x,y)=>{const a=Math.abs(x-CX);return a<8?y<77-a*.8:a<10?y<56:y<70-Math.abs(a-17)*.9}],['flecos','Con flecos',(x,y)=>y<67]];
/* d: distancia al borde, 1 es el contorno; l: posición a lo largo del borde. Devuelve 0 nada, 1 base, 2 claro, 3 oscuro */
const BORD=[['no','Sin bordado',()=>0],['fino','Filete',d=>d===4?1:0],['doble','Doble filete',d=>d===3||d===5?1:0],['grueso','Cinta',d=>d===2?2:d===3||d===4?1:d===5?3:0],['puntadas','Puntadas',(d,l)=>d===4&&l%6<4?1:0],['cuerda','Cuerda',(d,l)=>d===3||d===4?((l+d)%4<2?2:3):0],['perlas','Perlas',(d,l)=>d>2&&d<5&&l%4<2?(d===3?2:1):0],['almenas','Almenas',(d,l)=>{const q=l%8;return q<4?(d===3||(d>2&&d<6&&(q===0||q===3))?1:0):d===5?1:0}],['dientes','Dientes',(d,l)=>d>1&&d<2+tri(l,8)?1:0],['orla','Orla ancha',d=>d>1&&d<8?(d===2||d===7?2:1):0],['esquinas','Esquinas',(d,l,x,y)=>{const r=Math.hypot(Math.min(x,W-1-x)-1,y-1);return r<4||(r>6&&r<7.8)||(r>10&&r<11.4)?1:0}]];
const EMB=self.EMBLEMAS||[],EM=new Map(EMB.flatMap(([g,l])=>l.map(([i,n,h])=>[i,{n,g,m:h.match(/.{8}/g).map(r=>parseInt(r,16)>>>0)}])));
const idx=(L,i)=>L.find(z=>z[0]===i),rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mez=(a,b,k)=>a.map((v,i)=>Math.round(v+(b[i]-v)*k)),luz=c=>c[0]*.3+c[1]*.59+c[2]*.11;
const NOCHE=[22,12,34],LUNA=[255,243,214],ton=k=>{const c=rgb(COL[k][1]);return{b:c,l:mez(c,LUNA,luz(c)>200?.5:.3),o:mez(c,NOCHE,.34),x:mez(c,NOCHE,.68)}};
const hash=s=>{let h=2166136261;for(const c of String(s))h=Math.imul(h^c.charCodeAt(0),16777619);h^=h>>>13;h=Math.imul(h,0x5bd1e995);return(h^h>>>15)>>>0};
const serie=s=>{let h=hash(s);return l=>{h=hash(h+'.'+l.length);return l[h%l.length]}};
const lejos=(a,b)=>{const x=rgb(COL[a][1]),y=rgb(COL[b][1]);return Math.abs(luz(x)-luz(y))+Math.hypot(...x.map((v,i)=>v-y[i]))*.35};
/* uno al azar, siempre el mismo para la misma semilla. con: hereda los colores de otro, por ejemplo los del reino */
const azar=(sem,con)=>{const el=serie(sem),K=Object.keys(COL),v={t:el(TELAS.slice(1))[0],c:el(CORTES)[0],b:el(BORD)[0],e:el([...EM.keys()])};
 if(con){v.p=con.p;v.s=con.s;v.d=con.d;v.k=con.k;if(v.e===con.e)v.e=el([...EM.keys()].filter(i=>i!==con.e));return v}
 v.p=el(K);v.s=el(K.filter(i=>i!==v.p&&lejos(i,v.p)>45));v.k=el(['oro','crema','blanco','plata','negro','amarillo','carmesi','marino'].filter(i=>i!==v.p&&i!==v.s&&lejos(i,v.p)>95&&lejos(i,v.s)>70).concat(luz(rgb(COL[v.p][1]))+luz(rgb(COL[v.s][1]))>250?'negro':'blanco'));v.d=el(['oro','crema','plata','negro','blanco'].filter(i=>i!==v.p&&lejos(i,v.p)>60));return v};
const limpio=(v,sem='')=>{const a=azar(sem),o=v&&typeof v==='object'?v:{};return{t:idx(TELAS,o.t)?o.t:a.t,c:idx(CORTES,o.c)?o.c:a.c,b:idx(BORD,o.b)?o.b:a.b,e:EM.has(o.e)||o.e==='no'?o.e:a.e,...Object.fromEntries(['p','s','d','k'].map(k=>[k,COL[o[k]]?o[k]:a[k]]))}};

/* ---------- dibujo ---------- */
const lienzo=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const L=64,A=96,OX=8,OY=9;/* el estandarte entero, con el palo */
const puntos=v=>{const T=idx(TELAS,v.t)[2],C=idx(CORTES,v.c)[2],B=idx(BORD,v.b)[2],P=ton(v.p),S=ton(v.s),D=ton(v.d),K=ton(v.k),E=EM.get(v.e)?.m,px=new Uint8ClampedArray(L*A*4),pon=(x,y,c,a=255)=>{if(x<0||y<0||x>=L||y>=A)return;const i=(y*L+x)*4;px[i]=c[0];px[i+1]=c[1];px[i+2]=c[2];px[i+3]=a};
 const H=78,m=new Uint8Array(W*H),d=new Uint8Array(W*H).fill(99),en=(x,y)=>x>=0&&y>=0&&x<W&&y<H&&m[y*W+x];for(let y=0;y<H;y++)for(let x=0;x<W;x++)m[y*W+x]=C(x,y)?1:0;
 /* distancia al borde de la tela, por capas */
 for(let n=1,q=1;q&&n<12;n++){q=0;const dn=(x,y)=>x<0||y<0||x>=W||y>=H||!m[y*W+x]?0:d[y*W+x];const z=[];for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(m[y*W+x]&&d[y*W+x]===99&&(Math.min(dn(x-1,y),dn(x+1,y),dn(x,y-1),dn(x,y+1),dn(x-1,y-1),dn(x+1,y-1),dn(x-1,y+1),dn(x+1,y+1))===n-1))z.push(y*W+x);for(const i of z)d[i]=n;q=z.length}
 const em=(x,y)=>E&&x>=8&&x<40&&y>=CY-16&&y<CY+16&&E[y-CY+16]>>>(31-(x-8))&1;
 /* pliegues: tres tonos con trama */
 const pl=(x,y)=>{const s=Math.sin(x/W*Math.PI*3.2+.9+y*.012)+(y<4?-1.6:0)+(y>58?-.25:0),r=(x+y&1)*.28-.14;return s+r>.72?1:s+r<-.62?-1:0};
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const X=OX+x,Y=OY+y;if(!m[y*W+x])continue;const n=d[y*W+x],l=Math.min(x,W-1-x)+1===n?y:x,f=pl(x,y);let c,tt;
  if(em(x,y)){tt=K;const cl=!em(x-1,y)||!em(x,y-1),os=!em(x+1,y)||!em(x,y+1);c=os?K.o:cl?K.l:f<0?mez(K.b,NOCHE,.12):((x+y)%4===0?mez(K.b,LUNA,.1):K.b)}
  else{const b=n>1?B(n,l,x,y):0,z=T(x,y,n)?S:P;let so=0;for(let j=-1;j<2;j++)for(let i=-1;i<2;i++)if(em(x+i,y+j))so=1;
   if(so)c=z.x;else if(b){c=b===2?D.l:b===3?D.o:D.b;if(f<0)c=mez(c,NOCHE,.16)}else{c=f>0?mez(z.b,LUNA,.1):f<0?mez(z.b,NOCHE,.2):z.b;if((x*3+y*5)%11===0)c=mez(c,NOCHE,.05)}
   if(n===1)c=z.x}
  pon(X,Y,c)}
 if(v.c==='flecos')for(let x=1;x<W-1;x++)if(x%3!==2)for(let y=67;y<74-(x%3);y++)pon(OX+x,OY+y,y<69?D.o:y>71?D.l:D.b);
 /* palo, remates y argollas */
 const MA=[[94,61,38],[128,86,52],[66,41,30]],G=ton('oro');for(let x=4;x<L-4;x++){pon(x,4,MA[1]);pon(x,5,MA[0]);pon(x,6,MA[0]);pon(x,7,MA[2])}
 for(const[x0,s]of[[4,-1],[L-5,1]]){for(let y=3;y<9;y++)for(let i=0;i<3;i++)if(!(i===2&&(y===3||y===8)))pon(x0+s*i,y,y<5?G.l:y>6?G.o:G.b);pon(x0+s*3,5,G.b);pon(x0+s*3,6,G.o)}
 for(let k=0;k<5;k++){const x=OX+2+k*10+(k>2?1:0);for(let i=0;i<4;i++)for(let y=3;y<10;y++)pon(x+i,y,i===0?P.l:i===3?P.o:y<4||y>7?P.o:P.b)}
 return px};
const CA=new Map,cache=(k,f)=>{let u=CA.get(k);if(!u){u=f();if(CA.size>400)CA.clear();CA.set(k,u)}return u},cla=v=>[v.t,v.c,v.b,v.e,v.p,v.s,v.d,v.k].join('.');
const entero=v=>cache('c'+cla(v),()=>{const c=lienzo(L,A);c.getContext('2d').putImageData(new ImageData(puntos(v),L,A),0,0);return c});
const src=v=>cache('s'+cla(v),()=>entero(v).toDataURL());
/* recorte cuadrado con el emblema, para listas y tarjetas */
const mini=v=>cache('m'+cla(v),()=>{const c=lienzo(40,40);c.getContext("2d").drawImage(entero(v),OX+4,OY+CY-20,40,40,0,0,40,40);return c.toDataURL()});
/* muestras rápidas para elegir: tela, bordado, emblema o corte sueltos, sin pliegues */
const muestra=(k,i,v)=>{const P=ton(v.p),S=ton(v.s),D=ton(v.d),K=ton(v.k),pinta=(w,h,f)=>cache(['q',k,i,v.p,k==='b'||k==='t'?v.s:'',k==='b'?v.d+v.t:'',k==='e'?v.k:''].join('.'),()=>{const c=lienzo(w,h),x=c.getContext('2d'),im=x.createImageData(w,h);for(let y=0;y<h;y++)for(let j=0;j<w;j++){const q=f(j,y);if(q){const n=(y*w+j)*4;im.data[n]=q[0];im.data[n+1]=q[1];im.data[n+2]=q[2];im.data[n+3]=255}}x.putImageData(im,0,0);return c.toDataURL()});
 if(k==='e'){const m=EM.get(i)?.m,en=(x,y)=>x>=0&&y>=0&&x<32&&y<32&&m[y]>>>(31-x)&1;return pinta(36,36,(x,y)=>{x-=2;y-=2;if(en(x,y))return!en(x+1,y)||!en(x,y+1)?K.o:!en(x-1,y)||!en(x,y-1)?K.l:K.b;for(let j=-1;j<2;j++)for(let n=-1;n<2;n++)if(en(x+n,y+j))return P.x;return P.b})}
 if(k==='t'){const T=idx(TELAS,i)[2];return pinta(44,44,(x,y)=>(T(x+2,y+11,Math.min(x,43-x,y,43-y)+1)?S:P).b)}
 if(k==='b'){const B=idx(BORD,i)[2],T=idx(TELAS,v.t)[2];return pinta(44,44,(x,y)=>{const n=Math.min(x,y)+1,b=B(n,x+1===n?y:x,x,y),z=T(x,y,n)?S:P;return n===1?z.x:b?[0,D.b,D.l,D.o][b]:z.b})}
 const C=idx(CORTES,i)[2];return pinta(48,78,(x,y)=>C(x,y)?(!C(x-1,y)||!C(x+1,y)||!C(x,y+1)||x===0||x===47||y===0?P.x:P.b):i==='flecos'&&y<74-(x%3)&&x%3!==2?D.b:0)};

/* ---------- ilustraciones de las cartas: 118 x 104 puntos ---------- */
const CW=118,CH=104;
/* estandarte colgado en un muro de piedra; el reino suma antorchas */
const carta=(v,reino)=>cache('k'+(reino?1:0)+cla(v),()=>{const c=lienzo(CW,CH),x=c.getContext('2d'),im=x.createImageData(CW,CH),el=(a,b)=>hash(a+'-'+b)%7,LZ=reino?[[13,44],[104,44]]:[];
 for(let j=0;j<CH;j++)for(let i=0;i<CW;i++){const f=Math.floor(j/9),o=f&1?9:0,q=Math.floor((i+o)/18),jx=(i+o)%18,jy=j%9;let k=[52,50,72];k=mez(k,el(f,q)<3?[70,66,92]:[40,38,58],.35);if(jy===0||jx===0)k=[24,21,36];else if(jy===1||jx===1)k=mez(k,LUNA,.1);else if(jy===8||jx===17)k=mez(k,NOCHE,.35);
  const vi=Math.hypot((i-59)/64,(j-46)/60);k=mez(k,[12,9,20],Math.min(.85,Math.max(0,vi*.75-(((i+j)&1)*.06))));for(const[a,b]of LZ){const r=Math.hypot(i-a,j-b)/27+((i+j)&1)*.08;if(r<1)k=mez(k,[255,168,74],(1-r)*.5)}
  const p=(j*CW+i)*4;im.data[p]=k[0];im.data[p+1]=k[1];im.data[p+2]=k[2];im.data[p+3]=255}
 x.putImageData(im,0,0);const F=[['#5a3a24',0,7,3,9],['#8a8f98',-1,6,5,2],['#c9432a',-1,-1,5,7],['#f08a2c',0,-3,3,8],['#ffd667',1,0,1,5],['#fff3c4',1,3,1,2]];for(const[a,b]of LZ)for(const[k,i,j,w,h]of F){x.fillStyle=k;x.fillRect(a-1+i,b+j,w,h)}
 const s=entero(v),t=lienzo(L,A),y=t.getContext('2d');y.drawImage(s,0,0);y.globalCompositeOperation='source-in';y.fillStyle='#0a0714';y.fillRect(0,0,L,A);x.globalAlpha=.5;x.drawImage(t,30,7);x.globalAlpha=1;x.drawImage(s,27,4);return c.toDataURL()});
/* mapa de un continente: costa, campo, bosque y montaña, siempre igual para la misma ficha */
const mapa=sem=>cache('w'+sem,()=>{const c=lienzo(CW,CH),x=c.getContext('2d'),im=x.createImageData(CW,CH),h0=hash(sem),r=(a,b,s)=>{let h=Math.imul(a+h0%9973,374761393)^Math.imul(b+s*131,668265263);h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967295},su=t=>t*t*(3-2*t),ru=(i,j,e,s)=>{const a=Math.floor(i/e),b=Math.floor(j/e),u=su(i/e-a),w=su(j/e-b);return(r(a,b,s)*(1-u)+r(a+1,b,s)*u)*(1-w)+(r(a,b+1,s)*(1-u)+r(a+1,b+1,s)*u)*w},al=(i,j)=>ru(i,j,30,1)*.5+ru(i,j,14,2)*.3+ru(i,j,6,3)*.2-(Math.hypot((i-59)/62,(j-52)/54)**2)*.55;
 const Z=[[.12,[22,42,84]],[.2,[32,64,112]],[.245,[62,112,150]],[.265,[226,205,150]],[.4,[116,150,84]],[.5,[74,116,70]],[.6,[92,92,74]],[.71,[128,118,112]],[9,[232,232,236]]];
 for(let j=0;j<CH;j++)for(let i=0;i<CW;i++){const a=al(i,j)+((i+j)&1)*.012;let k=Z.find(z=>a<z[0])[1];if(a>=.265){const s=al(i-1,j-1);if(a-s>.018)k=mez(k,LUNA,.16);else if(s-a>.018)k=mez(k,NOCHE,.28);if(a>.4&&a<.5&&(i*7+j*13)%5===0)k=[52,88,58]}else if(a<.2&&(j+Math.floor(ru(i,j,20,7)*6))%9===0&&i%7<4)k=mez(k,[120,170,200],.25);const p=(j*CW+i)*4;im.data[p]=k[0];im.data[p+1]=k[1];im.data[p+2]=k[2];im.data[p+3]=255}
 x.putImageData(im,0,0);return c.toDataURL()});
self.EST={COL,TELAS,CORTES,BORD,EMB,azar,limpio,src,mini,muestra,carta,mapa,nomE:i=>EM.get(i)?.n||'Sin emblema',
 img:(v,t=2,alt='')=>`<img class="est" src="${src(v)}" width="${L*t}" height="${A*t}" alt="${alt}">`,
 mimg:(v,t=40)=>`<img class="estm" src="${mini(v)}" width="${t}" height="${t}" alt="">`};
})();
