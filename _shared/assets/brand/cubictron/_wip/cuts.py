import sys; S,B=sys.argv[1:3]; sys.path.insert(0,S); sys.dont_write_bytecode=True
from tie import *
from grid import flat
HI=lambda v:max(0,min(255,int((v-128)*2.2+128)))
def layer(im,k,crop=True):
    t=Tie.__new__(Tie); t.im=im; so=Image.fromarray((t.solid()*255).astype('uint8')); sz=(round(im.width/4*k),round(im.height/4*k))
    i=im.resize(sz,Image.BOX).point(HI); a=so.resize(sz,Image.BOX).point(lambda v:255*(v>127))
    r=Image.merge('RGBA',(i,i,i,a)); return r.crop(r.getbbox()) if crop else r
def x2(l): return l.resize((l.width*2,l.height*2),0)
def cut(name,im,k,out):
    l=layer(im,k); b=Image.new('RGBA',(l.width+4,l.height+4),(0,0,0,0)); b.paste(l,(2,2)); x2(b).save(f'{out}/{name}.png')
    q=Image.new('RGBA',(l.width+22,l.height+22),(0,0,0,0)); q.paste(l,(11,11)); yy,xx=np.mgrid[-9:10,-9:10]; disk=(xx**2+yy**2)<=83
    a=np.asarray(q.split()[3])>0; h=np.zeros_like(a)
    for dy,dx in zip(*np.nonzero(disk)): h|=np.roll(np.roll(a,dy-9,0),dx-9,1)
    s=Image.new('RGBA',q.size,(255,255,255,0)); s.paste('white',(0,0),Image.fromarray((h*255).astype('uint8'))); s.alpha_composite(q); x2(s).save(f'{out}/{name}_sticker.png')
def ref34():
    o=flat(B+'/references/ref_character_sketch.png'); o=o.resize((o.width*4,o.height*4),Image.LANCZOS); q=Image.new('L',(o.width+80,o.height+80),255); q.paste(o,(40,40)); return q
K=365/408
if __name__=='__main__':
    out=sys.argv[3]
    for n in ('front','side','back'): cut('a_'+n,Image.open(f'{S}/{n}_im.png'),K,out)
    cut('a_34',ref34(),K,out)
    for n in ('cap','shoe'): cut('a_'+n,Image.open(f'{S}/{n}_im.png'),1,out)
