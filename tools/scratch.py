"""The sofa and the bed after one, two and three visits: claws, then stuffing, then ruins.
Drawn over the whole piece, so that what was scratched stays scratched."""
import os, random
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/pixellab/iso/'
def claws(im,x,y,dx,dy,n=4,l=12,gap=(3,1)):
    # three or four rips side by side: dark in the middle, a pale torn edge beside it
    p=im.load(); src=im.copy().load(); w,h=im.size; n=3; l=l+4
    ok=lambda c,v:0<=c<w and 0<=v<h and src[c,v][3]>127 and sum(src[c,v][:3])>130
    dark=set(); pale=set()
    for k in range(n):
        m=l-(3 if k!=1 else 0)
        for i in range(m):
            u=x+round(k*gap[0]*1.7+i*dx); v=y+round(k*gap[1]*1.7+i*dy+i*i*.012)
            dark.add((u,v))
            if m*.2<i<m*.75: dark.add((u+1,v) if dy>.6 else (u,v+1))
            pale.add((u+2,v) if dy>.6 else (u,v+2)); 
    for c,v in pale-dark:
        if ok(c,v): r=src[c,v]; p[c,v]=tuple(min(255,int(q*.5+118)) for q in r[:3])+(255,)
    for c,v in dark:
        if ok(c,v): r=src[c,v]; p[c,v]=tuple(int(q*.24+12) for q in r[:3])+(255,)
def fluff(im,x,y,r,seed):
    # a torn hole with stuffing that swells out of it in clumps
    rnd=random.Random(seed); p=im.load(); src=im.copy().load(); blob=set()
    for _ in range(5+r):
        cx=x+rnd.randint(-r*2,r*2); cy=y+rnd.randint(-r//2,r//2); q=rnd.randint(1,max(2,r-1))
        for v in range(-q,q+1):
            for u in range(-q-1,q+2):
                if u*u*.6+v*v<=q*q: blob.add((cx+u,cy+v))
    ok=lambda c,v:0<=c<im.width and 0<=v<im.height and src[c,v][3]>127
    for c,v in blob:
        for u,t in((1,0),(-1,0),(0,1),(0,-1)):
            if (c+u,v+t) not in blob and ok(c+u,v+t): p[c+u,v+t]=(38,44,62,255)
    for c,v in blob:
        if ok(c,v): p[c,v]=((222,216,208) if (c,v+1) not in blob or (c*7+v*5)%11==0 else (255,253,246))+(255,)
def crop(n):
    m=Image.open(D+n+'.png').convert('RGBA'); return m.crop(m.getbbox())
S1=[(54,30,.45,.9),(33,20,.35,.95)]; S2=[(72,22,.45,.9),(40,42,.45,.9),(60,10,.3,.95),(12,52,.2,1)]; S3=[(82,30,.4,.9),(24,26,.35,.95),(14,56,.2,1),(70,34,.45,.9)]
B1=[(62,38,.9,.45),(48,48,.9,.45)]; B2=[(78,46,.9,.45),(60,28,.9,.45),(34,26,.9,.4),(68,62,.1,1)]; B3=[(84,40,.9,.45),(56,44,.9,.45),(40,20,.9,.4),(90,56,.1,1),(48,58,.1,1)]
for n,a,b,c,f2 in(('h_sofa',S1,S2,S3,[(62,40,4),(44,24,3)]),('h_bed',B1,B2,B3,[(72,44,4),(52,52,3),(22,30,3)])):
    bed=n=='h_bed'; gap=(-2,3) if bed else (3,1)
    i=crop(n)
    for q in a: claws(i,*q,gap=gap if q[3]<.9 or not bed else (3,1),l=15 if bed else 13)
    i.save(D+n+'_1.png')
    for q in b: claws(i,*q,gap=gap if q[3]<.9 or not bed else (3,1),l=15 if bed else 13)
    for k,(x,y,r) in enumerate(f2): fluff(i,x,y,r,k+3)
    i.save(D+n+'_2.png')
    j=crop(n+'_b')
    for q in a+b+c: claws(j,*q,gap=gap if q[3]<.9 or not bed else (3,1),l=15 if bed else 13)
    for k,(x,y,r) in enumerate(f2): fluff(j,x+6,y+2,r,k+9)
    j.save(D+n+'_3.png')
o=Image.new('RGB',(1480,760),(190,140,90))
for r,n in enumerate(('h_sofa','h_bed')):
    for k in range(4):
        m=crop(n) if k==0 else Image.open(D+f'{n}_{k}.png'); m=m.resize((m.width*3,m.height*3),0); o.paste(m,(k*365+10,r*370+10),m)
o.save('/tmp/sc.png')
