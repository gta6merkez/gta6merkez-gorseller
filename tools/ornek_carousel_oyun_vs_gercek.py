import sys; sys.path.insert(0,'tools')
from lib5 import *
from PIL import Image, ImageDraw, ImageFilter
import os
D='/home/claude/joel/dl/'; O='/home/claude/joel/out/'; os.makedirs(O,exist_ok=True)
TAG='OYUN vs GERÇEK'
CRED='Fotoğraf: Joel Franco · @OfficialJoelF'

def halves(n):
    im=Image.open(D+f'{n:02d}.jpg').convert('RGB')
    return im.crop((0,0,1080,670)), im.crop((0,680,1080,1350))

def chip(d,x,y,text,fill,fg):
    fo=BOLD(24); w=tw(d,text,fo,6)
    d.rectangle((x,y,x+w+40,y+44),fill=fill)
    tracked(d,(x+20,y+8),text,fo,fg,6)

def credit(im,y):
    d=ImageDraw.Draw(im)
    fo=MED(22); w=d.textlength(CRED,font=fo)
    x=W-40-w
    ov=Image.new('RGBA',im.size,(0,0,0,0)); od=ImageDraw.Draw(ov)
    od.rectangle((x-16,y-6,W-24,y+32),fill=(16,22,92,190))
    im.paste(Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'))
    d=ImageDraw.Draw(im); d.text((x,y),CRED,font=fo,fill=CREAM)

def fit_size(d,text,maxw,start,minimum=40):
    s=start
    while s>minimum and d.textlength(text,font=SER(s))>maxw: s-=2
    return s

def comp(n,label,title,body,real='GERÇEK · KEY LARGO',gfy=0.5,rfy=0.5):
    g,r=halves(n)
    bg=Image.new('RGB',(W,H),NAVY)
    bg.paste(grade(fit(g,W,500,0.5,gfy)),(0,330))
    bg.paste(grade(fit(r,W,500,0.5,rfy)),(0,840))
    topbar(bg,TAG)
    d=ImageDraw.Draw(bg)
    tracked(d,(64,136),label,BOLD(25),ORANGE,7)
    ts=fit_size(d,title,952,60)
    d.text((64,172),title,font=SER(ts),fill=CREAM)
    for i,ln in enumerate(wrap(d,body,MED(29),952)[:2]):
        d.text((64,250+i*36),ln,font=MED(29),fill=FOG)
    chip(d,24,354,'GTA 6 · KEY LENTO',ULTRA,CREAM)
    chip(d,24,864,real,ORANGE,NAVY)
    credit(bg,1296)
    return bg

slides=[]
# 1 KAPAK
g,r=halves(2)
bg=Image.new('RGB',(W,H),NAVY)
bg.paste(grade(fit(g,W,560,0.5,0.45)),(0,0))
bg.paste(grade(fit(r,W,430,0.5,0.55)),(0,566))
bg=top_shade(bg)
topbar(bg,TAG)
d=ImageDraw.Draw(bg)
chip(d,24,140,'GTA 6 · KEY LENTO',ULTRA,CREAM)
chip(d,24,590,'GERÇEK · KEY LARGO',ORANGE,NAVY)
tracked(d,(64,1028),'KEY LENTO = KEY LARGO',BOLD(26),ORANGE,7)
y=1068
for ln in wrap(d,"Jason'ın kasabası gerçekte var",SER(74),960):
    d.text((64,y),ln,font=SER(74),fill=CREAM); y+=80
y+=12
for ln in wrap(d,"Miami'li Joel Franco oyundaki dükkânları tek tek bulup aynı açıdan çekti.",MED(30),960):
    d.text((64,y),ln,font=MED(30),fill=FOG); y+=40
credit(bg,524)
kaydir(d)
slides.append(bg)

slides.append(comp(6,'ŞEKERCİ',"Key Lento Candy = Key Largo Chocolates",
  "Pembe cephe, üst kattaki teras ve önündeki beyaz sandalyeler aynı yerde."))
slides.append(comp(5,'DENİZ ÜRÜNLERİ',"Shrimp and Save = Captain Craig's",
  "Mavi çatıyı pembeye boyamışlar. Yandaki merdiven ve pencereler birebir."))
slides.append(comp(10,'TERS KÖŞE','Dev ıstakoz balinaya dönmüş',
  "Islamorada'nın ünlü dev ıstakoz heykeli oyunda Wonder Whale adıyla balina oldu.",
  real='GERÇEK · ISLAMORADA'))
slides.append(comp(9,'DALIŞ OKULU','Out of Depth Diving = Horizon Divers',
  "Duvardaki köpek balığı resmi ve önündeki tabela bile kopyalanmış.",gfy=0.4))
slides.append(comp(13,'REKLAM PANOSU','Ron Tufty Mattresses = Don Bailey Flooring',
  "Güney Florida'nın meşhur yer döşemesi reklamı, oyunda 69 dolarlık yatak reklamı oldu.",
  real='GERÇEK · FLORIDA',gfy=0.3))
slides.append(comp(11,'SÖRF DÜKKÂNI','Totally Amped = Otherside',
  "Gemi biçimli bina, yanındaki yeşil ev ve önündeki sörf tahtaları aynı."))
slides.append(comp(8,'MARİNA',"Brian's Marina gerçekte de var",
  "Katlı tekne rafları Key Largo'daki Blackwater Sound marinasından alınmış.",gfy=0.35))
slides.append(comp(7,'İTFAİYE','Key Lento itfaiyesi = Key Largo itfaiyesi',
  "Bayrak direği, kırmızı yangın muslukları ve garaj kapıları aynı sırada."))
slides.append(comp(12,'KULE','Bu beton kule de birebir',
  "Ana yol üzerindeki iletişim kulesi, trafik lambasıyla birlikte aynı açıda.",rfy=0.4))
slides.append(comp(15,'KANO TURU','Eski çelik köprünün altı',
  "Keys'teki tarihi köprü oyunda da paslı ve yarım hâliyle duruyor. Kanoyla altından geçebiliyorsun.",
  real='GERÇEK · FLORIDA KEYS'))

# HARİTA
mp=Image.open('/home/claude/joel/map/poster.webp').convert('RGB')
cx0,cy0,cx1,cy1=220,668,986,1207   # crop: Vice City -> Key Lento
crop=mp.crop((cx0,cy0,cx1,cy1))
mh=760
sc=max(W/crop.width, mh/crop.height)
cw,ch=int(crop.width*sc),int(crop.height*sc)
cr=crop.resize((cw,ch),Image.LANCZOS)
ox=(cw-W)//2; oy=(ch-mh)//2
P=lambda x,y:(int((x-cx0)*sc-ox),int((y-cy0)*sc-oy))
kl=P(610,1152); vc=P(690,780)
s=map_slide(cr,TAG,'Key Lento haritada burada',
  ['Jason\'ın evi ve hikâyenin başı bu kasabada.',
   'Keys zincirinin anakaraya en yakın adası, Vice City\'nin güneyinde.',
   'Gerçekte Key Largo, Miami\'nin yaklaşık 1 saat güneyinde.'],
  marks=[(kl[0],kl[1],'KEY LENTO = KEY LARGO','left',50),(vc[0],vc[1],'VICE CITY = MIAMI','left',40)],
  fx=0.5,fy=0.5,map_h=mh,title_size=62)
slides.append(s)

# A/B
g,_=halves(14)
slides.append(ab_slide(g,TAG,"Gerçek Key Largo'yu gezer misin?",
  'Evet, bilet bile alırım','Oyunda gezmek bana yeter',fy=0.5,bright=0.85))

for i,s in enumerate(slides,1):
    s.save(O+f's{i:02d}.jpg',quality=92)
print(len(slides), kl, vc)
