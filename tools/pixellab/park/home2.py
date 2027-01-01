from gen import *
E=', one isolated object on an empty transparent background, no room'
J=[('h_tvback','an old boxy television on a low wooden stand seen from behind, grey plastic back with ventilation slots and a power cable, two antennas on top, the screen faces away toward the upper left and glows light blue at its edge'+E,64,72),
('h_tvback_b','a broken old boxy television fallen over on a cracked wooden stand seen from behind, smoke marks, loose wires and springs sticking out, bent antenna'+E,72,72),
('h_bed','a cozy double bed with a wooden headboard at the upper left end, white pillows, purple blanket with yellow stars, the bed is long toward the lower right'+E,120,96),
('h_bed_b','a wrecked double bed with a wooden headboard at the upper left end, torn pillows with feathers everywhere, crumpled ripped purple blanket with yellow stars, mattress springs popping out, the bed is long toward the lower right'+E,120,96),
('h_toilet','a small white toilet with open lid, the tank at the back, facing the lower left'+E,48,56),
('h_table','a small simple square wooden kitchen table with a checkered cloth, empty, nothing on it'+E,72,56),
('bin_open','a green plastic wheelie trash bin lying on its side on the ground, its wide open mouth faces the left side, dark empty inside clearly visible, lid hanging open on the ground, a few garbage scraps, two wheels at the right end'+E,72,56),
('bin_open2','a green garbage can lying horizontally on its side, big round dark open mouth facing left, hollow, side view'+E,72,56)]
a=left()
with ThreadPoolExecutor(4) as p: list(p.map(lambda j:0 if os.path.exists(f'iso/{j[0]}.png') else obj(*j),J))
print(a,left()); o=Image.new('RGB',(1400,620),(150,160,150)); x=y=0
for j in J:
    m=Image.open(f'iso/{j[0]}.png'); m=m.resize((m.width*3,m.height*3),0)
    if x+m.width>1400: x=0;y+=300
    o.paste(m,(x,y),m); x+=m.width+6
o.save('/tmp/h2.png')
