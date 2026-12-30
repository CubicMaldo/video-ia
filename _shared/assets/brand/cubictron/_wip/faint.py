import sys; from cuts import *
for n in ('point','shrug','shock','smug'):
    im=Image.open(f'{S}/{n}_im.png'); l=np.asarray(layer(im,K,False).split()[0]).astype(int); mn=np.asarray(Image.fromarray(l.astype('uint8')).filter(ImageFilter.MinFilter(3))).astype(int)
    c=(l<215)&(mn>70); ys,xs=np.nonzero(c); print(n,sorted({(int(x/K)//3*3,int(y/K)//3*3) for x,y in zip(xs,ys)},key=lambda p:p[1]))
