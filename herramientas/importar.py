# Arma data/importar.json: nombres en inglés y posición de rótulos y casilleros de las planillas oficiales.
# Uso: python3 herramientas/importar.py <carpeta con std.pdf (2014) y h24.pdf (2024)>. De las planillas solo salen coordenadas.
import json,re,sys,subprocess,html,os
from pypdf import PdfReader
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));M=sys.argv[1]
J=lambda n:json.load(open(f'{A}/data/{n}.json'))
a,x,h=J('srd5'),J('extra5'),J('hechizos')
hz=open(A+'/herramientas/hechizos-en.txt').read().strip().split('|');assert len(hz)==len(h)
z=lambda l,t:dict(zip([q['i'] for q in l],t.split('|')))
o={'hz':{q['i']:e for q,e in zip(h,hz)},
'cl':{'barbaro':'barbarian|barbara','bardo':'bard|barda','brujo':'warlock|bruja','clerigo':'cleric|cleriga','druida':'druid|druidesa','explorador':'ranger|exploradora|montaraz','guerrero':'fighter|guerrera','hechicero':'sorcerer|hechicera','mago':'wizard|maga','monje':'monk|monja','paladin':'paladin|paladina','picaro':'rogue|picara','artifice':'artificer|inventor'},
'es':{'draconido':'dragonborn|sangre de dragon|draconida','elfo':'elf|elfa|high elf|alto elfo|elfa alta|wood elf|elfo de los bosques|elfo del bosque|drow|dark elf|elfo oscuro','enano':'dwarf|enana|hill dwarf|mountain dwarf|enano de las colinas|enano de las montanas','gnomo':'gnome|gnoma|forest gnome|rock gnome','goliat':'goliath','humano':'human|humana|variant human|humano variante','mediano':'halfling|mediana|lightfoot halfling|stout halfling|lightfoot|stout','orco':'orc|orca','tiefling':'tiflin',
'semielfo':'half-elf|half elf|semielfa|khoravar','semiorco':'half-orc|half orc|semiorca','hombre-lagarto':'lizardfolk','osgo':'bugbear','genasi-agua':'water genasi','genasi-aire':'air genasi','genasi-fuego':'fire genasi','genasi-tierra':'earth genasi','elfo-marino':'sea elf','elfo-astral':'astral elf','svirfneblin':'deep gnome|svirfneblin','centauro':'centaur','minotauro':'minotaur','hibrido-simico':'simic hybrid','leonino':'leonin','satiro':'satyr','cambiante':'changeling','cambiaformas':'shifter','forjado':'warforged','tortuga':'tortle','hada':'fairy','liebre':'harengon','buho':'owlin','sangremalefica':'hexblood','renacido':'reborn','autognomo':'autognome','plasmoide':'plasmoid'},
'bg':{'acolito':'acolyte','criminal':'criminal','erudito':'sage|sabio','soldado':'soldier','b-folk-hero':''},
'su':{'senda-del-berserker':'berserker|path of the berserker','colegio-del-conocimiento':'college of lore|lore','patron-infernal':'fiend patron|the fiend|fiend|el infernal','dominio-de-la-vida':'life domain|life','circulo-de-la-tierra':'circle of the land|land','cazador':'hunter','campeon':'champion','hechiceria-draconica':'draconic sorcery|draconic bloodline|linaje draconico','evocador':'evoker|school of evocation|evocation|evocacion','guerrero-de-la-mano-abierta':'warrior of the open hand|way of the open hand|open hand','juramento-de-entrega':'oath of devotion|devotion|juramento de devocion','ladron':'thief'},
'we':z(a['we'],"quarterstaff|dagger|club|greatclub|handaxe|sickle|javelin|spear|light hammer|mace|shortbow|light crossbow|dart|sling|halberd|scimitar|shortsword|longsword|greatsword|rapier|glaive|greataxe|battleaxe|lance|whip|morningstar|flail|warhammer|maul|pike|war pick|trident|longbow|hand crossbow|heavy crossbow|blowgun|musket|pistol"),
'ar':z(a['ar'],"padded armor|leather armor|studded leather|hide armor|chain shirt|scale mail|breastplate|half plate|ring mail|chain mail|splint armor|plate armor|shield"),
'idi':{'Común':'common','Dracónico':'draconic','Élfico':'elvish|elven','Enano':'dwarvish|enanico','Gigante':'giant','Gnómico':'gnomish','Goblin':'goblin|goblinoide','Lengua de signos común':'common sign language','Mediano':'halfling','Orco':'orc|orcish','Abisal':'abyssal','Celestial':'celestial','Druídico':'druidic','Habla de las profundidades':'deep speech','Infernal':'infernal','Infracomún':'undercommon','Jerga de ladrones':"thieves' cant|thieves cant",'Primordial':'primordial|aquan|auran|ignan|terran','Silvano':'sylvan'}}
del o['bg']['b-folk-hero']
for q in x['bg']:o['bg'][q['i']]=q['en'].lower()
for q in x['su']:o['su'][q['i']]=q['en'].lower()
# planillas
HAB={'Acrobatics':'acrobacias','Animal':'trato-con-animales','Animal Handling':'trato-con-animales','Arcana':'arcanos','Athletics':'atletismo','Deception':'engano','History':'historia','Insight':'perspicacia','Intimidation':'intimidacion','Intimidate':'intimidacion','Investigation':'investigacion','Medicine':'medicina','Nature':'naturaleza','Perception':'percepcion','Performance':'interpretacion','Persuasion':'persuasion','Religion':'religion','SleightofHand':'juego-de-manos','Sleight of Hand':'juego-de-manos','Stealth':'sigilo','Survival':'supervivencia'}
AB={'STR':'fue','DEX':'des','CON':'con','INT':'int','WIS':'sab','CHA':'car'}
C14={'CharacterName':'n','ClassLevel':'clase','Background':'bg','PlayerName':'jug','Race':'es','ProfBonus':'comp','AC':'ca','HPMax':'pg','HDTotal':'dg','ProficienciesLang':'idiomas','Equipment':'equipo','Features and Traits':'rasgos','Wpn Name':'arma1','Wpn Name 2':'arma2','Wpn Name 3':'arma3','AttacksSpellcasting':'ataques','PersonalityTraits':'t-Personalidad','Ideals':'t-Ideales','Bonds':'t-Vínculos','Flaws':'t-Defectos','Backstory':'t-Historia','Feat+Traits':'rasgos2','Treasure':'tesoro','GP':'po','SP':'pp','CP':'pc','PP':'ppt'}
C24={'Name':'n','Background':'bg','Class':'clase','Species':'es','Subclass':'subclase','Level':'nivel','PROF BONUS':'comp','Armor Class':'ca','Max HP':'pg','Max HD':'dg','WEAPON PROF':'comparmas','CLASS FEATURES 1':'rasgos','CLASS FEATURES 2':'rasgos2','SPECIES TRAITS':'rasgos3','FEATS':'dotes','TOOL PROF':'herr','LANGUAGES':'idiomas','EQUIPMENT':'equipo','GP':'po','SP':'pp','CP':'pc','PP':'ppt',**{f'NAME - WEAPON {i}':f'arma{i}' for i in range(1,7)}}
def clave(n,hoja):
    n=n.strip();up=n.upper()
    for k,v in AB.items():
        if up==k and hoja==14 or up==k+' SCORE':return'c-'+v
        if up in(k+'MOD',k+' MOD'):return'm-'+v
    if hoja==14:
        m=re.match(r'Check Box (\d+)$',n)
        if m and 23<=int(m[1])<=40:return'x-'+['acrobacias','trato-con-animales','arcanos','atletismo','engano','historia','perspicacia','intimidacion','investigacion','medicina','naturaleza','percepcion','interpretacion','persuasion','religion','juego-de-manos','sigilo','supervivencia'][int(m[1])-23]
    s=re.sub(' CHK$','',n);ch=s!=n
    for k,v in HAB.items():
        if s.lower()==k.lower():return('x-' if ch else 'h-')+v
    if n=='shield chk':return'x-escudo'
    if n=='Spells' or re.match(r'Spells \d+',n):return None
    return(C14 if hoja==14 else C24).get(n)
pl=[]
for f,hoja in(('std',14),('h24',24)):
    r=PdfReader(f'{M}/{f}.pdf');W=[re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word',p) for p in subprocess.run(['pdftotext','-bbox',f'{M}/{f}.pdf','-'],capture_output=True,text=True).stdout.split('<page ')[1:]]
    for i,p in enumerate(r.pages):
        H=float(p.mediabox.height);an=[]
        for x0,y0,x1,y1,t in W[i]:
            t=re.sub(r'[^a-z]','',html.unescape(t).lower())
            if len(t)>3 and float(y0)<H-20:an.append([t,round((float(x0)+float(x1))/2,1),round((float(y0)+float(y1))/2,1)])
        ca={}
        for q in p.get('/Annots') or []:
            q=q.get_object();n=q.get('/T') or (q.get('/Parent') and q['/Parent'].get_object().get('/T'))
            if not n:continue
            k=clave(str(n),hoja)
            if k and k not in ca:x0,y0,x1,y1=map(float,q['/Rect']);ca[k]=[round(v,1) for v in(x0,H-y1,x1,H-y0)]
        if ca:pl.append({'h':hoja,'p':i+1,'w':float(p.mediabox.width),'an':an,'ca':ca});print(f,i+1,len(an),len(ca),[k for k in ca if '-' not in k])
o['pl']=pl
json.dump(o,open(A+'/data/importar.json','w'),ensure_ascii=False,separators=(',',':'));print(os.path.getsize(A+'/data/importar.json'))
for t in('es','bg','su'):
    I={q['i'] for d in(a,x) for q in d.get(t,[])};print(t,'ids que no existen:',[k for k in o[t] if k not in I],'sin inglés:',[k for k in I if k not in o[t]])
