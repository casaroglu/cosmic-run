# Para kazandıracak kanal: gece raporu (16 Aralık 2026)

Kısa cevap: **Trimline** adında, İngilizce, uzun videolu bir kanal öneriyoruz. Her videoda tek bir gerçek doğa olayı (dev dalga, yanardağ, deprem, güneş fırtınası) gerçek arazi üzerinde, dakika dakika ve gerçek ölçekte yeniden kuruluyor. 60 saniyelik örnek hazır: `ep01-lituya/render/lituya_coldopen_sample_small.mp4`.

Ayrıntılı kanıtlar `RESEARCH.md` dosyasında, Fable'ın tam planı `FABLE_PLAN.md` dosyasında.

## 1. YouTube'da ne izleniyor, para nerede?
- **Para uzun videoda.**
  - Shorts, uzun videonun bin izlenme başına gelirinin yalnızca %3-14'ünü kazandırıyor. Çoğu kanalda Shorts gelirin %2'sinden azı (AIR, 300 kanallık veri).
  - Eğitim ve bilim kategorisinde bin izlenme başına ortanca gelir yaklaşık 10 $; çocuk içeriğinde 0,33 $.
  - Bizim kanallarımızın hepsi Shorts ağırlıklı, para kazandırmamalarının asıl sebebi bu.
- **Küçük kanallar da büyük vuruş yapabiliyor.** Bu yıl 26 bin abonelik bir kanal 10 milyon izlenme aldı; 55-63 bin abonelik kanallar 3-6 milyon izlenmeli videolar çıkardı. Ama kanalın diğer videoları birkaç bin izlenmede kalıyor: iş birkaç büyük vuruşa dayanıyor.
- **En çok arananlar** GTA 6, ASMR, Minecraft, lofi gibi devlerin elinde. Bu aramalarda sıralamaya girmek gerçekçi değil.
- **Para kazanma şartı:** 1.000 abone + 12 ayda 4.000 saat izlenme, ya da 1.000 abone + 90 günde 10 milyon Shorts izlenmesi.
  - Temmuz 2025'ten beri "özgün olmayan içerik" kuralı var. Hikâyesi zayıf fotoğraf slaytları, şablon yapay zekâ videoları ve başkasının metnini okumak para kazanamıyor.

## 2. İnternetten fotoğraf kesip video yapabilir miyiz?
- **Evet, ama sadece telifsiz fotoğrafla:** kamu malı (public domain), CC0, NASA, USGS ya da Library of Congress. Google'dan rastgele alınan ve haber fotoğrafları yasak.
- **Fotoğrafı hareketlendirmek kolay ve ücretsiz.** Bilgisayarda zaten Depth-Anything modeli vardı. Fotoğrafa derinlik verip kamerayı içinde gezdiren bir araç yazdım: `tools/parallax.py`. Thomas Cole ve Bierstadt tablolarında, sonra 1958 USGS fotoğrafında denedim ve temiz sonuç verdi.
- **Tek başına fotoğraf slaytı yetmez.** Hem YouTube'un kuralına takılıyor hem de bu alan yapay zekâ çiftlikleriyle dolu. O yüzden fotoğrafı harita, simülasyon ve 3D araziyle karıştırıyoruz.
- **Karton adamlara gerek yok.** Bu türde karakter animasyonu yerine gerçek arazi, harita ve kodla çizilmiş simülasyon kullanılıyor. Hem daha hızlı hem daha "gerçek" duruyor.

## 3. Neden bu niş? Elenenler ve sebepleri
| Fikir | Sonuç | Kanıt |
|---|---|---|
| "Eskiden hayat nasıldı" (Fable'ın ilk seçimi) | Elendi | "Before It Was Easy" adında zaten 5 kanal var. Yeni videolar 9-400 izlenmede, hepsi yapay zekâ çiftliği |
| Uykuya yönelik tarih belgeselleri | Elendi | Basında eleştiriliyor, büyümesi yavaşladı, 2 saatlik videolar gerekiyor |
| Psikoloji "Every X explained" | Elendi | Aynı türde 2 milyon aboneli kanal yerinde sayıyor. İzlenen "emekli psikolojisi" kanalı sahte terapist kişiliği kullanıyor, YouTube bunu yasaklıyor |
| **Gerçek doğa olayları, dakika dakika** | **Seçildi** | 2 haftalık, 5,1 bin aboneli @WatchHistoricalEvents kanalının Lituya Bay videosu 4 günde 1,1 milyon, Japonya 2011 videosu 1 günde 811 bin izlendi. Bu ay "Megatsunami" 2,2 milyon, "Jupiter Incident" 6,4 milyon |

**Rakip ve farkımız:** O kanal görüntüleri ücretli yapay zekâ videosuyla yapıyor ve YouTube videoya "Yapay zeka" etiketi koymuş. Bizim farkımız:
- gerçek yükseklik verisinden 3D arazi,
- gerçek arşiv fotoğrafları,
- ölçekli simülasyonlar,
- iki kaynakla doğrulanmış bilgi.

Bunu yapay zekâ çiftlikleri kopyalayamaz.

## 4. Örnek video (60 sn, videonun açılışı)
`ep01-lituya/render/lituya_coldopen_sample_small.mp4` (4 MB). Tam kalite sürümü `lituya_coldopen_sample.mp4` (152 MB, gece dosyası; repoda yok).
1. Blender'da gerçek Lituya Bay yükseklik verisinden akşam uçuşu (AWS açık arazi verisi, kıyı çizgisi OpenStreetMap'ten).
2. Gerçek araziden çizilmiş üstten harita, EDRIE teknesi sallanıyor, saat işliyor.
3. USGS 1958 fotoğrafı (D. J. Miller, kamu malı) derinlik efektiyle.
4. Gerçek dikey ölçekli kesit: kaya düşüyor, su yamaca tırmanıyor, sayaç 1.720 ft'e çıkıyor, yanına Empire State Binası geliyor.
5. Dalga cephesi koy boyunca üç tekneye doğru ilerliyor (yeniden canlandırma, konumlar yaklaşık).
6. Arşiv fotoğrafı üstünde "TRIMLINE" kartı.

- **Ses:** Kokoro bm_fable (İngiliz erkek anlatıcı). Whisper ile kontrol ettim, metni hatasız okuyor.
- **Bilgiler:** iki kaynakla doğrulandı (`ep01-lituya/facts.md`). Fable'ın taslağındaki yanlışları düzelttim: düşüş 3.000 değil yaklaşık 2.000 ft, ölen 5 değil 2 kişi, dalga hızı rakamı çıkarıldı.
- **Bilinen eksikler:**
  - Gilbert Inlet kolu haritada eksik (OSM kıyı verisi orada kopuk).
  - Müzik şimdilik basit bir drone; ACE-Step ile gerçek müzik yapılacak.
  - Dalga simülasyonu sade.
  - USGS fotoğrafı sadece 750 piksel, daha büyüğünü bulmak gerek.

## 5. Para yolu (gerçekçi)
- Para kazanmaya geçmek için yaklaşık 150 bin uzun video izlenmesi gerekiyor.
  - Temel senaryo 6-9 ay.
  - Bir video 50 bini geçerse 3-4 ay.
- Bin izlenme başına 4-6 $ bekleyelim: ayda 100 bin izlenme yaklaşık 400-600 $ eder.
- **İzlenecek 3 metrik (7. gün):**
  - Tıklama oranı: %4'ün altındaysa başlık ve kapak değişir.
  - İlk 30 saniyede kalan izleyici (%65) ve ortalama izlenme oranı (%40).
  - Önerilenlerden gelen gösterimlerin artması.
- **Şart (Fable'ın):** bu tek uzun video kanalımız olsun. 30 video çıkmadan yeni kanal açmayalım.

## 6. Senden gerekenler
1. Örneği izle; tarzı ve sesi onayla ya da düzelt.
2. Kanal adı "Trimline" olsun mu? Bu adla belgesel kanalı yok; aynı adı kullanan küçük, alakasız 4 kanal var. Yedek adlar: "Run-Up", "Earth, Minute by Minute".
3. Kanalı sen açmalısın (Google hesabında yeni marka kanalı). Ya da boş bir kanalı yeniden adlandırırız.
4. İlk video Lituya mı olsun? O konu 4 gün önce 1,1 milyon izlendi: talep kanıtlı ama rakip taze. Fable'ın önerisi: 1859 güneş fırtınasıyla başlamak, Lituya'yı 4. sıraya koymak.

## İlk 12 video (Fable)
1. Lituya Bay 1958 (1.720 ft dalga)
2. 1859 güneş fırtınası (telgraf ofisleri yandı)
3. Mount St. Helens 1980
4. New Madrid depremleri (Mississippi tersine aktı; başlık yapay zekâ çiftliklerinde dolu, görselle ayrışmak şart)
5. Krakatoa 1883
6. Japonya 1700 tsunamisi
7. Shoemaker-Levy 9 Jüpiter çarpışması
8. Tonga 2022
9. Nyos Gölü 1986
10. Alaska 1964
11. Missoula selleri
12. 1816 "yazsız yıl"
