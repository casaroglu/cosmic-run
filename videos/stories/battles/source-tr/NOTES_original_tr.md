# Savaş videoları serisi

Gerçek tarihî savaşları kuşbakışı 3B haritada anlatan dikey (1080x1920, 30 fps) Türkçe videolar. Görüntü ve ses tamamen kodla üretilir.

## Durum
- 01 Towton 1461: bitti (80 sn). Kullanıcı videoyu aldı, henüz düzeltme istemedi.
- 02 Konstantinopolis 1453: sırada, başlanmadı.
- Açık soru: 1453 yalnız yazılı mı olacak, kullanıcı mı seslendirecek? Seslendirecekse önce metin yazılır, kayıt gelir, sahneler sese göre zamanlanır.

## Kararlar
- Game of Thrones sahneleri, karakterleri ve diyarları kullanılmıyor (telifli). Seri gerçek tarihe ya da özgün evrene dayanır.
- Tasarım özgün: Grenze başlık, Alegreya Sans metin, koyu lacivert zemin, altın tarih satırı, iki tarafın rengi.
- Tahminî sayılar ve tek kaynağa dayanan olaylar ekranda belirtilir. Tarih bilgisi kaynaktan doğrulanmadan yazılmaz.

## 1453 taslağı
Gemilerin karadan Haliç'e indirilmesi, büyük topun surları dövmesi, 29 Mayıs son hücum. Aynı görsel dil; kar yerine bahar ışığı, deniz ve surlar. Tarihî ayrıntılar henüz araştırılmadı.

## Dosyalar (01-towton)
- `eng.c`: arazi, asker, ok ve kar çizimi, savaş simülasyonu
- `worlds.py`: üç harita (İngiltere, Yorkshire, savaş alanı); kıyı verisi Natural Earth (world-atlas)
- `film.py`: kamera, yazılar, etiketler, sahneler (A, B, C)
- `snd.py`: müzik ve efektler (zamanlar film.py ile eşleşmeli)
- `build.sh`: hepsini üretir; `build.sh prep` yalnız derler ve haritaları hazırlar

## Kurulum
`brew install cairo ffmpeg`, `pip install numpy scipy opencv-python cairocffi`, `fonts/` içindeki yazı tiplerini kur.
Tek kare denemesi: `python3 film.py still C:16`. Tam render'dan önce kareleri kontrol et.
Kod Linux'ta çalıştırıldı, macOS'ta denenmedi.

## Towton kaynakları
- https://cdn.nationalarchives.gov.uk/documents/towton.pdf (asker sayıları, hava, kayıplar)
- https://en.wikipedia.org/wiki/Battle_of_Towton (Ferrybridge, arazi, oklar, Norfolk)
- https://www.battlefieldstrust.com/resource-centre/battlepageview.asp?pageid=794 (Castleford manevrası yalnız Hall'da)
