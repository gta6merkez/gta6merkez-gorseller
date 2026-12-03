import json,subprocess,re
SRC='clip_01M7Q63117AR7CXQY30VCBYBNH.mp4'
segs=[(18.4,24.2),(33.0,41.0),(69.5,92.6)]
fix={'Ginti':'GTA','ginti':'GTA','Ödüyoruz':'Ölüyoruz','İyi':'İlk','kölen':'ölen','Ödediğimiz':'Öldüğümüz','ödediğimiz':'öldüğümüz','olacağız':'öleceğiz','Olacağız':'Öleceğiz','mutsal':'mutlak'}
data=json.load(open('c0.json'))
words=[]
off=0
for a,b in segs:
    for s in data:
        for (ws,we,w) in s['w']:
            if ws>=a and we<=b+0.2:
                t=w.strip()
                for k,v in fix.items(): t=t.replace(k,v)
                words.append((ws-a+off,we-a+off,t))
    off+=b-a
total=off
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f"{h}:{m:02d}:{s:05.2f}"
# group into chunks of <=3 words
chunks=[];cur=[]
for w in words:
    if cur and (len(cur)>=3 or w[0]-cur[-1][1]>0.6): chunks.append(cur);cur=[]
    cur.append(w)
if cur: chunks.append(cur)
ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: Sub,Space Grotesk,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,7,2,5,60,60,0,1",
"Style: End,Fraunces,80,&H00E2EEF5,&H00FFFFFF,&H005C1610,&H005C1610,0,0,0,0,100,100,0,0,3,24,0,2,60,60,260,1",
"Style: Hook,Fraunces,84,&H00E2EEF5,&H00FFFFFF,&H005C1610,&H005C1610,0,0,0,0,100,100,0,0,3,24,0,8,60,60,690,1",
"Style: Lab,Space Grotesk,40,&H001F7AFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,4,0,1,4,0,8,60,60,615,1",
"Style: Credit,Space Grotesk,34,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,2,0,1,3,0,7,40,40,40,1",
"","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for ch in chunks:
    s=ch[0][0]; e=max(ch[-1][1],s+0.4)
    txt=' '.join(w[2] for w in ch).upper()
    ass.append(f"Dialogue: 0,{ts(s)},{ts(e)},Sub,,0,0,0,,{{\\pos(540,700)}}{txt}")
ass.append(f"Dialogue: 1,{ts(0)},{ts(2.8)},Lab,,0,0,0,,ŞUNU YAPARSAN NE OLUR?")
ass.append(f"Dialogue: 1,{ts(0)},{ts(2.8)},Hook,,0,0,0,,Polisten suya atlayıp\\Nkaçarsan ne olur?")
ass.append(f"Dialogue: 1,{ts(total-5.5)},{ts(total)},End,,0,0,0,,Sen olsan nasıl kaçardın?\\NYorumlara yaz")
ass.append(f"Dialogue: 2,{ts(0)},{ts(total)},Credit,,0,0,0,,● GTA 6 MERKEZ   ·   Görüntü: kick.com/hype")
open('reel1.ass','w').write('\n'.join(ass))
sel='+'.join(f"between(t,{a},{b})" for a,b in segs)
fc=(f"[0:v]select='{sel}',setpts=N/FRAME_RATE/TB,split=2[a][b];"
    f"[a]crop=480:272:0:578,scale=1080:612[cam];"
    f"[b]crop=889:1080:515:0,scale=1080:1312[game];"
    f"[cam][game]vstack=inputs=2,setsar=1,format=yuv420p,subtitles=reel1.ass:fontsdir=/home/claude/fonts[v];"
    f"[0:a]aselect='{sel}',asetpts=N/SR/TB,loudnorm=I=-14:TP=-1.5[au]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SRC,'-filter_complex',fc,'-map','[v]','-map','[au]','-r','30','-c:v','libx264','-preset','veryfast','-b:v','3500k','-maxrate','4500k','-bufsize','9000k','-c:a','aac','-b:a','160k','-movflags','+faststart','reel1.mp4'],check=True)
print(total,len(chunks))
