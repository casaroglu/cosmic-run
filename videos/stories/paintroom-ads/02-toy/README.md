# 02 "Next!" (oyuncağını çizen çocuk): video hazır, YÜKLENMEDİ (22 Aralık 2026)
Final: `Paintroom_ad02_next.mp4` (19,5 sn, 1080x1920, 24 fps, -14,2 LUFS). Çalışma klasörü `~/cizgi/paintroom-toy`.

Akış: 0-3 "Don't... move." (tavşan yana yaslanır) | 3-6,2 "Is that... a potato?" "It's BUNNY!" | 6,2-8,3 "Fade the photo." | 8,3-11,4 "Trace it." |
11,4-13 fotoğraf gizlenir, "See? BUNNY!" | 13-17 resim duvarda, oyuncaklar sırayla zıplar, "Next!" | 17-19,5 kart "Trace the things you love."

Üretim sırası: `photo.py` -> `trace_strokes.py` -> `rec.py` (gerçek uygulama, kare kare) -> `voice/lines.py` + `voice/mix.py` ->
`story.py` (K3 tablet plakası) -> `anim.py -- full 1080x1920 12 0-149,312-409` (2 parça paralel, ~4 sn/kare) -> `post.py` (4 işçi, ~90 sn).
Sesler (Kokoro): Mia `af_bella` tizleştirilmiş (1.24), büyükanne `bf_isabella` (hız .86, ton .94; kullanıcı `gran_test.py` ile üretilen 5 ses arasından 1 numarayı seçti). Müzik: huashu `playful-spark.mp3`.
Mia'nın yüzü (kullanıcı onaylı): sarı saç, iki topuz, mavi göz, yuvarlak yüz; filtrum orta uzunlukta, gülerken üst dudağın ortası burna çıkmaz (`_soft` içinde `lift`).
Not: uygulamada "Print" düğmesi yok, videoda baskı iddiası yok.

**Gallery ending (2026-12-23):** the closing card is now 7 s: the ad picture first, then five more finished paintings next to it (`../endcard/endcard.py`). Total length 24.0 s. Story part unchanged.

Gallery pictures now match the topic of the ad (see `../endcard/README.md`).
