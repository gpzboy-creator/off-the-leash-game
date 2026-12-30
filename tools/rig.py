"""Smooth gallop from the seven drawn key poses: the original body, with legs whose
joints pass through every drawn pose on a closed curve."""
import os, numpy as np
from PIL import Image, ImageDraw
from scipy.interpolate import CubicSpline, PchipInterpolator
D=os.path.dirname(os.path.abspath(__file__))+'/'
at=Image.open(D+('dog_run_atlas.png' if os.path.exists(D+'dog_run_atlas.png') else 'dog/i0.png')).convert('RGBA')
F=lambda n:at.crop((n%6*600,n//6*440,n%6*600+600,n//6*440+440))
KEYS=[11,13,2,3,8,9,12]
# joints read off the drawings: hip/shoulder, knee/elbow, hock/wrist, paw
NH=[[(190,210),(236,268),(224,312),(262,356)],[(185,222),(226,276),(213,335),(255,384)],[(160,208),(150,262),(62,284),(28,346)],[(165,208),(142,256),(76,268),(38,310)],[(180,212),(160,264),(106,280),(86,330)],[(190,200),(234,254),(212,296),(254,330)],[(190,220),(226,274),(196,325),(244,364)]]
FH=[[(195,210),(236,276),(226,336),(262,384)],[(190,222),(206,284),(151,312),(148,366)],[(168,208),(176,270),(104,308),(78,380)],[(172,208),(168,268),(102,284),(80,326)],[(186,212),(184,276),(146,300),(138,356)],[(196,200),(248,258),(192,282),(222,334)],[(196,220),(256,276),(252,334),(298,384)]]
NF=[[(355,215),(320,272),(313,330),(272,330)],[(355,235),(318,292),(313,345),(265,348)],[(370,210),(386,266),(462,298),(500,330)],[(385,215),(400,276),(468,302),(510,322)],[(350,220),(326,276),(327,348),(346,386)],[(350,205),(306,282),(288,346),(272,382)],[(355,230),(318,294),(296,350),(264,374)]]
FF=[[(365,215),(368,276),(372,318),(332,346)],[(365,235),(368,292),(386,318),(352,350)],[(378,210),(404,272),(444,290),(426,326)],[(392,215),(414,290),(476,346),(512,370)],[(360,220),(402,282),(456,328),(494,346)],[(360,205),(350,272),(368,310),(330,336)],[(365,230),(356,288),(378,332),(336,358)]]
HEAD=[90,113,77,96,94,92,109]; RUMP=[158,172,152,150,158,145,168]; EXT=[0,.1,.85,1,.65,.15,0]
n=7; T=np.arange(n)/n
def harmonic(v,k=1):
    v=np.array(v,float); c=np.fft.rfft(v)/n
    return lambda t:c[0].real+sum(2*(c[j]*np.exp(2j*np.pi*j*t)).real for j in range(1,k+1))
head,rump,ext=harmonic(HEAD),harmonic(RUMP),harmonic(EXT)
def closed(v):
    v=np.array(v,float); return CubicSpline(np.append(T,1),np.append(v,v[0]),bc_type='periodic')
def rig(leg):
    leg=np.array(leg,float); out=[]
    for j in range(3):
        d=leg[:,j+1]-leg[:,j]; a=np.arctan2(d[:,1],d[:,0]); a=(a-np.pi/2+np.pi)%(2*np.pi)-np.pi
        out.append((closed(a),closed(np.hypot(*d.T))))
    # the paw's own path, for exact contact with the drawings
    return out
RIG={k:rig(v) for k,v in dict(NH=NH,FH=FH,NF=NF,FF=FF).items()}
def collar(f,dx=0,top=None):
    y0=f.getbbox()[1] if top is None else top; a=f.getchannel('A'); l=Image.new('RGBA',f.size); d=ImageDraw.Draw(l)
    d.line([(372+dx,y0+62),(436+dx,y0+112)],fill=(226,59,52,255),width=17)
    d.ellipse([(424+dx,y0+108),(440+dx,y0+124)],fill=(255,207,63,255))
    m=Image.fromarray(np.minimum(np.array(a),np.array(l.getchannel('A')))); f=f.copy(); f.paste(l,(0,0),m); return f
base=collar(F(11))
def cut(poly,im=base):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(poly,fill=255); o=Image.new('RGBA',im.size); o.paste(im,(0,0),Image.fromarray(np.minimum(np.array(m),np.array(im.getchannel('A'))))); return o
TAIL=cut([(0,180),(140,180),(158,205),(160,232),(120,275),(0,275)])
TRUNK=[(146,190),(180,120),(370,60),(560,60),(560,215),(425,215),(408,252),(372,268),(345,270),(300,256),(262,238),(238,240),(200,248),(168,238),(150,218)]
def mouth(kind,base=base):
    """The same head with the jaw shut or thrown open, tipped down or up."""
    f=base.copy(); f.paste((0,0,0,0),(0,0),(lambda m:(ImageDraw.Draw(m).polygon([(437,150),(470,153),(522,153),(522,215),(474,215),(449,186)],fill=255),m)[1])(Image.new('L',f.size,0)))
    d=ImageDraw.Draw(f); ink=(14,19,18,255); coat=(34,39,43,255)
    if kind=='shut':
        d.polygon([(430,146),(502,152),(497,168),(462,180),(436,186)],fill=ink); d.polygon([(434,150),(496,157),(490,165),(460,175),(438,180)],fill=coat); d.line([(446,154),(504,155)],fill=ink,width=4)
    else:
        d.polygon([(430,146),(506,150),(505,160),(470,161),(452,172),(466,198),(498,210),(496,226),(462,226),(434,196)],fill=ink)
        d.polygon([(446,158),(488,159),(474,180),(480,203),(464,200),(448,178)],fill=(150,34,48,255))
        d.polygon([(453,184),(474,186),(490,200),(484,207),(464,202)],fill=(238,120,142,255))
        d.polygon([(432,166),(446,178),(462,203),(493,212),(490,221),(462,221),(437,195)],fill=coat)
        for x in(468,484,498): d.polygon([(x-6,157),(x+5,157),(x,171)],fill=(250,248,240,255))
        d.polygon([(484,210),(495,211),(492,197)],fill=(250,248,240,255))
    m=Image.new('L',f.size,0); ImageDraw.Draw(m).polygon([(372,60),(560,60),(560,240),(455,232),(425,190),(385,150),(362,120)],fill=255)
    h=Image.new('RGBA',f.size); h.paste(f,(0,0),m); trunk=f.copy(); trunk.paste((0,0,0,0),(0,0),m)
    j=Image.new('RGBA',f.size); ImageDraw.Draw(j).ellipse([(368,118),(444,206)],fill=(30,34,38,255))
    o=Image.new('RGBA',f.size); o.alpha_composite(trunk); o.alpha_composite(j)
    o.alpha_composite(h.rotate(17 if kind=='open' else -7,center=(402,168),resample=Image.BICUBIC))
    return collar(o,0,90)
TRUNK_UP=[(146,190),(180,120),(340,20),(580,20),(580,235),(440,232),(408,252)]+TRUNK[7:]
BODY={'pant':cut(TRUNK),'open':cut(TRUNK_UP,mouth('open')),'shut':cut(TRUNK_UP,mouth('shut'))}
NOSE={11:(0,0),13:(2,23),2:(15,6),3:(12,21),8:(6,9),9:(-3,6),12:(-1,20)}
def drawn(n,kind='pant'):
    """An original drawing as it is, or with a barking head in its own place."""
    f=collar(F(n),{2:22,3:18}.get(n,0))
    if kind=='pant': return f
    x,y=NOSE[n]; back=lambda im,a,b:im.transform(im.size,Image.AFFINE,(1,0,a,0,1,b))
    return back(mouth(kind,back(F(n),x,y)),-x,-y)
def capsule(d,a,b,wa,wb,c):
    k=24
    for i in range(k+1):
        s=i/k; x=a[0]+(b[0]-a[0])*s; y=a[1]+(b[1]-a[1])*s; r=(wa+(wb-wa)*s)/2; d.ellipse([x-r,y-r,x+r,y+r],fill=c)
def limb(o,pts,w,near,sock):
    d=ImageDraw.Draw(o); line=(10,16,14,255); fill=(29,34,38,255) if near else (20,26,25,255); hi=(40,46,50,255) if near else (28,34,33,255)
    mid=pts[0]+(pts[1]-pts[0])*.62; wm=w[0]+(w[1]-w[0])*.62
    # the outline starts below the thigh, so that the leg grows out of the body
    if near: capsule(d,mid,pts[1],wm*.9,w[1]+6,line)
    else: capsule(d,pts[0],pts[1],w[0]+6,w[1]+6,line)
    for j in(1,2): capsule(d,pts[j],pts[j+1],w[j]+6,w[j+1]+6,line)
    for j in range(3): capsule(d,pts[j],pts[j+1],w[j],w[j+1],fill)
    capsule(d,mid+(3,0),pts[1]+(3,0),wm*.22,w[1]*.25,hi); capsule(d,pts[1]+(2,0),pts[2]+(1,0),w[1]*.25,w[2]*.3,hi)
    p=pts[3]; v=p-pts[2]; q=p-v/max(np.hypot(*v),1)*13
    capsule(d,q,p,w[3]+8,w[3]+9,line); capsule(d,q,p,w[3]+1,w[3]+2,sock); 
    capsule(d,p,p+np.array([9,3]),w[3]+7,w[3]+3,line); capsule(d,p,p+np.array([8,2]),w[3]-1,w[3]-4,sock)
def pose(t,head_kind='pant'):
    e=float(np.clip(ext(t),0,1)); hy=head(t)-90; ry=rump(t)-158
    sx=1+.13*e
    # body: stretched about the shoulders, rocked by moving rump and head
    X=lambda x:400+(x-400)*sx+10*e
    Y=lambda x,y:y+ry+(hy-ry)*(x-200)/250
    slope=(hy-ry)/250
    def warp(im):
        # inverse map for PIL
        return im.transform(im.size,Image.AFFINE,(1/sx,0,400-(400+10*e)/sx, -slope/sx,1,-(ry-slope*200)-slope*(400-(400+10*e)/sx)),Image.BICUBIC)
    hip=np.array([X(190),Y(190,210)]); sh=np.array([X(357),Y(357,216)])
    def legpts(k,root):
        p=[root]
        for a,l in RIG[k]:
            A=float(a(t))+np.pi/2; L=float(l(t)); p.append(p[-1]+L*np.array([np.cos(A),np.sin(A)]))
        return p
    o=Image.new('RGBA',(600,440)); W=(235,235,228,255); G=(150,150,146,255)
    limb(o,legpts('FH',hip+(5,0)),(62,34,18,13),False,G); limb(o,legpts('FF',sh+(9,0)),(44,28,18,13),False,G)
    tail=TAIL.rotate(7*np.sin(2*np.pi*(t-.1)),center=(152,215),resample=Image.BICUBIC)
    o.alpha_composite(warp(tail))
    o.alpha_composite(warp(BODY[head_kind]))
    limb(o,legpts('NH',hip),(76,40,19,14),True,W); limb(o,legpts('NF',sh),(46,30,19,14),True,W)
    return o
