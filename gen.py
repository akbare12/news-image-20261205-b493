from PIL import Image, ImageDraw, ImageFont
import textwrap, random
W=H=1024
img=Image.new('RGB',(W,H),(244,239,226)); d=ImageDraw.Draw(img)
def F(s,b=False,serif=False):
 p='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf' if serif else ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
 return ImageFont.truetype(p,s)
def wrap(t,x,y,w,f,fill=(20,20,20),lh=None):
 lh=lh or f.size+3; words=t.split(); lines=[]; cur=''
 for wd in words:
  if d.textlength(cur+' '+wd,font=f)<=w: cur=(cur+' '+wd).strip()
  else: lines.append(cur); cur=wd
 if cur: lines.append(cur)
 for i,l in enumerate(lines): d.text((x,y+i*lh),l,font=f,fill=fill)
 return y+len(lines)*lh
def pill(x,y,t,c):
 w=d.textlength(t,font=F(9,True))+10; d.rounded_rectangle([x,y,x+w,y+15],7,fill=c); d.text((x+5,y+2),t,font=F(9,True),fill=(255,255,255)); return x+w+4
def scene(x,y,w,h,kind,seed):
 random.seed(seed); cols=[(27,58,95),(178,34,52),(217,164,65),(45,106,79),(90,60,120),(180,90,40)]
 d.rectangle([x,y,x+w,y+h],fill=cols[seed%len(cols)])
 for i in range(7):
  bx=x+8+i*(w//7); bh=random.randint(h//4,h-18)
  d.rectangle([bx,y+h-bh,bx+w//9,y+h],fill=(240,230,200) if i%2 else (20,30,50))
  for wy in range(y+h-bh+6,y+h-8,12): d.rectangle([bx+3,wy,bx+8,wy+5],fill=(255,210,90))
 d.ellipse([x+w-52,y+10,x+w-18,y+44],fill=(255,205,80))
 d.polygon([(x+10,y+h),(x+w//2,y+18),(x+w-10,y+h)],outline=(255,255,255),width=2)
 d.text((x+8,y+6),kind,font=F(11,True),fill=(255,255,255))
# masthead
d.rectangle([0,0,W,94],fill=(18,32,58))
d.text((16,8),'THE WORLD IN ONE PAGE',font=F(30,True,True),fill=(255,240,200))
d.text((16,48),'Saturday 5 December 2026',font=F(24,True,True),fill=(255,255,255))
d.text((760,14),'NEWS-IMAGE',font=F(16,True),fill=(255,205,80)); d.text((760,38),'30 stories  •  13 pictured',font=F(13),fill=(220,225,235)); d.text((760,60),'Labels: CONFIRMED / REPORTED / CLAIM',font=F(11),fill=(200,210,225))
d.rectangle([0,94,W,116],fill=(178,34,52)); d.text((14,98),'TICKER  Gambia votes  •  Kyiv barrage  •  Fort Hood 1pm CST  •  Fujian tunnel fire  •  Bitcoin below $50k',font=F(13,True),fill=(255,255,255))
kpis=[('1.15M','Gambia voters'),('4','Kyiv/Kaniv killed'),('123','drones'),('26','Fujian deaths'),('5 + ~30','Reko Diq'),('1961','Fort Hood last'),('3rd','night Riyadh')]
for i,(v,l) in enumerate(kpis):
 x=10+i*144; d.rectangle([x,122,x+138,160],fill=(255,252,240),outline=(180,170,140)); d.text((x+8,124),v,font=F(19,True),fill=(178,34,52)); d.text((x+8,146),l,font=F(10),fill=(60,60,60))
heroes=[
 ('1','AFRICA • POLITICS','Gambia votes as Barrow seeks a third term','1.15M voters choose among 7 candidates, voting with marbles in a closely watched poll.','WHY: A third-term bid tests democratic limits.','CONFIRMED','GAMBIA VOTE'),
 ('2','EUROPE • WAR','Russian barrage hits Kyiv and Kaniv overnight','123 drones and 25 cruise missiles were launched; 4 people were killed. Kaniv dam hit is a CLAIM, traffic closed.','WHY: Grid and dam risks widen the war toll.','CONFIRMED','KYIV BARRAGE'),
 ('3','AMERICAS • JUSTICE','Fort Hood firing squad set for 1pm CST','Hasan execution is scheduled, first US military execution since 1961. He killed 13 in 2009. Not yet carried out at press time.','WHY: A historic, contested military penalty.','CONFIRMED','FORT HOOD'),
]
for i,(n,k,t,b,why,st,kind) in enumerate(heroes):
 x=10+i*338; y=166; d.rectangle([x,y,x+330,y+238],fill=(255,255,255),outline=(160,150,120))
 scene(x+6,y+6,318,92,kind,10+i*3)
 d.ellipse([x+8,y+104,x+34,y+130],fill=(178,34,52)); d.text((x+15,y+108),n,font=F(14,True),fill=(255,255,255))
 d.text((x+40,y+106),k,font=F(10,True),fill=(120,90,20)); pill(x+220,y+104,st,(45,106,79) if st=='CONFIRMED' else (200,120,20))
 yy=wrap(t,x+10,y+134,310,F(17,True),lh=20); yy=wrap(b,x+10,yy+2,310,F(11),lh=14); wrap(why,x+10,yy+2,310,F(11,True),(90,50,10),14)
cards=[
 ('4','ASIA • DISASTER','Fujian tunnel truck fire kills 26','CONFIRMED','FUJIAN'),
 ('5','ASIA • SECURITY','Reko Diq mine attack: 5 killed, ~24-30 hostages','REPORTED','REKO DIQ'),
 ('6','MIDDLE EAST • WAR','Houthi missile downed over Riyadh, 3rd night','REPORTED','RIYADH'),
 ('7','MIDDLE EAST • AIR','US F-16 down near Hormuz; pilot rescued by drone boat','CLAIM','HORMUZ'),
 ('8','EUROPE • ENERGY','Ukraine all-day power cuts after grid strikes','CONFIRMED','UKRAINE'),
 ('9','MARKETS • CRYPTO','Bitcoin below $50k, ~$41-45k intraday range','REPORTED','BITCOIN'),
 ('10','MIDDLE EAST • SEA','Tankers hit / on fire off Fujairah near Hormuz','REPORTED','FUJAIRAH'),
 ('11','MIDDLE EAST • DIPLOMACY','Doha Forum opens amid Iran/US stalemate','REPORTED','DOHA'),
 ('12','EUROPE • INCIDENT','Sarov explosion: 5 dead, radiation normal','REPORTED','SAROV'),
 ('13','AMERICAS • POLITICS','Waltz named White House press secretary','REPORTED','WASHINGTON'),
]
for i,(n,k,t,st,kind) in enumerate(cards):
 col=i%5; row=i//5; x=10+col*202; y=412+row*138
 d.rectangle([x,y,x+196,y+130],fill=(255,255,255),outline=(170,160,130)); scene(x+5,y+5,186,52,kind,30+i)
 d.ellipse([x+6,y+62,x+28,y+84],fill=(18,32,58)); d.text((x+11 if len(n)<2 else x+8,y+65),n,font=F(11,True),fill=(255,255,255))
 d.text((x+32,y+64),k,font=F(8,True),fill=(120,90,20)); wrap(t,x+8,y+88,180,F(11,True),lh=13); pill(x+120,y+62,st,(45,106,79) if st=='CONFIRMED' else (200,120,20) if st=='REPORTED' else (150,60,140))
# map + also
d.rectangle([10,692,430,902],fill=(210,225,235),outline=(120,140,160)); d.text((18,698),'WORLD MAP — pins match story numbers',font=F(12,True),fill=(18,32,58))
random.seed(7)
for cx,cy,rx,ry in [(90,770,70,42),(210,755,55,35),(300,790,65,45),(150,835,45,30),(340,845,50,28)]:
 d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=(150,180,140),outline=(90,120,90))
pins=[(70,760,'1'),(250,740,'2'),(55,735,'3'),(330,775,'4'),(300,800,'5'),(265,790,'6'),(280,810,'7'),(240,755,'8'),(285,820,'10'),(255,825,'11')]
for x,y,n in pins:
 d.ellipse([x-10,y-10,x+10,y+10],fill=(178,34,52)); d.text((x-4 if len(n)<2 else x-7,y-6),n,font=F(10,True),fill=(255,255,255))
d.text((18,875),'Pins: 1 Gambia  2 Kyiv  3 Fort Hood  4 Fujian  5 Reko Diq  6 Riyadh  7 Hormuz',font=F(10),fill=(40,50,60))
d.rectangle([440,692,1014,902],fill=(28,28,36)); d.text((452,698),'ALSO TODAY — numbered, with status',font=F(14,True),fill=(255,205,80))
also=[
 '14 Farasan pier hit, limited damage — REPORTED','15 Kaniv dam hit, traffic closed — CLAIM','16 ~950+ secured at Reko Diq — REPORTED','17 Foreigners among hostages — REPORTED','18 Iran vs US cause of F-16 loss — CLAIM','19 Quantum/AI fears weigh Bitcoin — REPORTED','20 Araghchi at Doha, stalemate — REPORTED','21 Hezbollah Qassem protests — REPORTED','22 Artex hackers claim; China denies — CLAIM','23 Gambia marbles, 7 candidates — CONFIRMED','24 25 cruise missiles launched — CONFIRMED','25 Pilot ejected off Oman — CLAIM','26 Sarov radiation normal — REPORTED','27 Grid strikes trigger cuts — CONFIRMED','28 Tanker fires off UAE — REPORTED','29 Riyadh 3rd night — REPORTED','30 Fort Hood: 2009, 13 killed — CONFIRMED',
]
for i,t in enumerate(also):
 col=i//9; row=i%9; wrap(t,452+col*285,722+row*20,275,F(10),fill=(240,240,235),lh=12)
d.rectangle([10,908,1014,958],fill=(255,248,220),outline=(200,170,90))
d.text((18,912),'DATE CHECK: Bolton 6 months, US jobs -6,000 Nov, Tunisia migrants 23 dead = 4 Dec finals, left out of leads.',font=F(12,True),fill=(90,60,10))
d.text((18,934),'Hormuz cause + Kaniv dam = CLAIM. Fort Hood = scheduled 1pm CST, not claimed executed. Bitcoin = reported range.',font=F(12),fill=(90,60,10))
d.rectangle([0,964,W,H],fill=(18,32,58)); d.text((14,972),'Sources: wire / aggregator reports cross-checked 5 Dec 2026  •  CONFIRMED = verified  •  REPORTED = reported  •  CLAIM = disputed',font=F(11),fill=(230,235,245)); d.text((14,992),'One page, 30 numbered stories, 13 pictured. Numbers match map pins and KPI strip.',font=F(11),fill=(190,200,215))
img.save('entry.png'); print('saved')
