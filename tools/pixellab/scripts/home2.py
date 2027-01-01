from gen import *
import os
a=left(); R=', cozy home interior'; LW=', its back to the upper left, facing the lower right corner'+R; RW=', its back to the upper right, facing the lower left corner'+R
J=[('h_fridge','a tall retro mint green refrigerator, door closed, magnets and a dog photo on the door'+RW,56,96),
('h_fridge_b','a tall retro mint green refrigerator with its door wide open, messy shelves, milk spilled and food falling out'+RW,64,96),
('h_chicken','a whole golden roast chicken on a silver plate',40,32),
('h_sausages','a string of linked sausages on a small white plate',40,32),
('h_coffee','a low rectangular wooden coffee table with turned legs, a flower vase and a magazine on top'+R,72,56),
('h_coffee_b','a low rectangular wooden coffee table collapsed on one side, one leg chewed off by a dog, splinters, broken vase and flowers on the floor'+R,80,56),
('h_chair','a wooden dining chair with a round red seat'+R,40,56),
('h_chair_b','a wooden dining chair smashed to pieces, chewed broken legs, splinters in a pile'+R,56,48),
('h_broom','a straw broom with a long wooden handle standing upright leaning',32,72),
('h_broom_b','a straw broom snapped in two pieces lying flat, wooden handle chewed with bite marks and splinters',64,40),
('h_lamp','a standing floor lamp with a yellow fabric lampshade and thin brass pole'+R,40,80),
('h_lamp_b','a floor lamp fallen over lying on its side, bent yellow lampshade, broken bulb'+R,80,48),
('h_books','a wooden bookshelf full of colorful books'+LW,72,88),
('h_books_b','a wooden bookshelf half empty, shelves broken and hanging, many books and torn pages fallen in a pile in front of it'+LW,80,96),
('h_vanity','a white bathroom cabinet with a sink and a round mirror, lined with colorful cosmetics, lipsticks, perfume bottles and creams'+RW,64,80),
('h_vanity_b','a white bathroom cabinet with a cracked round mirror, cosmetics knocked over, pink powder and lipstick smeared everywhere, bottles on the floor'+RW,72,80),
('h_foam','a single red and white shaving foam spray can standing upright',32,40),
('h_tv','a flat television on a low wooden stand with a game console'+RW,88,72),
('h_tv_b','a flat television fallen with a cracked smoking screen on a broken low wooden stand'+RW,88,72),
('h_plant','a big monstera plant in a white pot'+R,56,72),
('h_plant_b','a big monstera plant in a white pot tipped over, soil spilled on the floor, broken pot'+R,72,56),
('h_bath','a white bathtub with bubbles and a yellow rubber duck'+LW,88,64),
('h_paper','a roll of white toilet paper on a small metal stand, a little paper hanging',32,40),
('h_cake_b','a strawberry cream cake smashed and half eaten, cream and crumbs splattered around a tilted cake stand',56,40),
('h_basket','a round wicker dog bed with a red cushion and a bone toy',56,40),
('h_door','a closed wooden front door with a small window in a door frame, a doormat and a leash hanging on a hook beside it'+RW,64,96),
('h_door_b','a wide open wooden front door in a door frame, sunlight coming through the opening, a doormat'+RW,64,96),
('h_shoe','one red sneaker, chewed, with a loose lace',32,32)]
with ThreadPoolExecutor(5) as p: out=list(p.map(lambda j:0 if os.path.exists(f'iso/{j[0]}.png') else obj(*j),J))
print(a,left())
o=Image.new('RGB',(1680,900),(200,170,130)); x=y=0
for j in J:
    m=Image.open(f'iso/{j[0]}.png'); m=m.resize((m.width*2,m.height*2),0)
    if x+m.width>1680: x=0; y+=200
    o.paste(m,(x,y),m); x+=m.width+14
o.save('/tmp/h2.png')
