import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
SS=4
def n1(t,s): return (math.sin(t*.9+s)+math.sin(t*2.1+2*s)+math.sin(t*.37+3*s))/3
class Tie:
    def __init__(s,path): s.im=Image.open(path).convert('L'); s.d=ImageDraw.Draw(s.im); s.k=0; s.amp=1
    def poly(s,pts,v): s.d.polygon([(x*SS,y*SS) for x,y in pts],fill=v)
    def pen(s,pts):
        """Puntos (x, y, grosor[, 1 = esquina]); curva entre esquinas."""
        s.k+=1; runs=[[]]
        for i,p in enumerate(pts):
            runs[-1].append(p[:3])
            if len(p)>3 and 0<i<len(pts)-1: runs.append([p[:3]])
        L=0
        for r in runs:
            r=np.array(r,float); q=np.vstack([2*r[0]-r[1],r,2*r[-1]-r[-2]])
            for i in range(1,len(q)-2):
                a,b,c,d=q[i-1:i+3]; m=max(4,int(np.hypot(*(c-b)[:2])*3))
                for j in range(m+1):
                    t=j/m; x,y,w=.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3); L+=1/3
                    x+=.6*s.amp*n1(L*.42,s.k); y+=.6*s.amp*n1(L*.36,s.k+4); R=max(.4,w/2*(1+.1*n1(L*.25,s.k+8)))
                    s.d.polygon([((x+R*u)*SS,(y+R*v)*SS) for u,v in ((-1,.25),(-.6,-.75),(.35,-1),(1,-.3),(.65,.75),(-.3,1))],fill=0)
    def shape(s,pts,v):
        """Relleno cerrado con curvas; (x, y, 1) marca esquina y el primer punto debe serlo."""
        out=[]; runs=[[]]
        for i,p in enumerate(list(pts)+[pts[0]]):
            runs[-1].append(p[:2])
            if len(p)>2 and 0<i<len(pts): runs.append([p[:2]])
        s.k+=1; L=0
        for r in runs:
            r=np.array(r,float); q=np.vstack([2*r[0]-r[1],r,2*r[-1]-r[-2]])
            for i in range(1,len(q)-2):
                a,b,c,d=q[i-1:i+3]; m=max(4,int(np.hypot(*(c-b))))
                for j in range(m):
                    u=j/m; x,y=.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3); L+=1
                    out.append((x+.95*s.amp*n1(L*.42,s.k),y+.95*s.amp*n1(L*.36,s.k+4)))
        s.poly(out,v)
    def mouth(s,cx,cy,rot,kx,ky):
        """Boca del 3/4: gota gruesa con ranura pequena; rot en grados."""
        c,n=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        def f(P): return [((x*c-y*n)*kx+cx,(x*n+y*c)*ky+cy,*r) for x,y,*r in P]
        a=s.amp; s.amp=.5
        s.shape(f([(-9.3,6.3,1),(-9.3,1.6,1),(-3,-3.2),(4,-6.6),(9.3,-6.3,1),(9.4,-1.6,1),(3.5,2.6),(-1.5,6.4,1)]),0)
        s.shape(f([(-4.6,3.4,1),(-1,-.5),(4.2,-2.6,1),(1.5,1),(-1.6,3.2)]),255); s.amp=a
    def warp(s,f):
        a=np.asarray(s.im); h,w=a.shape; yy,xx=np.mgrid[0:h,0:w]/SS; dx,dy=f(xx,yy)
        s.im=Image.fromarray(a[np.rint((yy-dy)*SS).clip(0,h-1).astype(int),np.rint((xx-dx)*SS).clip(0,w-1).astype(int)]); s.d=ImageDraw.Draw(s.im)
    def solid(s):
        b=s.im.point(lambda v:255*(v>127)); q=Image.new('L',(b.width+2,b.height+2),255); q.paste(b,(1,1)); ImageDraw.floodfill(q,(0,0),77)
        return np.asarray(q.crop((1,1,b.width+1,b.height+1)))!=77
    def weight(s,anchors):
        """Engorda (r > 0) o adelgaza (r < 0) el contorno exterior cerca de cada ancla (x, y, r, alcance)."""
        so=s.solid(); m=Image.fromarray((so*255).astype('uint8')); e=so&~(np.asarray(m.filter(ImageFilter.MinFilter(3)))>0)
        for y,x in list(zip(*np.nonzero(e)))[::2]:
            X,Y=x/SS,y/SS; r=0
            for ax,ay,ar,sp in anchors: r+=ar*math.exp(-((X-ax)**2+(Y-ay)**2)/(2*sp*sp))
            if abs(r)<.3: continue
            q=abs(r)*SS; v=0 if r>0 else 255
            s.d.polygon([(x+q*u,y+q*w) for u,w in ((-1,.2),(-.5,-.8),(.5,-.9),(1,0),(.5,.9),(-.5,1))],fill=v)
    def out(s):
        s.im=s.im.filter(ImageFilter.MedianFilter(5))
        so=Image.fromarray((s.solid()*255).astype('uint8')); sz=(s.im.width//SS,s.im.height//SS)
        i=s.im.resize(sz,Image.BOX).point(lambda v:max(0,min(255,int((v-128)*2.2+128)))); a=so.resize(sz,Image.BOX).point(lambda v:255*(v>127))
        return Image.merge('RGBA',(i,i,i,a))
