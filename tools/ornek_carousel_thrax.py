import sys; sys.path.insert(0,'/home/claude/carousel')
from lib5 import *
from PIL import Image, ImageDraw
I='/home/claude/thrax_dl/img/'; O='/home/claude/post5/15_thrax/'
L=lambda p: Image.open(I+p).convert('RGB')
TAG='BEDAVA · REHBER'
hero=L('pcg_3DrBjzAVG2ardmUJ5SjaQn.jpg')
# 1 kapak
s=photo_slide(hero,TAG,'BUNU BİLİYOR MUYDUN?','En hızlı araba bir garajda bedava',
  body='Gerçeği 5 milyon euroluk Bugatti Divo. Takip cihazı yok, para ödemiyorsun.',fy=0.55,img_h=800,title_size=84)
s.save(O+'s01.jpg',quality=92)
# 2 oyun vs gerçek
old=Image.open('/home/claude/inceleme/3_Thrax_02.jpg').convert('RGB').crop((0,682,1080,1228))
s=split_slide(hero,old,TAG,'GTA 6',"Andrew Node'un Thrax'ı",'GERÇEK','Bugatti Divo · sadece 40 adet',price='~5 milyon €',tfy=0.6,bfy=0.5)
s.save(O+'s02.jpg',quality=92)
# 3 etiket haritası (özel düzen)
tm=L('cp_WAiNK-NoFlusher-Tags-location-map.webp')
tags=[(37.5,9.831),(53.906,18.49),(69.727,31.51),(70.02,43.164),(52.344,33.268),(38.672,48.047),(50.586,49.479),(62.305,52.214),(57.52,65.951),(37.305,66.146),(52.832,70.443),(66.406,70.703),(46.582,80.078),(65.137,80.469),(64.062,90.625)]
x0,x1,y0,y1=300,800,60,1470
crop=tm.crop((x0,y0,x1,y1)); sc=1210/crop.height; cw=int(crop.width*sc)
crop=crop.resize((cw,1210),Image.LANCZOS)
bg=Image.new('RGB',(W,H),NAVY); MX=W-cw; bg.paste(crop,(MX,140))
d=ImageDraw.Draw(bg)
for i,(px,py) in enumerate(tags):
    x=MX+(px/100*1024-x0)*sc; y=140+(py/100*1536-y0)*sc
    d.ellipse((x-19,y-19,x+19,y+19),fill=ORANGE,outline=CREAM,width=3)
    t=str(i+1); fo=BOLD(22); w=d.textlength(t,font=fo); d.text((x-w/2,y-14),t,font=fo,fill=NAVY)
for name,yy in (('WASHINGTON BEACH',(18-4)/100*1536),('OCEAN BEACH',(60)/100*1536)):
    pass
topbar(bg,TAG)
d.rectangle((40,160,248,206),fill=ORANGE); d.ellipse((56,177,68,189),fill=NAVY); tracked(d,(78,168),'HARİTADA',BOLD(25),NAVY,7)
y=260
for ln in ['15 etiket var,','10\'unu tara']:
    d.text((64,y),ln,font=SER(62),fill=CREAM); y+=70
d.rectangle((64,y+14,184,y+22),fill=ORANGE); y+=56
items=['Vice Beach\'te kaldırımdaki mavi "No Flusher" boya izlerini ara','WAiNK aç: "Nearby Scan Detected" çıkınca tara','Washington Beach, Oldby Island ve Ocean Beach\'e yayılmış','10. taramadan sonra No Flusher grubundan mesaj gelir']
for i,t in enumerate(items):
    d.text((64,y-6),str(i+1),font=SER(40),fill=ORANGE)
    for ln in wrap(d,t,MED(30),MX-64-90):
        d.text((112,y),ln,font=MED(30),fill=CREAM); y+=40
    y+=18
d.rectangle((MX-6,140,MX,H),fill=ORANGE)
tracked(d,(64,1266),'KAYDIR →',BOLD(26),ORANGE,3)
bg.save(O+'s03.jpg',quality=92)
# 4 kod
code=L('pcg_8ToTqSpgqBjQjRMnN9BaMn.jpg')
s=photo_slide(code,TAG,'GİZLİ ÜS · NF HQ','Kapı kodu',steps=['Mesajdaki konuma git, kilidin yanındaki notu çevir','İçeride iki mantar panoyu ve laptopu incele','Pano Andrew Node\'un Starfish Island\'daki evini gösterir'],fx=0.5,fy=0.45,img_h=700,title_size=76)
d=ImageDraw.Draw(s)
d.rectangle((560,800,1016,896),fill=ULTRA); d.rectangle((560,800,572,896),fill=ORANGE)
d.text((596,808),'8554013',font=SER(70),fill=CREAM)
s.save(O+'s04.jpg',quality=92)
# 5 Starfish haritası
sm=L('gta-6-thrax-starfish-island-carte-emplacement.webp')
sc2=max(1080/1920,760/1080); off=(1920*sc2-1080)*0.62
mx=940*sc2-off; my=570*sc2
s=map_slide(sm,TAG,'Sabal Circle, Starfish Island',['Waxman Island köprüsünden adaya geç, Sabal Circle\'a dön','Sokağın güneyindeki beyaz villa, sağdaki garaj kapısı','Kapıda 2 bekçi var: görünürsen polis gelir'],marks=[(mx,my,"ANDREW NODE'UN VİLLASI",'left')],fx=0.62,fy=0.5)
s.save(O+'s05.jpg',quality=92)
# 6 glitch yolu
pk=L('fb_gta-6-thrax-pickup-position-garage.webp')
s=photo_slide(pk,TAG,'YOL 2 · 2. BÖLÜMDE ERKEN','Kamyonetle garaja sız',steps=['Sokaktaki beyaz Rosy Palms kamyonetini al','Sağ garaj kapısına iyice yanaştır','Aradaki boşlukta çömel, kapıya doğru it: içeri geçersin'],fy=0.5,img_h=700,title_size=72)
s.save(O+'s06.jpg',quality=92)
# 7 bedava kayıt + rakamlar
reg=L('gta-6-thrax-moses-free-registration.webp')
s=photo_slide(reg,TAG,'ŞUNU YAPARSAN NE OLUR?',"Moses'a götürürsen kayıt BEDAVA",fx=0.62,fy=0.5,img_h=700,title_size=70)
d=ImageDraw.Draw(s); y=1060
for big,t in (('0 $','Moses\'ın ilk bedava kaydını bu arabaya sakla'),('70 bin $','normal kayıt ücreti, Pay \'n\' Spray'),('9,2','hız puanı: oyundaki en hızlı araba')):
    d.text((64,y),big,font=SER(46),fill=ORANGE); x=64+d.textlength(big,font=SER(46))+22
    d.text((x,y+10),t,font=MED(32),fill=CREAM); y+=64
s.save(O+'s07.jpg',quality=92)
# 8 A/B
ex=L('fb_gta-6-thrax-thrax-exit-starfish-island.webp')
s=ab_slide(ex,TAG,'Hangi yolu seçerdin?','Etiketleri tarar, adil alırım','Kamyonet glitch\'iyle hemen',fy=0.45,bright=0.9)
s.save(O+'s08.jpg',quality=92)
print('ok')
