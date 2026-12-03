import sys,subprocess,os; sys.path.insert(0,'/home/claude/carousel')
from lib5 import *
from PIL import Image, ImageDraw, ImageFilter
I='/home/claude/thrax_dl/img/'; O='/home/claude/reel_thrax/'
RW,RH=1080,1920
L=lambda p: Image.open(p).convert('RGB')
def base(src,mode='cover',fx=0.5,fy=0.5,bright=1.0):
    if mode=='cover':
        return grade(fit(src,RW,RH,fx,fy),bright)
    bg=fit(src,RW,RH).filter(ImageFilter.GaussianBlur(40)); bg=ImageEnhance.Brightness(bg).enhance(0.45)
    s=min(RW/src.width,1500/src.height); im=src.resize((int(src.width*s),int(src.height*s)),Image.LANCZOS)
    bg.paste(grade(im,bright),((RW-im.width)//2,(RH-im.height)//2)); return bg
def shade(im,top=420,bot=700):
    m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    for y in range(top): d.line([(0,y),(RW,y)],fill=int(190*(1-y/top)))
    for y in range(RH-bot,RH): d.line([(0,y),(RW,y)],fill=int(230*((y-(RH-bot))/bot)**1.1))
    return Image.composite(Image.new('RGB',im.size,(6,8,30)),im,m)
def card(im,label,big,small=None,pos='bottom',size=104):
    im=shade(im); d=ImageDraw.Draw(im)
    d.ellipse((64,116,80,132),fill=ORANGE); tracked(d,(94,110),'GTA 6 MERKEZ',BOLD(28),CREAM,7)
    lines=wrap(d,big,SER(size),950)
    h=60+len(lines)*int(size*1.08)+(90 if small else 0)
    y=RH-260-h if pos=='bottom' else 300
    if label: tracked(d,(64,y),label,BOLD(32),ORANGE,7); y+=60
    for ln in lines: d.text((64,y),ln,font=SER(size),fill=CREAM); y+=int(size*1.08)
    if small:
        y+=16
        for ln in wrap(d,small,MED(42),950): d.text((64,y),ln,font=MED(42),fill=CREAM); y+=56
    return im
shots=[]
hero=L(I+'pcg_3DrBjzAVG2ardmUJ5SjaQn.jpg')
shots.append(card(base(hero,fx=0.62,fy=0.5),'BUNU BİLİYOR MUYDUN?','GTA 6\'nın en hızlı arabası BEDAVA'))
divo=L('/home/claude/inceleme/3_Thrax_02.jpg').crop((0,682,1080,1228))
shots.append(card(base(divo,'contain'),'GERÇEK HAYATTA','Bugatti Divo: 5 milyon euro','Dünyada sadece 40 tane var.'))
tagslide=L('/home/claude/post5/15_thrax/s03.jpg').crop((658,140,1080,1350))
shots.append(card(base(tagslide,'contain'),'ADIM 1','Vice Beach\'te 10 etiketi tara','Kaldırımdaki mavi "No Flusher" izleri. WAiNK ile.',size=88))
code=L(I+'pcg_8ToTqSpgqBjQjRMnN9BaMn.jpg')
shots.append(card(base(code,fx=0.5,fy=0.4),'ADIM 2','Gizli üssün kodu: 8554013',size=96))
mp=L('/home/claude/post5/15_thrax/s05.jpg').crop((0,140,1080,900))
shots.append(card(base(mp,'contain'),'ADIM 3','Starfish Island, Sabal Circle','Villanın garajında seni bekliyor.',size=92))
ex=L(I+'fb_gta-6-thrax-thrax-exit-starfish-island.webp')
shots.append(card(base(ex,fx=0.55),'SONUÇ','Moses\'ta kayıt BEDAVA','Normalde 70 bin $. Hız: 9,2. Kaydet, lazım olacak 📌'.replace(' 📌',''),size=96))
shots.append(card(base(hero,fx=0.3,fy=0.5,bright=0.7),'SENİN CEVABIN','Etiket mi, glitch mi?','Hangi yolu seçerdin? Yorumlara yaz.',size=100))
dur=[2.8,2.6,3.2,2.6,2.8,3.0,2.6]
parts=[]
for i,(s,t) in enumerate(zip(shots,dur)):
    p=O+f'f{i}.png'; s.save(p); out=O+f'p{i}.mp4'; n=int(t*30)
    z='1+0.06*on/%d'%n if i%2==0 else '1.06-0.06*on/%d'%n
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',p,'-vf',f"scale=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,format=yuv420p",'-t',str(t),'-c:v','libx264','-preset','veryfast','-crf','18',out],check=True)
    parts.append(out)
open(O+'list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',O+'list.txt','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','18','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',O+'reel.mp4'],check=True)
shots[0].save(O+'cover.jpg',quality=92)
print('ok')
