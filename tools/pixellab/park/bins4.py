from gen import *
E=', one isolated object on an empty transparent background, no ground, no shadow'
for n,d,w,h in(('bin_up','a tall green plastic wheelie trash bin standing upright, closed lid, two dark wheels at the lower right, bright green'+E,44,56),('small_up','a small round park litter basket made of dark grey metal slats with a silver rim, a little trash on top, standing upright'+E,32,32)):
    if not os.path.exists(f'iso/{n}.png'): obj(n,d,w,h)
print(left())
# what people throw: small things, drawn by hand, two times
K={'.':None,'k':(29,47,58),'w':(250,250,245),'g':(190,200,205),'r':(226,58,52),'y':(255,207,63),'d':(214,150,40),'b':(127,212,255)}
P={'bit_can':['..kkk...','.kgggk..','krrrrrk.','krwwrrk.','krrrrrk.','.kgggk..','..kkk...'],'bit_peel':['....kk....','...kyyk...','..kyyyyk..','.kyykkyyk.','kyyk..kydk','kdk....kkk'],'bit_ball':['..kkkk..','.kwwgwk.','kwgwwwgk','kwwwgwwk','.kgwwgk.','..kkkk..'],'bit_cup':['kkkkkkk.','kwwwwwk.','.kbbbk..','.kwbwk..','.kwwwk..','..kkk...']}
for n,r in P.items():
    i=Image.new('RGBA',(max(map(len,r)),len(r)))
    for y,l in enumerate(r):
        for x,c in enumerate(l):
            if K[c]: i.putpixel((x,y),K[c]+(255,))
    i.save(f'iso/{n}.png')
D='../leash/tools/pixellab/iso/'; import shutil
shutil.copy(D+'bin.png',D+'old/bin.png'); shutil.copy(D+'litter.png',D+'old/litter.png')
shutil.copy('iso/bin_up.png',D+'bin.png'); shutil.copy('iso/small_up.png',D+'small_bin.png')
for n in('small_bin_b','bag','bag_b',*P): shutil.copy(f'iso/{n}.png',D+n+'.png')
m=Image.open(D+'old/litter.png').convert('RGBA'); m=m.crop(m.getbbox()); m.resize((27,17),Image.BOX).save(D+'litter.png')
o=Image.new('RGB',(1300,300),(110,170,90)); x=5
for f in ['bin','bin_b','small_bin','small_bin_b','bag','bag_b','litter',*P]:
    m=Image.open(D+f+'.png').convert('RGBA'); m=m.crop(m.getbbox()); print(f,m.size,end=' '); m=m.resize((m.width*3,m.height*3),0); o.paste(m,(x,290-m.height),m); x+=m.width+8
o.save('/tmp/bs.png')
