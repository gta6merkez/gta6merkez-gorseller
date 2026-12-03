# GTA 6 Merkez üretim araçları

- `lib5.py`: carousel stili (1080x1350). `photo_slide`, `map_slide` (turuncu halka + yer adı etiketi), `split_slide` (oyun vs gerçek), `ab_slide`. Fontlar `fonts/` altında (OFL).
- `ornek_carousel_thrax.py`: tam bir carousel örneği (kapak, oyun vs gerçek, numaralı etiket haritası, kod, konum haritası, adımlar, rakamlar, A/B).
- `ornek_reel_thrax.py`: HD görsellerden 1080x1920, ~20 sn Reels (her sahne 2,6–3,2 sn, hafif zoom, sert kesme, sessiz ses izi). Çıktı: reel.mp4 + cover.jpg.
- Kullanım: `sys.path.insert(0, '<depo>/tools')` ve `from lib5 import *`. Örneklerdeki /home/claude/... yollarını kendi indirdiğin görsellere göre değiştir.
- Görselleri shell'den curl ile rehber sitelerinin orijinal boyutlarından indir (PC Gamer futurecdn orijinali, FinalBoss webp 1920, Console Pulse uploads/). YouTube shell'den bot korumasına takılıyor; çerez kullanma.
