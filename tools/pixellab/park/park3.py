from park2 import *
def noshade(f):
    m=np.array(Image.open(f).convert('RGBA')).copy(); r,g,b=[m[...,i].astype(int) for i in range(3)]; ys=np.nonzero(m[...,3])[0].max(); Y=np.mgrid[:m.shape[0],:m.shape[1]][0]
    q=(Y>ys-9)&(abs(r-70)<22)&(abs(g-66)<22)&(abs(b-96)<26)&(r>48); m[q]=0; return Image.fromarray(m)
WS,WN=noshade('out/rot_warden_2.png'),noshade('out/rot_warden_3.png'); WS.save('out/view_warden_se.png'); WN.save('out/view_warden_ne.png')
KS,KN=[Image.open(f'out/rot_kid_{i}.png').convert('RGBA') for i in(2,3)]
R='the child runs forward in place, happy quick little steps, legs alternating clearly, arms swinging, laughing'
J=[('warden_walk_se',WS,WALK),('warden_walk_ne',WN,WALK),('warden_angry',WS,'the inspector blows a whistle angrily and points forward with his stretched arm, stamping his foot'),('kid_run_se',KS,R),('kid_run_ne',KN,R)]
if __name__=='__main__':
    s=left()
    with ThreadPoolExecutor(3) as p: print(list(p.map(anim,J)))
    print(s-left(),left())
    o=Image.new('RGB',(9*130,5*135),(150,170,150))
    for y,(n,_,_) in enumerate(J):
        for k in range(9):
            f=f'out/{n}_{k}.png'
            if os.path.exists(f): i=Image.open(f).convert('RGBA'); i=i.crop(((i.width-64)//2,i.height-64,(i.width+64)//2,i.height)).resize((128,128),0); o.paste(i,(k*130,y*135),i)
    o.save('/tmp/p3.png')
