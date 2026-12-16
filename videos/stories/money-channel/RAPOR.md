# Para kazandıracak kanal: gece raporu (16 Aralık 2026)

Kısa cevap: **Trimline** adında, İngilizce, uzun videolu bir kanal öneriyoruz. Her videoda tek bir gerçek doğa olayı (dev dalga, yanardağ, deprem, güneş fırtınası) gerçek arazi üzerinde, dakika dakika ve gerçek ölçekte yeniden kuruluyor. 60 saniyelik örnek hazır: `ep01-lituya/render/lituya_coldopen_sample_small.mp4`.

Ayrıntılı kanıtlar `RESEARCH.md` dosyasında, Fable'ın tam planı `FABLE_PLAN.md` dosyasında.

## 1. YouTube'da ne izleniyor, para nerede?
- **Para uzun videoda.**
  - Shorts, uzun videonun bin izlenme başına gelirinin yalnızca %3-14'ünü kazandırıyor. Çoğu kanalda Shorts gelirin %2'sinden azı (AIR, 300 kanallık veri).
  - Eğitim ve bilim kategorisinde bin izlenme başına ortanca gelir yaklaşık 10 $; çocuk içeriğinde 0,33 $.
  - Bizim kanallarımızın hepsi Shorts ağırlıklı, para kazandırmamalarının asıl sebebi bu.
- **Küçük kanallar da büyük vuruş yapabiliyor.** 55-63 bin abonelik kanallar bu yıl 3-6 milyon izlenmeli videolar çıkardı. Örnekler: Big Brain Explains psikoloji, Brainosophy, Silence of the Earth uyku belgeseli. Ama aynı kanalların diğer videoları birkaç bin izlenmede kalıyor; iş birkaç büyük vuruşa dayanıyor. (26 bin aboneli bir kanalın 10 milyonluk videosu Hintçe bir kanaldan; ABD geliri için örnek sayılmaz.)
- **En çok izlenen Shorts:** son bir yılda en çok izlenenler çocuklara hayvan bilgileri (232 milyon, 95 milyon) ve "animasyon hikâye" köy/aile videoları (378 milyon, 195 milyon). Hepsi Hint ya da yapay zekâ kanalları. Bir haftalık örnekte en çok izlenen 50 kanalın 42'si Shorts ağırlıklıydı (Tubefilter). Shorts'ta izlenme bol ama para yok.
- **En çok arananlar** GTA 6, ASMR, Minecraft, lofi gibi devlerin elinde. Bu aramalarda sıralamaya girmek gerçekçi değil.
- **Para kazanma şartı:** 1.000 abone + 12 ayda 4.000 saat izlenme, ya da 1.000 abone + 90 günde 10 milyon Shorts izlenmesi.
  - Temmuz 2025'ten beri "özgün olmayan içerik" kuralı var. Hikâyesi zayıf fotoğraf slaytları, şablon yapay zekâ videoları ve başkasının metnini okumak para kazanamıyor.

## 2. İnternetten fotoğraf kesip video yapabilir miyiz?
- **Evet, ama sadece telifsiz fotoğrafla:** kamu malı (public domain), CC0, NASA, USGS ya da Library of Congress. Google'dan rastgele alınan ve haber fotoğrafları yasak.
- **Fotoğrafı hareketlendirmek kolay ve ücretsiz.** Bilgisayarda zaten Depth-Anything modeli vardı. Fotoğrafa derinlik verip kamerayı içinde gezdiren bir araç yazdım: `tools/parallax.py`. Thomas Cole ve Bierstadt tablolarında, sonra 1958 USGS fotoğrafında denedim ve temiz sonuç verdi.
- **Tek başına fotoğraf slaytı yetmez.** Hem YouTube'un kuralına takılıyor hem de bu alan yapay zekâ çiftlikleriyle dolu. O yüzden fotoğrafı harita, simülasyon ve 3D araziyle karıştırıyoruz.
- **Karton adamlara gerek yok.** Bu türde karakter animasyonu yerine gerçek arazi, harita ve kodla çizilmiş simülasyon kullanılıyor. Hem daha hızlı hem daha "gerçek" duruyor.

Yöntemlerin karşılaştırması. "Bitmiş dakika başına emek" kalıplar hazır olduktan sonraki tahminimiz; bir kaynaktan gelmiyor.

| Yöntem | Görünüm | Bitmiş dakika başına emek | Risk |
|---|---|---|---|
| Fotoğraf + yavaş yakınlaşma + yazı | Orta | 0,5-1 saat | Yüksek: "slayt" sayılabilir |
| Fotoğrafa 2.5D derinlik | İyi | 1-2 saat | Fotoğraf telifsizse düşük |
| Kesilmiş fotoğraf kolajı | Çok iyi | 2-3 saat | Düşük-orta |
| Hareketli harita | İyi | 1-2 saat | Düşük |
| İkon/infografik (Remotion) | İyi | 1,5-3 saat | Düşük |
| Çöp adam / beyaz tahta | Orta-iyi | 2-4 saat | Düşük, ama tür doymuş |
| Gerçek araziden 3D uçuş (Blender) | Çok iyi | 1-2 saat (araç artık hazır) | Düşük |
| Kartondan karakter animasyonu (bizimki) | İyi | 4-8 saat | Düşük |
| Metin hikâyesi + oyun görüntüsü | Zayıf | 0,3 saat | Yüksek: "tekrarlı" sayılıyor |

## Hangi skill'imizle hangi video yapılır?
| Skill / araç | En iyi olduğu video | Para potansiyeli |
|---|---|---|
| Yeni: `tools/terrain_fly.py` + `parallax.py` + `scenes.py` | Trimline: gerçek olay belgeseli (uzun) | En yüksek (eğitim/bilim, ABD izleyici) |
| lemo-opuscar (90+ stil: map-explainer, dark-documentary, archive-lighttable, satellite-briefing...) | Belgesel bölümlerine harita ve arşiv görünümü; Trimline'da yardımcı | Yüksek (uzun videoda) |
| anything2explainer / Remotion | Siyah zeminli bilim anlatımı, diyagramlar | Orta-yüksek |
| hs-motion / cizgi (karton karakter + dudak senkronu) | History Sketches insan doğası Shorts, ToastBlox | Düşük (Shorts) |
| story-video (telefon sohbeti hikâyeleri) | Hikâye Shorts | Düşük |
| cizgi-short | Türkçe çizgi Shorts | Düşük |
| onetake | Ürün/uygulama tanıtım klipleri (Cosmic Run vb.) | Kanal değil, tanıtım |

## 3. Neden bu niş? Elenenler ve sebepleri
| Fikir | Sonuç | Kanıt |
|---|---|---|
| "Eskiden hayat nasıldı" (Fable'ın ilk seçimi) | Elendi | "Before It Was Easy" adında zaten 5 kanal var. Yeni videolar 9-400 izlenmede, hepsi yapay zekâ çiftliği |
| Uykuya yönelik tarih belgeselleri | Elendi | Basında eleştiriliyor, büyümesi yavaşladı, 2 saatlik videolar gerekiyor |
| Psikoloji "Every X explained" | Elendi | Aynı türde 2 milyon aboneli kanal yerinde sayıyor. İzlenen "emekli psikolojisi" kanalı sahte terapist kişiliği kullanıyor, YouTube bunu yasaklıyor |
| **Gerçek doğa olayları, dakika dakika** | **Seçildi** | 2 haftalık, 5,1 bin aboneli @WatchHistoricalEvents kanalının Lituya Bay videosu 4 günde 1,1 milyon, Japonya 2011 videosu 1 günde 811 bin izlendi. Bu ay "Megatsunami" 2,2 milyon, "Jupiter Incident" 6,4 milyon |

**Dürüst uyarılar:**
- **Kanıt tek kanala dayanıyor.** Rakip kanalın diğer videoları 282 ile 4,5 bin arası izleniyor; vuruşlar iki uçlu (ya 1 milyon ya 1 bin).
- **Bu alan da çiftliklere açık.** New Madrid depremi başlığında yapay zekâ çiftlikleri 2-118 izlenmede.
- **Rakibin izlenmeleri organik görünüyor:** 142 yorum, 7,6 bin beğeni.
  - Yorumların çoğu yapay zekâ hatalarıyla dalga geçiyor: "herkes Willem Dafoe yüzlü", "adamın 3 eli var".
  - Rakibin hangi aracı kullandığını bilmiyoruz; YouTube yalnızca "Yapay zeka" etiketi göstermiş.

**Farkımız:** sahte insan yüzü yok. Bunların yerine:
- gerçek yükseklik verisinden 3D arazi,
- gerçek arşiv fotoğrafları,
- ölçekli simülasyonlar,
- iki kaynakla doğrulanmış bilgi.

Çiftliklerin bunu kopyalaması zor; ama bu bir tahmin, kanıt değil.

## 4. Örnek video (60 sn, videonun açılışı)
`ep01-lituya/render/lituya_coldopen_sample_small.mp4` (4 MB). Tam kalite sürümü `lituya_coldopen_sample.mp4` (152 MB, gece dosyası; repoda yok).
1. Blender'da gerçek Lituya Bay yükseklik verisinden akşam uçuşu (AWS açık arazi verisi, kıyı çizgisi OpenStreetMap'ten).
2. Gerçek araziden çizilmiş üstten harita, EDRIE teknesi sallanıyor, saat işliyor.
3. USGS 1958 fotoğrafı (D. J. Miller, kamu malı) derinlik efektiyle.
4. Gerçek dikey ölçekli kesit: kaya düşüyor, su yamaca tırmanıyor, sayaç 1.720 ft'e çıkıyor, yanına Empire State Binası geliyor.
5. Dalga cephesi koy boyunca üç tekneye doğru ilerliyor (yeniden canlandırma, konumlar yaklaşık).
6. Arşiv fotoğrafı üstünde "TRIMLINE" kartı.

- **Ses:** Kokoro bm_fable (İngiliz erkek anlatıcı). Whisper ile kontrol ettim, metni hatasız okuyor.
- **Anlatım düzeltmesi:** "en yüksek dalgayla karşılaşmak" cümlesini çıkardım. Tekneleri vuran dalga 15-30 m'ydi; 1.720 ft, yamaca tırmanan su. Bölüm başlığı da buna göre seçilmeli ("1,720-Foot Wave" değil "1,720-Foot Splash" ya da "The Wave That Stripped a Mountain").
- **Ses seviyesi:** -16,5 LUFS (hedef -14, tam bölümde iki geçişli normalize).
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
4. Not: yayında OpenStreetMap (ODbL) ve arazi verisi kaynakları (AWS Terrain Tiles: SRTM/USGS vb.) açıklamada belirtilmeli. Teknelerin gerçek demir yerleri tam bölümden önce kaynaktan doğrulanacak.
5. İlk video Lituya mı olsun? O konu 4 gün önce 1,1 milyon izlendi: talep kanıtlı ama rakip taze. Fable'ın önerisi: 1859 güneş fırtınasıyla başlamak, Lituya'yı 4. sıraya koymak.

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
