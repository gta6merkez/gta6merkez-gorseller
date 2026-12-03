# GTA 6 Merkez üretim araçları

- `lib5.py`: carousel stili (1080x1350). `photo_slide`, `map_slide` (turuncu halka + yer adı etiketi), `split_slide` (oyun vs gerçek), `ab_slide`. Fontlar `fonts/` altında (OFL).
- `ornek_carousel_thrax.py`: tam bir carousel örneği (kapak, oyun vs gerçek, numaralı etiket haritası, kod, konum haritası, adımlar, rakamlar, A/B).
- `ornek_reel_thrax.py`: HD görsellerden 1080x1920, ~20 sn Reels (her sahne 2,6–3,2 sn, hafif zoom, sert kesme, sessiz ses izi). Çıktı: reel.mp4 + cover.jpg.
- Kullanım: `sys.path.insert(0, '<depo>/tools')` ve `from lib5 import *`. Örneklerdeki /home/claude/... yollarını kendi indirdiğin görsellere göre değiştir.
- Görselleri shell'den curl ile rehber sitelerinin orijinal boyutlarından indir (PC Gamer futurecdn orijinali, FinalBoss webp 1920, Console Pulse uploads/). YouTube shell'den bot korumasına takılıyor; çerez kullanma.

## Kesit Reels (oynanış, yayıncı görüntüsü)
- Kaynak: Kick. GTA 6 klipleri: `https://kick.com/api/v2/categories/grand-theft-auto-vi/clips?sort=view&time=day|week` (tarayıcı User-Agent ile curl). Kanal klipleri: `https://kick.com/api/v2/channels/<kanal>/clips?sort=view&time=month`. VOD listesi: `https://kick.com/api/v2/channels/<kanal>/videos`. İndirme: `yt-dlp "https://kick.com/<kanal>/clips/<clip_id>"` (bulutta çalışıyor).
- Türk yayıncılar (Türkçe ses): hype, ssparkon, candystack, jahrein vb. Kategori etiketi yanlış olabilir (hype'ın GTA klipleri "Knight Online" görünüyor) → başlığa ve karelere bak.
- ÖNCE KARELERE BAK: Kick'teki en çok izlenen GTA 6 kliplerinin çoğu çıplaklık/cinsellik içeriyor. Bunlar ve final spoiler'ları ASLA kullanılmaz.
- Kurgu: `ornek_kesit_reel_kick.py` (yüz kamerası üstte, oyun altta, Whisper ile Türkçe kelime kelime altyazı, ilk 2,8 sn konuya özel kanca sorusu (sabit etiket YOK), son 5 sn yorum sorusu, üstte "Görüntü: kick.com/<kanal>" kredisi, -14 LUFS). Dosya 20 MB altında olmalı (jsDelivr sınırı): -b:v 3500k. faster-whisper: `pip install faster-whisper --break-system-packages`; ses dosyasını numpy dizisi olarak ver (av sürümü dosya yolunu kabul etmiyor). Whisper hatalarını düzelt ("Ginti altı" = GTA 6).
- Açıklamada yayıncıya kredi ver. Yayıncı itiraz ederse aynı gün kaldırılır.

## Kalite kuralı (kullanıcı, 3 Aralık 14:47)
- "Bunu biliyor muydun?" / "Şunu yaparsan ne olur?" kalıpları sadece ÖRNEKTİ. Bunları sabit etiket ya da başlık olarak basma; her kanca konuya özel, doğal yazılır.
- Yarım yamalak iş yok: güçlü bir an/konu yoksa o saati boş bırak, zayıf içerik paylaşma.

## X (Twitter) kaynaklı Reels (3 Aralık)
- Kick zayıf kalırsa: kullanıcının Chrome'unda X araması (ör. `GTA 6 NPC filter:videos min_faves:300 since:<tarih>`), tweet linkleri JS ile toplanır; video bulutta `yt-dlp "https://x.com/<kullanıcı>/status/<id>"` ile iner (çalışıyor). TikTok araması CAPTCHA'ya takılıyor (CAPTCHA çözülmez); TikTok tek video linki yt-dlp ile iner.
- Kullanıcının istediği tür: NPC'lerle garip/şaşırtıcı etkileşimler, rastgele olaylar.
- Başka içerik üreticisinin seslendirmesi varsa ses KULLANILMAZ: oyun görüntüsü kırpılır, Türkçe hikâye altyazısı üstte, ses sessiz (ornek_reel_x_altyazili.py). Krediyi orijinal paylaşana ver.
