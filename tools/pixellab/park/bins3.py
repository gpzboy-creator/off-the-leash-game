from gen import *
E=', one isolated object on an empty transparent background, no ground, no shadow'
J=[('bin_tall','a big tall green plastic wheelie trash bin standing upright, closed lid, two dark wheels at the lower right, bright green'+E,56,72),
('bin_tall2','a big tall green plastic wheelie garbage container standing upright, slightly open lid with a bit of trash, black wheels'+E,56,72),
('small_bin','a small round park litter basket made of dark grey metal slats with a silver rim, a little trash on top, standing upright'+E,32,40),
('small_bin_b','a small round park litter basket made of dark grey metal slats with a silver rim, lying on its side, paper trash spilling out to the left'+E,48,32),
('bag','one full black plastic garbage bag tied at the top with a knot, shiny'+E,32,32),
('bag_b','one torn open black plastic garbage bag lying flat, banana peel, paper and bones spilling out'+E,48,32)]
a=left()
with ThreadPoolExecutor(3) as p: list(p.map(lambda j:0 if os.path.exists(f'iso/{j[0]}.png') else obj(*j),J))
print(a,left()); o=Image.new('RGB',(1300,300),(110,170,90)); x=5
for f in [f'iso/{j[0]}.png' for j in J]+['iso/bin_open.png','out/brown_binin_0.png']:
    m=Image.open(f).convert('RGBA'); m=m.crop(m.getbbox()); print(f,m.size); m=m.resize((m.width*3,m.height*3),0); o.paste(m,(x,290-m.height),m); x+=m.width+8
o.save('/tmp/bs.png')
