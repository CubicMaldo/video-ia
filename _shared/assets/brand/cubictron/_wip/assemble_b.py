import sys; S,B=sys.argv[1:3]; sys.path.insert(0,S); sys.dont_write_bytecode=True
from tie import *
from cuts import layer,x2,K
import os
if not os.path.exists(S+'/sheet_b_old.png'): Image.open(B+'/character_sheet_b.png').save(S+'/sheet_b_old.png')
old=Image.open(S+'/sheet_b_old.png').convert('RGB'); A=np.asarray(old).astype(int)
page=old.resize((2688,1512),Image.LANCZOS); d=ImageDraw.Draw(page)
def bbox(x0,x1,y0,y1):
    m=A[y0:y1,x0:x1].max(2)<60; ys,xs=np.nonzero(m); return x0+xs.min(),y0+ys.min(),x0+xs.max()+1,y0+ys.max()+1
P=dict(point=(100,360),shrug=(380,665),shock=(715,955),smug=(1005,1240))
H=dict(neutral=139.5,deadpan=350.5,unimpressed=562.5,stressed=775,blank=987,shocked=1200)
KH=.84; INK=tuple(int(v) for v in A[472,28]); print('linea',INK)
d.rectangle([0,250,2688,1001],fill='white'); d.rectangle([0,1156,2688,1428],fill='white'); d.rectangle([1560,1140,2688,1156],fill='white')
for x in range(26,1318,14): d.rectangle([2*x,944,2*min(x+8,1318)-1,947],fill=INK)
for n,(a,b) in P.items():
    q=bbox(a,b,130,500); l=x2(layer(Image.open(f'{S}/{n}_im.png'),K)); x=int(q[0]+q[2]-l.width/2); y=int(2*q[3])-l.height; page.paste(l,(x,y),l); print(n,x,y,l.size)
for n,cx in H.items():
    l=layer(Image.open(f'{S}/{n}_im.png'),KH,False); b=l.getbbox(); l=x2(l.crop(b)); x=round(2*(cx+b[0]-118.5*KH)); y=2*709-l.height; page.paste(l,(x,y),l); print(n,x,y,l.size)
page.save(S+'/character_sheet_b.png')
