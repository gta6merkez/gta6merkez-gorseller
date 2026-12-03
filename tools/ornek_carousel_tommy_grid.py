import sys; sys.path.insert(0,'/home/claude/carousel')
from lib5 import *
from PIL import Image, ImageDraw, ImageFilter
I='/home/claude/tommy/img/'; O='/home/claude/post5/12_tommy/'
L=lambda p: Image.open(I+p).convert('RGB')
TAG='GİZEM · NOSTALJİ'
def blur(im,boxes):
    for b in boxes:
        r=im.crop(b).filter(ImageFilter.GaussianBlur(14)); im.paste(r,b[:2])
    return im
# 1 kapak
bike=L('gb_tommy-vercetti-ee-featured-image.jpg'); bike=blur(bike,[(1500,0,1920,110)])
photo_slide(bike,TAG,'VICE CITY 2002 · GERİ DÖNÜŞ',"Jason, Tommy Vercetti'ye dönüşüyor",body="12 trafo, duvarlardaki bir şifre ve 2002'ye açılan portal. Ödül: Tommy'nin gömleği ve motoru.",fx=0.55,fy=0.45,img_h=800,title_size=80).save(O+'s01.jpg',quality=92)
# 2 başlangıç: radyo kulesi
rt=blur(L('gb_radio-tower-location-map.jpg'),[(1560,30,1850,95),(90,240,380,300)])
sc=max(1080/1920,760/1080); off=(1920*sc-1080)*0.5
map_slide(rt,TAG,'Başlangıç: Badger R&D kulesi',['Key Lento\'daki radyo kulesine iç merdivenlerden ve merdivenlerden tırman','Tepedeki odada duvardaki kolu yukarı çek','Yanındaki düğmeye bas: trafo turu başlar'],marks=[(960*sc-off,536*sc,'BADGER R&D KULESİ','right')],fx=0.5).save(O+'s02.jpg',quality=92)
# 3-4 trafo ızgaraları
subs=[('Downtown','L','D'),('Balsero','iF','D'),('Key Lento','Ei','•'),('Penmarch Isle','S','A'),('Crosstown','P','•'),('Port Gellhorn','A','A'),('Hamlet','Ss','A'),('Gloriana Key','iN','A'),('Hamlet','G','•'),('Port Gellhorn (güney)','Me','W'),('Hamlet','B','D'),('North Mariana','Y','W')]
def grid(start,fname,title):
    bg=Image.new('RGB',(W,H),NAVY); topbar(bg,TAG); d=ImageDraw.Draw(bg)
    d.text((64,138),title,font=SER(60),fill=CREAM)
    d.text((64,212),'Sırayla git. Duvardaki harfin yanındaki düğmeye/kola bas.',font=MED(30),fill=FOG)
    tw_,th=466,300; gx=[64,64+tw_+20]; y0=270
    for k in range(6):
        n=start+k; area,let,prs=subs[n-1]
        im=L(f'ps_substation-{n}-1.large.jpg'); cx,cy=955,538; cw,ch=700,450
        t=im.crop((cx-cw//2,cy-ch//2,cx+cw//2,cy+ch//2)).resize((tw_,int(tw_*ch/cw)),Image.LANCZOS)
        x=gx[k%2]; y=y0+(k//2)*(th+20)
        bg.paste(t.crop((0,0,tw_,th-70)),(x,y))
        dd=ImageDraw.Draw(bg)
        mx,my=x+tw_//2,y+(th-70)//2+14
        dd.ellipse((mx-30,my-30,mx+30,my+30),outline=ORANGE,width=7)
        dd.rectangle((x,y+th-70,x+tw_,y+th),fill=ULTRA)
        dd.ellipse((x+10,y+8,x+62,y+60),fill=ORANGE); f=BOLD(32); s=str(n); dd.text((x+36-dd.textlength(s,font=f)/2,y+10),s,font=f,fill=NAVY)
        dd.text((x+16,y+th-62),area,font=BOLD(30),fill=CREAM)
        dd.text((x+16,y+th-28),f'Harf: {let}  ·  Bas: "Press {prs}"',font=MED(24),fill=FOG)
    tracked(d,(872,1266),'KAYDIR →',BOLD(26),ORANGE,3)
    bg.save(O+fname,quality=92)
grid(1,'s03.jpg','Trafolar 1–6')
grid(7,'s04.jpg','Trafolar 7–12')
# 5 şifre
ent=blur(L('gb_radio-tower-entrance-tommy-ee.jpg'),[(1560,0,1920,110),(60,200,440,300)])
s=photo_slide(ent,TAG,'DUVARLARDAKİ HARFLER','Sırayla okuyunca: Vice City şifresi',fy=0.5,img_h=640,title_size=64)
d=ImageDraw.Draw(s); y=830
d.rectangle((64,y,W-64,y+110),fill=ULTRA); d.rectangle((64,y,76,y+110),fill=ORANGE)
d.text((100,y+14),'LIFEISPASSINGMEBY',font=SER(68),fill=CREAM)
for i,ln in enumerate(wrap(d,"Vice City'nin PC'de saati hızlandıran hilesi. Hızlı seyahat ya da karakter değiştirirsen sıra bozulabilir; baştan başla.",MED(30),950)):
    d.text((64,980+i*42),ln,font=MED(30),fill=CREAM)
s.save(O+'s05.jpg',quality=92)
# 6 santral haritası
ps=L('gb_the-power-station-location-and-entry-point.jpg').crop((60,150,1980,1140))
ps=blur(ps,[(1590,0,1920,80),(120,450,380,520)])
sc=max(1080/1920,760/990); off=(1920*sc-1080)*0.5
map_slide(ps,TAG,'Mesaj gelir: "U-235 REACTOR 19-06"',['T.H. Power Station, Hamlet\'in doğusu: oyun saatiyle 19:00–06:00 arası git','East Canal Street tarafından gir, alan korumalı','Reaktör 2\'ye yürü'],marks=[(1005*sc-off,600*sc-150*sc+150*sc-150*sc+ (600-150)*0 ,'T.H. POWER STATION','right')] if False else [((1065-60)*sc-off,(600-150)*sc,'T.H. POWER STATION','right')],fx=0.5,title_size=58).save(O+'s06.jpg',quality=92)
# 7 portal
pt=blur(L('gb_partial-portal-image.jpg'),[(1560,0,1920,110),(60,200,440,300)])
photo_slide(pt,TAG,'REAKTÖR 2','Portalın yanındaki kolu çek',steps=['2002 grafikleriyle Vice City\'ye ışınlanırsın','Jason, Tommy Vercetti olarak Malibu Club\'da uyanır','Üst katta Kent Paul seni bekliyor'],fy=0.5,img_h=700,title_size=70).save(O+'s07.jpg',quality=92)
# 8 ödül
sb=blur(L('gb_tommy-shirt-and-bike.jpg'),[(1560,0,1920,110),(60,200,440,300),(0,380,700,560)])
photo_slide(sb,TAG,'ÖDÜL','Tommy\'nin gömleği ve American Glory',steps=['Mavi Hawaii gömleği: Jason da Lucia da giyebilir','Yıldızlı "American Glory" motoru','Motoru Pay \'n\' Spray\'de kaydettir ya da garaja koy, yoksa kaybolur'],fy=0.55,img_h=700,title_size=66).save(O+'s08.jpg',quality=92)
# 9 A/B
ab_slide(bike,TAG,'Hangi Vice City daha iyi?','2002, efsane Tommy','2026, Jason ve Lucia',fy=0.5,bright=0.85).save(O+'s09.jpg',quality=92)
print('ok')
