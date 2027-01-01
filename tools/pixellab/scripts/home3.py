from gen import *
E=', one isolated object on an empty transparent background, no room, no floor, no walls'
J=[('h_fridge','a tall retro mint green refrigerator, closed, round magnets on the door, its front facing the lower left corner'+E,48,88),
('h_coffee_b','a broken low brown wooden table, one side collapsed to the ground with a snapped leg, splinters, a broken blue vase with red flowers beside it'+E,72,56),
('h_chair_b','a pile of broken wooden chair parts: backrest, round red seat, snapped legs, splinters'+E,56,40),
('h_lamp_b','a floor lamp lying on its side on the ground, long brass pole, crumpled yellow lampshade, glass shards'+E,80,48),
('h_tv','an old grey box television standing upright with a glowing blue screen on a low brown wooden cabinet, screen facing the lower left corner'+E,72,64),
('h_tv_b','an old grey box television with a smashed black broken screen and sparks, on a broken low brown wooden cabinet, screen facing the lower left corner'+E,72,64)]
with ThreadPoolExecutor(5) as p: list(p.map(lambda j:obj(*j,seed=11),J))
print(left()); o=Image.new('RGB',(1300,300),(200,170,130)); x=0
for j in J:
    m=Image.open(f'iso/{j[0]}.png'); m=m.resize((m.width*3,m.height*3),0); o.paste(m,(x,0),m); x+=m.width+10
o.save('/tmp/h3.png')
