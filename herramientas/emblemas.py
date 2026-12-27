"""Emblemas de los estandartes: dibujos de game-icons.net (CC BY 3.0) pasados a 32 x 32 puntos.
Uso: npm pack @iconify-json/game-icons, descomprimir, y python3 herramientas/emblemas.py <carpeta>/package/icons.json
Escribe js/emblemas.js. Cada emblema son 32 renglones de 32 bits, en hexadecimal."""
import io,json,os,sys
import cairosvg,numpy as np
from PIL import Image
I=json.load(open(sys.argv[1]))['icons'];N=32
L=[('Bestias',{'leon':('lion','León'),'lobo':('wolf-head','Lobo'),'oso':('bear-head','Oso'),'ciervo':('deer','Ciervo'),'astas':('deer-head','Astas'),'caballo':('horse-head','Caballo'),'unicornio':('unicorn','Unicornio'),'jabali':('boar','Jabalí'),'cabra':('goat','Cabra'),'carnero':('ram-profile','Carnero'),'zorro':('fox-head','Zorro'),'tigre':('tiger-head','Tigre'),'lince':('lynx-head','Lince'),'elefante':('elephant-head','Elefante'),'cuernos':('bull-horns','Cuernos')}),
('Aves y dragones',{'aguila':('eagle-emblem','Águila'),'halcon':('eagle-head','Halcón'),'cuervo':('raven','Cuervo'),'lechuza':('barn-owl','Lechuza'),'cisne':('swan','Cisne'),'gallo':('rooster','Gallo'),'grifo':('griffin-symbol','Grifo'),'dragon':('dragon-head','Dragón'),'guiverno':('wyvern','Guiverno'),'serpentina':('sea-dragon','Dragón marino'),'hidra':('hydra','Hidra')}),
('Mar y bichos',{'pulpo':('octopus','Pulpo'),'delfin':('dolphin','Delfín'),'ballena':('whale-tail','Ballena'),'tortuga':('turtle','Tortuga'),'serpiente':('snake','Serpiente'),'escorpion':('scorpion','Escorpión'),'arana':('spider-alt','Araña'),'abeja':('bee','Abeja'),'rana':('frog','Rana'),'mariposa':('butterfly','Mariposa')}),
('Poder y guerra',{'corona':('crown','Corona'),'corona2':('queen-crown','Corona alta'),'espadas':('crossed-swords','Espadas'),'hachas':('crossed-axes','Hachas'),'hacha':('battle-axe','Hacha'),'martillo':('flat-hammer','Martillo'),'yunque':('anvil','Yunque'),'torre':('white-tower','Torre'),'muralla':('stone-tower','Muralla'),'escudo':('cross-shield','Escudo'),'puno':('fist','Puño'),'guantelete':('mailed-fist','Guantelete'),'tridente':('trident','Tridente'),'arco':('high-shot','Arco'),'llave':('key','Llave')}),
('Cielo y naturaleza',{'sol':('sun','Sol'),'rostro':('heraldic-sun','Sol con rostro'),'luna':('moon','Luna'),'estrella':('polar-star','Estrella'),'llama':('flame','Llama'),'montana':('mountains','Montañas'),'ola':('big-wave','Olas'),'roble':('oak','Roble'),'pino':('pine-tree','Pino'),'rosa':('rose','Rosa'),'flor':('flower-emblem','Flor'),'loto':('lotus-flower','Loto'),'trigo':('wheat','Trigo'),'hoja':('oak-leaf','Hoja de roble'),'arce':('maple-leaf','Hoja de arce')}),
('Fe, oficio y magia',{'lis':('fleur-de-lys','Flor de lis'),'cruz':('iron-cross','Cruz'),'triqueta':('triquetra','Triqueta'),'pentaculo':('pentacle','Pentáculo'),'calavera':('death-skull','Calavera'),'rey':('crowned-skull','Rey muerto'),'caliz':('jeweled-chalice','Cáliz'),'gema':('cut-diamond','Gema'),'reloj':('hourglass','Reloj de arena'),'pluma':('feather','Pluma'),'alas':('angel-wings','Alas'),'lira':('lyre','Lira'),'balanza':('scales','Balanza'),'libro':('open-book','Libro'),'brujula':('compass','Brújula'),'timon':('ship-wheel','Timón'),'drakar':('drakkar','Drakkar'),'galeon':('galleon','Galeón'),'ancla':('anchor','Ancla'),'engranaje':('cog','Engranaje'),'corazon':('hearts','Corazón')})]
def puntos(k):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{I[k]["body"].replace("currentColor","#000")}</svg>'
    a=np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=N*8,output_height=N*8))))[...,3]
    ys,xs=np.where(a>128);c=a[ys.min():ys.max()+1,xs.min():xs.max()+1];h,w=c.shape;m=max(h,w);p=np.zeros((m,m),'uint8');p[(m-h)//2:(m-h)//2+h,(m-w)//2:(m-w)//2+w]=c
    b=np.array(Image.fromarray(p).resize((N*8,N*8),Image.BOX)).reshape(N,8,N,8).mean((1,3))>127
    # sin puntos sueltos
    q=np.pad(b,1).astype(int);v=sum(np.roll(np.roll(q,i,0),j,1) for i in(-1,0,1) for j in(-1,0,1))[1:-1,1:-1]-b;return b&(v>0)
if __name__=='__main__':
    o=[[g,[[i,n,''.join(f'{int("".join("1" if x else "0" for x in r),2):08x}' for r in puntos(k))] for i,(k,n) in d.items()]] for g,d in L]
    f=os.path.join(os.path.dirname(__file__),'..','js','emblemas.js')
    open(f,'w').write('/* Generado por herramientas/emblemas.py. Dibujos de game-icons.net (Lorc, Delapouite y otros), CC BY 3.0, pasados a pixel art. */\nself.EMBLEMAS='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+';\n')
    print(sum(len(d) for _,d in L),'emblemas',os.path.getsize(f))
