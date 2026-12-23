# 01 "His eyes" (Dede tablosu): video bitti (v2: son kartta gözler yeşil kalır, kullanıcı isteği); YÜKLENMEDİ (22 Aralık 2026)
Çalışma klasörü `~/cizgi/paintroom-dede`. `wedding.py` düğün fotoğrafı, `app.py` gerçek uygulama arayüzü (Detay 100, 48 renk, 969 alan;
dedenin gözlerindeki 40 alan boş bırakılır), `story.py` 9:16 sahneler (LITE=1 ENG=EEVEE), `comp.py` ekranı tablete yerleştirir.

0-3 tablet, gözler boş. Tommy: "Grandma... you forgot his eyes." | 3-5 Gran: "I saved them for last." | 5-8 fotoğraf numaralı sayfaya döner |
8-11 yeşiller tek tek dolar | 11-14 "There you are." | 14-18 Tommy: "He looks like me." Gran: "No, dear. You look like him." |
18-20 kart: "Paint the people you miss."

Üretimde: 8-11 arasında gözlere daha yakın; son kartta çizgi ve numaralar gizli; uygulama ekranı gerçek kayıt.

## Üretim sırası (20,0 sn, 1080x1920, 24 fps)
1. `voice/lines.py` (~/.cache/kokoro/venv) → `timeline.json`; `voice/mix.py` → gentle-story piyanosu (huashu, serbest lisans), -14 LUFS
2. `rec.py` → uygulamanın gerçek ekran kareleri (~1 dk). Fotoğraf → numara geçişi iki gerçek ekran arasında kurgudur; boyama hızlandırılmıştır.
3. `LITE=1 ENG=EEVEE blender -b -P anim.py -- full 1080x1920 12 72-441` (~226 kare, 4-5 sn/kare)
4. `post.py cikti.mp4` (`--stills 1,5,12` ile hızlı önizleme)
Dersler: göz kırparken küre küçülür (`eyefix`), yoksa iris kapaktan çıkar; gözyaşı izi ince ve saydam olmalı; tam boy kareyi render başında kontrol et.

**v3 (22 Aralık 2026):** büyükannenin sesi `bf_isabella` oldu (ton .94, titreme yok; kullanıcı seçti, 02 "Next!" ile aynı ses). Konuştuğu 131 kare
yeni sese göre yeniden çizildi (77-121, 287-325, 382-428 → `full_v3`); diğer kareler aynı.

**v4 (22 Aralık 2026):** kullanıcı "There you art" duydu. `bf_isabella` "are" ve "him" sonunda sessizlikten sonra "t" gibi bir patlama ekliyor; `lines.py`
içindeki `notail()` bunu kesiyor. 45 kare yeniden çizildi (`full_v4`). Bu sesle yeni cümle üretince sonlarını kontrol et.

**Gallery ending (2026-12-23):** the closing card is now 7 s: the ad picture first, then five more finished paintings next to it (`../endcard/endcard.py`). Total length 25.0 s. Story part unchanged.

Gallery pictures now match the topic of the ad (see `../endcard/README.md`).
