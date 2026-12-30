import sys; S,B,OUT,MODE=sys.argv[1:5]; sys.argv=sys.argv[:3]; sys.path.insert(0,S); sys.dont_write_bytecode=True
from tie import *; from cuts import layer,ref34
W,H=1280,720
G={'C':([(1,0),(5.2,0),(5.2,1),(6,1),(6,3),(4.2,3),(4.2,1.8),(1.8,1.8),(1.8,7.2),(4.2,7.2),(4.2,6),(6,6),(6,8),(5.2,8),(5.2,9),(1,9),(1,8),(0,8),(0,1),(1,1)],),
'U':([(0,0),(1.8,0),(1.8,7.2),(4.2,7.2),(4.2,0),(6,0),(6,8),(5.2,8),(5.2,9),(1,9),(1,8),(0,8)],),
'B':([(0,0),(5.1,0),(5.1,1),(6,1),(6,3.7),(5.2,3.7),(5.2,4.8),(6,4.8),(6,7.9),(5.1,7.9),(5.1,9),(0,9)],[(1.8,1.8),(4.2,1.8),(4.2,3.6),(1.8,3.6)],[(1.8,5.2),(4.2,5.2),(4.2,7.2),(1.8,7.2)]),
'I':([(0,0),(1.9,0),(1.9,9),(0,9)],),
'T':([(0,0),(6,0),(6,1.8),(3.9,1.8),(3.9,9),(2.1,9),(2.1,1.8),(0,1.8)],),
'R':([(0,0),(5.1,0),(5.1,1),(6,1),(6,4),(5,4.4),(5,5),(6,5.4),(6,9),(4.2,9),(4.2,5.7),(1.8,5.7),(1.8,9),(0,9)],[(1.8,1.8),(4.2,1.8),(4.2,3.9),(1.8,3.9)]),
'O':([(1,0),(5,0),(5,1),(6,1),(6,8),(5,8),(5,9),(1,9),(1,8),(0,8),(0,1),(1,1)],[(1.8,1.8),(4.2,1.8),(4.2,7.2),(1.8,7.2)]),
'N':([(0,0),(2,0),(4.4,4.6),(4.4,0),(6.2,0),(6.2,9),(4.4,9),(1.8,4.2),(1.8,9),(0,9)],)}
L={'@':[[(3.6,3.2),(2.6,3.6),(1.8,2.8),(2,1.4),(3,.8),(3.8,1.4),(3.7,3),(4.6,3.5),(5.3,2.2),(5,0),(3.4,-1.2),(1.6,-.9),(.3,.8),(.4,3),(1.7,4.6),(4,4.7)]],
'c':[[(3.1,.8),(2.2,0),(.9,.3),(.1,1.7),(.6,3.4),(1.9,4),(3.1,3.3)]],'u':[[(.1,0),(.2,2.6),(1,3.9),(2.3,3.8),(3.1,2.7)],[(3.1,0),(3.1,4)]],'b':[[(.1,-2.4),(.1,4)],[(.1,1),(1.2,0),(2.6,.4),(3.2,2),(2.6,3.6),(1.2,4),(.1,3.1)]],
'i':[[(.2,0),(.2,4)],[(.2,-1.9),(.25,-1.5)]],'t':[[(1,-1.7),(1,2.8),(1.6,4),(2.5,3.8)],[(0,.1),(2.4,0)]],'r':[[(.1,0),(.1,4)],[(.1,1.4),(1,.2),(2.2,.1)]],'o':[[(1.6,0),(.4,.8),(.1,2.2),(.8,3.7),(1.9,4),(3,3.1),(3.2,1.7),(2.6,.4),(1.6,0)]],'n':[[(.1,0),(.1,4)],[(.1,1.2),(1.2,0),(2.5,.3),(3,1.4),(3,4)]]}
def blank(amp):
    t=Tie.__new__(Tie); t.im=Image.new('L',(W*SS,H*SS),255); t.d=ImageDraw.Draw(t.im); t.k=0; t.amp=amp; return t
def put(page,t,col):
    m=t.im.resize((W,H),Image.BOX).point(lambda v:255*(v<128)); page.paste(col,(0,0),m)
def word(x0,y0,ux,uy):
    out=[]; x=x0
    for i,ch in enumerate('CUBICTRON'):
        w=max(p[0] for p in G[ch][0]); a=math.radians([-1.6,1,-.7,1.5,-1.2,.9,-1.4,1.2,-.8][i]); dy=[2,-2,1.5,-1,2,-2.5,1,-1.5,2][i]
        cx,cy=x+w*ux/2,y0+4.5*uy+dy
        f=lambda P:[(cx+((p[0]-w/2)*ux)*math.cos(a)-((p[1]-4.5)*uy)*math.sin(a),cy+((p[0]-w/2)*ux)*math.sin(a)+((p[1]-4.5)*uy)*math.cos(a)) for p in P]
        out.append([f(P) for P in G[ch]]); x+=(w+1.15)*ux
    return out,x-1.15*ux
def banner(name,bg,tone,floor,face,edge,label,ltext,sticker):
    page=Image.new('RGB',(W,H),bg)
    t=blank(1.5); Z=[(212,56),(188,60),(174,63),(161,57),(147,48,1),(150,66,1),(161,57),(176,46,1),(188,59),(201,68,1),(212,56)]
    t.pen([((p[0]-179.5)*10.5+640,(p[1]-57)*8.4+128,17,*p[2:]) for p in Z]); put(page,t,tone)
    t=blank(1.5); t.shape([(-20,742,1),(-20,610,1),(180,603),(420,612),(640,604),(900,613),(1120,602),(1300,609,1),(1300,742,1)],0); put(page,t,floor)
    ls,xe=word(272,281,8.25,10.6); print(name,'rotulo hasta',xe)
    t=blank(.6)
    for o in range(0,8):
        for P in ls: t.poly([(x+o,y+o) for x,y in P[0]],0)
    for P in ls:
        q=[(x+7,y+7,7 if sticker else 1.5,1) for x,y in P[0]]; t.pen(q+q[:1])
        if sticker: q=[(x,y,10,1) for x,y in P[0]]; t.pen(q+q[:1])
    put(page,t,edge); t=blank(.55)
    for P in ls:
        t.shape([(*p,1) for p in P[0]],0)
        for h in P[1:]: t.shape([(*p,1) for p in h],255)
    put(page,t,face)
    if label:
        t=blank(1); t.shape([(413,397,1),(500,399),(623,395,1),(627,435,1),(520,438),(410,436,1)],0); put(page,t,label)
    t=blank(.7); x=428; u=4.05
    for i,ch in enumerate('@cubictron'):
        w=max(p[0] for s in L[ch] for p in s)
        for s in L[ch]: t.pen([(x+p[0]*u,411+p[1]*u+[0,1,-1,0,1,-1,1,0,-1,1][i],3.7) for p in s])
        x+=w*u+7.2
    print('usuario hasta',x-7.2); put(page,t,ltext)
    for im,h,left,right,base in ((Image.open(S+'/point_im.png'),350,None,245,661),(Image.open(S+'/smug_im.png'),400,None,1019,668),(ref34(),362,None,1269,662)):
        l=layer(im,1); l=layer(im,h/l.height); x=right-l.width; y=base-l.height
        if sticker:
            a=np.pad(np.asarray(l.split()[3])>0,8); m=np.zeros_like(a)
            for dy in range(-6,7):
                for dx in range(-6,7):
                    if dx*dx+dy*dy<=38: m|=np.roll(np.roll(a,dy,0),dx,1)
            page.paste('white',(x-8,y-8),Image.fromarray((m*255).astype('uint8')))
        page.paste(l,(x,y),l); print(l.size,'x',x,x+l.width,'y',y,y+l.height)
    r=page.resize((W*2,H*2),0); r.save(f'{OUT}/banner_cubictron_{name}.png'); return r
T=(1,125,123); K0=(0,0,0); WH=(255,255,255)
P={'teal':(T,(1,103,101),K0,WH,K0,K0,WH,True),'white':(WH,(214,234,233),T,K0,T,T,WH,False)}
if MODE in P: banner(MODE,*P[MODE]); sys.exit()
r=[Image.open(f'{OUT}/banner_cubictron_{n}.png') for n in P]
qa=Image.new('RGB',(1600,1220),(24,26,27)); y=20
for b in r:
    s=b.crop((0,508,2560,932)); p=s.resize((1560,258),Image.LANCZOS); ImageDraw.Draw(p).rectangle([309,0,1251,257],outline=(230,70,60),width=2); qa.paste(p,(20,y)); y+=270
    qa.paste(b.crop((507,508,2053,932)).resize((1140,312),Image.LANCZOS),(20,y)); qa.paste(b.resize((400,225),Image.LANCZOS),(1180,y+43)); y+=325
qa.save(OUT+'/banner_qa_safezones.png')
