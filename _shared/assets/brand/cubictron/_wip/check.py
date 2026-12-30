import sys,numpy as np;from PIL import Image
def loose(path):
    im=np.asarray(Image.open(path)).astype(int); ink=(im[...,3]>0)&(im[...,0]<200); seen=np.zeros_like(ink); res=[]
    for y,x in zip(*np.nonzero(ink)):
        if seen[y,x]: continue
        st=[(y,x)];seen[y,x]=1;c=[]
        while st:
            a,b=st.pop();c.append((a,b))
            for i in(-1,0,1):
                for j in(-1,0,1):
                    q=(a+i,b+j)
                    if 0<=q[0]<ink.shape[0] and 0<=q[1]<ink.shape[1] and ink[q] and not seen[q]: seen[q]=1;st.append(q)
        c=np.array(c);res.append((len(c),tuple(c.min(0)[::-1]),tuple(c.max(0)[::-1])))
    return sorted(res)
for p in sys.argv[1:]: print(p.split('/')[-1],[(n,tuple(map(int,a)),tuple(map(int,b))) for n,a,b in loose(p)])
