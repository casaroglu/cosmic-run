# 03 "One brush": video hazır, YÜKLENMEDİ (23 Aralık 2026)
Çalışma klasörü `~/cizgi/paintroom-brush`. Sıra: `app.py` (gerçek uygulama, Gelincik Demeti) -> `tex.py` (tuval dokuları) -> `story.py` (A-E, 1080x1920) -> `comp.py` (altyazı, kart, sayfa).
Senaryodan fark: numara 17 yerine 33. 17 bu resimde kırmızı (#e13815) ve sıçrayan boya kan gibi duruyordu; 33 kehribar (#e9961d) ve gerçekten küçük alanları var.
Tablet sahnesi `story.py` F: sol el tableti tutar, sağ elde markasız beyaz kalem, ucu boyanan alanda (kullanıcı isteği, 23 Aralık). Animasyonda boya kalemin ucunu izlemeli. Çanta sahnesinde kalem tabletin üst kenarında takılı. Onaydan sonra: ses, uygulama kaydı, animasyon, post.
Kural (kullanıcı, 23 Aralık): karakter tableti kullanırken ekran karaktere bakar, biz arkasını görürüz; ekranı yalnız omuz üstü/üstten planda gösteririz.

Final: `Paintroom_ad03_one_brush.mp4` (20,0 sn, 1080x1920, 24 fps, -13,7 LUFS). Akış: A 0-2,9 | B -5,9 | C -8,4 | D -10,9 | F (tablet) -14,9 | E -17,4 | kart -20.
Üretim: `voice/lines.py` + `voice/mix.py` -> `rec.py` (kalem yolu, dokunuşlar "Tap" sözlerine bağlı) -> `anim.py -- full 1080x1920 12 0-417` (3 parça paralel; F sahnesi ayrıca maske çizer) -> `post.py`.
Ses: "Now" ve "this" sonundaki fazladan hışırtı `cutdip` ile kesildi. Şlapta müzik susar, tabletle geri gelir.

**Gallery ending (2026-12-23):** the closing card is now 7 s: the ad picture first, then five more finished paintings next to it (`../endcard/endcard.py`). Total length 24.4 s. Story part unchanged.

Gallery pictures now match the topic of the ad (see `../endcard/README.md`).
