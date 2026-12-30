import sys; S,B=sys.argv[1:]; sys.path.insert(0,S); sys.dont_write_bytecode=True
import subprocess
from tie import *
from grid import flat
HI=lambda v:max(0,min(255,int((v-128)*2.2+128)))
ref=Image.open(S+'/sheet_a_old.png').convert('RGBA'); w=Image.new('RGBA',ref.size,'white'); w.alpha_composite(ref); old=w.convert('RGB')
A=np.asarray(old).astype(int)
def bbox(x0,x1,y0,y1):
    m=A[y0:y1,x0:x1].max(2)<60; ys,xs=np.nonzero(m); cols=np.nonzero(m.sum(0)>2)[0]; rows=np.nonzero(m.sum(1)>2)[0]
    return x0+cols[0],y0+rows[0],x0+cols[-1]+1,y0+rows[-1]+1
def layer(im,k):
    t=Tie.__new__(Tie); t.im=im; so=Image.fromarray((t.solid()*255).astype('uint8')); sz=(round(im.width/4*k),round(im.height/4*k))
    i=im.resize(sz,Image.BOX).point(HI); a=so.resize(sz,Image.BOX).point(lambda v:255*(v>127))
    r=Image.merge('RGBA',(i,i,i,a)); return r.crop(r.getbbox())
page=old.resize((old.width*2,old.height*2),Image.LANCZOS)
d=ImageDraw.Draw(page)
d.rectangle([0,262,page.width,998],fill='white')
TEAL=(1,125,123)
for y in (139,202,258,335,411,491):
    for x in range(26,1318,13): d.rectangle([2*x,2*y-2,min(2*(x+8),2636)-1,2*y+1],fill=TEAL)
o=flat(B+'/references/ref_character_sketch.png'); o=o.resize((o.width*4,o.height*4),Image.LANCZOS); q=Image.new('L',(o.width+80,o.height+80),255); q.paste(o,(40,40))
K=365/408
figs=dict(front=(100,310),q34=(420,625),side=(745,920),back=(1040,1240))
for n,(x0,x1) in figs.items():
    b=bbox(x0,x1,130,500); im=q if n=='q34' else Image.open(f'{S}/{n}_im.png'); l=layer(im,K); l=l.resize((l.width*2,l.height*2),0)
    print(n,b,l.size); page.paste(l,(int(b[0]+b[2]-l.width/2),2*495-l.height),l)
for n,(x0,y0,x1,y1) in dict(cap=(50,582,290,722),hands=(340,582,640,712),grip=(640,582,790,712),shoe=(835,582,1075,742)).items():
    im=Image.open(f'{S}/{n}_im.png').resize((x1-x0,y1-y0),Image.BOX).point(HI).resize((2*(x1-x0),2*(y1-y0)),0); page.paste(im.convert('RGB'),(2*x0,2*y0))
page.save(S+'/character_sheet_a.png'); page.resize((1344,756),Image.LANCZOS).save(S+'/sheetA_small.png')
