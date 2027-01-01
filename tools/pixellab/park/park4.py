from park2 import *
s=left()
for n,sd in(('slide_big',7),('slide_big2',11)):
    if not os.path.exists(f'iso/{n}.png'):
        from gen import obj
        obj(n,'a tall playground slide with a long wide shiny blue chute going down toward the lower left and a red ladder at its back on the upper right, small yellow platform on top with red handrails, no roof, no people, one isolated object on an empty transparent background',96,96,sd)
print(anim(('cat_run',Cc,'the cat runs away in place at full speed, legs stretching far forward and back, tail straight up, scared')),s-left(),left())
o=Image.new('RGB',(1290,460),(150,170,150))
for i,n in enumerate(('slide_big','slide_big2')):
    m=Image.open(f'iso/{n}.png'); m=m.resize((m.width*3,m.height*3),0); o.paste(m,(i*300,0),m)
for k in range(9):
    m=Image.open(f'out/cat_run_{k}.png').convert('RGBA').resize((140,140),0); o.paste(m,(k*142,310),m)
# the swing without its seats: the right side is clean, the left one is a copy of it
a=np.array(Image.open('iso/swing.png').convert('RGBA')); h,w=a.shape[:2]; Y,X=np.mgrid[:h,:w]
L=72-(Y-29)*12/49
right=(X>=L-3.2)&(X>=57)&(Y>=27)&(a[...,3]>0); R=np.where(right[...,None],a,0).astype(np.uint8)
bar=(Y<=9+(X-31)*20/41+6.5)&(X>=27)&(X<=76)&(a[...,3]>0); B=np.where(bar[...,None],a,0).astype(np.uint8)
out=Image.new('RGBA',(w,h)); out.alpha_composite(Image.fromarray(R).transform((w,h),Image.AFFINE,(1,0,41,0,1,20))); out.alpha_composite(Image.fromarray(B)); out.alpha_composite(Image.fromarray(R)); out.save('iso/swing_frame.png')
m=out.resize((w*3,h*3),0); o.paste(m,(640,0),m); o.save('/tmp/p4.png')
