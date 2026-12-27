# Dibuja los marcos pixel art de los botones (img/btn-*.png). Cada punto del dibujo mide 2 px en pantalla y 8 en el archivo.
# Marco: contorno con la esquina escalonada, color, filete y, en los grandes, un adorno en cada esquina.
from PIL import Image
def hx(s):return tuple(int(s[i:i+2],16) for i in(1,3,5))+(255,)
def marco(nombre,fondo,luz,sombra,filete,claro,oscuro,contorno='#120d0d',adorno=True):
    c=11 if adorno else 4;n=c*2+1;im=Image.new('RGBA',(n,n));F,Z,S,G,L,O,K=map(hx,(fondo,luz,sombra,filete,claro,oscuro,contorno))
    for y in range(n):
        for x in range(n):
            u,v=min(x,n-1-x),min(y,n-1-y);a,b=min(u,v),max(u,v);abajo=y>n//2
            if a==0 and b==0:continue
            p=F
            if a==0 or(a==1 and b==1):p=K
            elif a==1:p=(S if abajo else Z) if v==1 else F
            elif a==2:p=F if b==2 else(O if abajo and v==2 else G)
            elif adorno:
                d=(u-3)+(v-3)
                if d<=2:p=G
                elif d==3:p=O
                elif d==4:p=L
                elif v==3 and u==8:p=O
                elif(v==3 and u==9)or(v==4 and u==8):p=L
            im.putpixel((x,y),p)
    im.resize((n*8,n*8),0).save(f'img/btn-{nombre}.png',optimize=True);print(nombre,n,'corte',c*8)
for s,ad in(('',True),('-s',False)):
    marco('rojo'+s,'#8a2a33','#a53c43','#651c25','#d9a062','#f0c488','#7a3b2c',adorno=ad)
    marco('gris'+s,'#343a42','#454c56','#252a30','#8d7a5c','#b19b76','#57503f',adorno=ad)
    marco('peligro'+s,'#1d1315','#2a1a1d','#140c0e','#c2505a','#e58088','#6e2b32',adorno=ad)
