import subprocess
def ts(x):
    return f"0:{int(x//60):02d}:{x%60:05.2f}"
caps=[(0,4.5,"Bu kazayı görürsen sakın geçip gitme"),(4.5,12,"İçerdeki adamı yanan arabadan çıkar"),(12,22,"Hayatını kurtardığın için teşekkür ediyor…"),(22,30.3,"…ama ona çarpan arabanın Sahara şirketine ait olduğunu fark ediyor"),(30.3,41.6,"Dava parası için yanan arabasına GERİ biniyor"),(41.6,50.8,"Öncekinden on kat beter halde çıkıyor"),(50.8,60.3,"Senden tanıklık istiyor, karşılığında paydan pay"),(60.3,67.1,"Şantaj seçeneği çıkıyor: sen olmazsan dava da yok"),(67.1,80.5,"Jason paranın YARISINI istiyor"),(80.5,88.7,"Birkaç gün sonra telefona 20.000 $ düşüyor")]
ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: Cap,Fraunces,74,&H00E2EEF5,&H00FFFFFF,&H005C1610,&H005C1610,0,0,0,0,100,100,0,0,1,0,0,8,70,70,110,1",
"Style: Credit,Space Grotesk,32,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,2,0,1,0,0,7,60,60,40,1",
"Style: End,Fraunces,66,&H00E2EEF5,&H00FFFFFF,&H001F7AFF,&H001F7AFF,0,0,0,0,100,100,0,0,3,22,0,2,60,60,120,1",
"","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for a,b,t in caps: ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{t}")
ass.append(f"Dialogue: 1,{ts(0)},{ts(88.7)},Credit,,0,0,0,,● GTA 6 MERKEZ   ·   Görüntü: @akawingaz (X)")
ass.append(f"Dialogue: 1,{ts(80.5)},{ts(88.7)},End,,0,0,0,,Sen olsan kabul mü edersin,\\Nşantaj mı yaparsın?")
open('ak.ass','w').write('\n'.join(ass))
fc=("[0:v]crop=720:840:0:250,scale=1080:1260,setsar=1[g];"
    "color=c=0x10165C:s=1080x1920:r=30[bg];"
    "[bg][g]overlay=0:400:shortest=1,format=yuv420p,subtitles=ak.ass:fontsdir=/home/claude/fonts[v]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','ak.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-filter_complex',fc,'-map','[v]','-map','1:a','-shortest','-r','30','-c:v','libx264','-preset','veryfast','-b:v','1550k','-maxrate','1900k','-bufsize','3800k','-c:a','aac','-b:a','96k','-movflags','+faststart','reel_ak.mp4'],check=True)
