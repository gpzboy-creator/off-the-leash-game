from gen import *
E=', one isolated whole tree on an empty transparent background, trunk base visible at the bottom, lush and detailed'
J=[('tree_oak','a big old oak tree with a wide round layered green crown and a thick brown trunk with roots'+E,112,128),
('tree_cypress','a tall slim dark green cypress tree, narrow pointed column shape, short trunk'+E,56,136),
('tree_bloom','a big blossoming tree with a wide crown full of pink flowers and a curved brown trunk'+E,104,120),
('tree_pine','a tall stone pine tree with a high reddish trunk and a flat umbrella shaped dark green crown'+E,112,136),
('tree_palm','a tall date palm tree with a long textured trunk and big arching green leaves, hanging orange dates'+E,104,136),
('tree_orange','a medium orange tree with a round dark green crown with many oranges and a short trunk'+E,80,96)]
a=left()
with ThreadPoolExecutor(3) as p: list(p.map(lambda j:0 if os.path.exists(f'iso/{j[0]}.png') else obj(*j),J))
print(a,left()); o=Image.new('RGB',(1400,420),(116,180,90)); x=0
D='../leash/tools/pixellab/iso/'
L=[D+'tree.png',D+'palm.png']+[f'iso/{j[0]}.png' for j in J]
for f in L:
    m=Image.open(f).convert('RGBA'); b=m.getbbox(); print(f,b); m=m.crop(b); m=m.resize((m.width*2,m.height*2),0); o.paste(m,(x,400-m.height),m); x+=m.width+8
o.save('/tmp/tr.png')
