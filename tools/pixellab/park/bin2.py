from acts2 import *
B='../leash/tools/pixellab/base/'; bn=Image.open('iso/bin_open.png').convert('RGBA'); bn=bn.crop(bn.getbbox())
def comp(n,dx=0):
    d=Image.open(B+n+'.png').convert('RGBA'); d=d.crop(d.getbbox()); print(n,d.size,bn.size)
    c=Image.new('RGBA',(112,80)); c.alpha_composite(bn,(112-bn.width-2,80-bn.height-8)); c.alpha_composite(d,(6+dx,80-d.height-3)); return c
if __name__=='__main__':
    s=left()
    for n in sys.argv[1:]:
        im=comp(n); im.save(f'out/{n}_binstart.png')
        print(anim((f'{n}_binin',im,'the dog walks into the open mouth of the fallen green trash bin and crawls deep inside it head first, until only its rear end and wagging tail stick out of the bin, rear end wiggling; the bin stays in place')),s-left())
        last=Image.open(f'out/{n}_binin_8.png')
        print(anim((f'{n}_binout',last,'the dog crawls backwards out of the trash bin dragging a big pile of garbage and a fish bone in its mouth, drops it on the ground in front of the bin and greedily eats it; the bin stays in place')),s-left())
    o=Image.new('RGB',(9*230,len(sys.argv[1:])*330),(120,170,100)); 
    for r,n in enumerate(sys.argv[1:]):
        for q,m in enumerate(('binin','binout')):
            for k in range(9):
                i=Image.open(f'out/{n}_{m}_{k}.png').convert('RGBA'); i=i.resize((i.width*2,i.height*2),0); o.paste(i,(k*230,r*330+q*165),i)
    o.save('/tmp/bn.png')
