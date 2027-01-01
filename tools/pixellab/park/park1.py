from gen import *
import os
E=', one isolated object on an empty transparent background, no road'
LL=', seen from its front, driving toward the lower left corner'; UR=', seen from its back with red tail lights, driving away toward the upper right corner'
C=[('red','a small cute red hatchback car'),('taxi','a small cute yellow taxi car with a taxi sign on the roof'),('van','a small cute light blue delivery van')]
J=[(f'car_{n}_f',d+LL+E,88,72) for n,d in C]+[(f'car_{n}_b',d+UR+E,88,72) for n,d in C]
J+=[('swing','an empty playground swing set frame, a tall red and blue A-shaped metal frame with one long top bar, no seats, no ropes, no people'+E,104,88),
('sandbox','a square wooden sandbox with yellow sand, a red bucket, a small shovel and a sand castle'+E,80,56),
('seesaw','a playground seesaw, a long yellow plank on a red base with handles, no people'+E,88,56)]
P=', full body, pixel art game character sprite, chibi proportions with a big head, thick dark outline, bright colors, standing, plain empty background'
S=[('warden','a grumpy park inspector man with a big mustache, dark blue uniform, cap with a badge, holding a notepad'+P,64,64),
('cat','a sassy chubby orange tabby cat standing seen from the side facing right, tail up, smug face'+P,48,48),
('kid_sit','a happy little boy with brown hair, yellow shirt and blue shorts, sitting with both legs stretched out forward and arms up, seen from the front slightly from the side'+P,48,48),
('kid2_sit','a happy little girl with two black pigtails, pink dress, sitting with both legs stretched out forward, seen from the front slightly from the side'+P,48,48),
('kid','a happy little boy with brown hair, yellow shirt and blue shorts, standing, seen from the front'+P,48,48)]
def ch(n,d,w,h):
    r=call('/create-image-pixen',{'description':d,'image_size':{'width':w,'height':h},'no_background':True,'outline':'single color outline','detail':'medium detail','view':'low top-down','seed':7}); im=r.get('image') or r['images'][0]; Image.open(io.BytesIO(base64.b64decode(im['base64'].split(',')[-1]))).convert('RGBA').save(f'iso/{n}.png')
a=left()
with ThreadPoolExecutor(5) as p:
    list(p.map(lambda j:0 if os.path.exists(f'iso/{j[0]}.png') else obj(*j),J)); list(p.map(lambda j:0 if os.path.exists(f'iso/{j[0]}.png') else ch(*j),S))
print(a,left()); o=Image.new('RGB',(1500,640),(150,160,150)); x=y=0
for j in J+S:
    m=Image.open(f'iso/{j[0]}.png'); m=m.resize((m.width*3,m.height*3),0)
    if x+m.width>1500: x=0; y+=215
    o.paste(m,(x,y),m); x+=m.width+6
o.save('/tmp/pk.png')
