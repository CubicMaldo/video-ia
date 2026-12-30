import sys;from PIL import Image,ImageDraw
S,B=sys.argv[1:3]
def flat(p):
    i=Image.open(p).convert('RGBA');b=Image.new('RGBA',i.size,'white');b.alpha_composite(i);return b.convert('L')
def base(n):
    g=flat(f'{B}/cutouts/{n}.png');k=408/g.height;r=g.resize((round(g.width*k*4),1632),Image.LANCZOS)
    q=Image.new('L',(240*4,430*4),255);q.paste(r,((960-r.width)//2,11*4));return q
def grid(im,box,z,out):
    x0,y0,x1,y1=box;c=im.crop([v*4 for v in box]).resize(((x1-x0)*z,(y1-y0)*z),Image.BICUBIC).convert('RGB');d=ImageDraw.Draw(c)
    for x in range(x0-x0%10,x1,10):
        d.line([((x-x0)*z,0),((x-x0)*z,c.height)],fill=(255,150,150) if x%50 else (255,0,0)); d.text(((x-x0)*z+1,0),str(x),fill=(0,0,255))
    for y in range(y0-y0%10,y1,10):
        d.line([(0,(y-y0)*z),(c.width,(y-y0)*z)],fill=(255,150,150) if y%50 else (255,0,0)); d.text((1,(y-y0)*z+1),str(y),fill=(0,0,255))
    c.save(out)
if __name__=='__main__':
    for n in ('a_front','a_side'):
        im=base(n);im.save(f'{S}/{n}_base.png')
        grid(im,(10,0,230,160),7,f'{S}/{n}_g1.png');grid(im,(10,135,230,300),7,f'{S}/{n}_g2.png');grid(im,(10,290,230,426),7,f'{S}/{n}_g3.png')
