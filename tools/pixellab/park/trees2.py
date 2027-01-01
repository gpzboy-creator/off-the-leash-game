from gen import *
import numpy as np
E=', only the tree itself with bare roots, no grass tile, no ground, no base, one isolated object on an empty transparent background'
for n,d,w,h,sd in(('tree_big','a huge old sycamore tree with a very wide layered bright green crown and a thick brown trunk',152,160,7),('tree_ash','a tall leafy park tree with a high oval fresh green crown and a long straight brown trunk',104,144,3)):
    if not os.path.exists(f'iso/{n}.png'): obj(n,d+E,w,h,sd)
print(left()); o=Image.new('RGB',(1500,420),(116,180,90)); x=0
def clean(n,x0,x1,top,bot):
    a=np.array(Image.open(f'iso/{n}.png').convert('RGBA')); b=Image.fromarray(a).getbbox(); a=a[b[1]:b[3],b[0]:b[2]].copy(); Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; r,g,bl=[a[...,i].astype(int) for i in range(3)]
    if top: a[(Y>=top)&((X<x0)|(X>x1)|(Y>bot)|(g>r+4))]=0
    a[a[...,3]<=127]=0; Image.fromarray(a).save(f'iso/{n}_c.png'); return Image.fromarray(a)
for n,*q in(('tree_big',0,0,0,0),('tree_ash',0,0,0,0),('tree_oak',28,86,76,106),('tree_cypress',0,0,0,0),('tree_bloom',25,58,76,90),('tree_pine',28,66,112,124),('tree_palm',28,54,110,120),('tree_orange',0,0,0,0)):
    m=clean(n,*q); print(n,m.size); m=m.resize((m.width*2,m.height*2),0); o.paste(m,(x,400-m.height),m); x+=m.width+6
o.save('/tmp/tr.png')
from scipy import ndimage
clean('tree_ash',24,45,106,126)
names=['tree_big','tree_ash','tree_oak','tree_cypress','tree_bloom','tree_pine','tree_palm','tree_orange']
for n in names:
    a=np.array(Image.open(f'iso/{n}_c.png')); l,k=ndimage.label(a[...,3]>127,np.ones((3,3))); a[l!=np.argmax(np.bincount(l[l>0]))]=0; Image.fromarray(a).save(f'../leash/tools/pixellab/iso/{n}.png')
