from acts2 import *
def pad(im,s=64):
    o=Image.new('RGBA',(s,s)); x0,y0,x1,y1=im.getbbox(); c=im.crop((x0,y0,x1,y1)); o.paste(c,((s-c.width)//2,s-4-c.height)); return o
W=pad(Image.open('iso/warden.png'),80)
import numpy as np
m=np.array(W).copy(); r,g,b=[m[...,i].astype(int) for i in range(3)]
Cc=pad(Image.open('iso/cat.png')); K=pad(Image.open('iso/kid.png')); G=pad(Image.open('iso/kid2_sit.png'))
def rot(k,im,t):
    if os.path.exists(f'out/rot_{k}_0.png'): return
    wait(start('/generate-8-rotations-v3',{'first_frame':b64(im),'first_frame_direction':'south','description':t,'no_background':True,'seed':5},'rot_'+k),'rot_'+k)
if __name__=='__main__':
    s=left(); rot('warden',W,'grumpy park inspector with a big mustache, dark blue uniform and cap'); rot('kid',K,'little boy with brown hair, yellow shirt, blue shorts')
    for r in [('cat_swipe',Cc,'the cat arches its back, fur standing up, hisses with open mouth and swipes fast with the front paw and sharp claws, then stands again'),('cat_idle',Cc,'the cat sits down and calmly licks its front paw, tail tip twitching')]: print(anim(r))
    print(s-left(),left())
    o=Image.new('RGB',(9*130,4*135),(150,170,150))
    for y,n in enumerate(('rot_warden','rot_kid','cat_swipe','cat_idle')):
        for k in range(9):
            f=f'out/{n}_{k}.png'
            if os.path.exists(f): i=Image.open(f).convert('RGBA'); i=i.crop(((i.width-64)//2,i.height-64,(i.width+64)//2,i.height)).resize((128,128),0); o.paste(i,(k*130,y*135),i)
    o.save('/tmp/p2.png')
