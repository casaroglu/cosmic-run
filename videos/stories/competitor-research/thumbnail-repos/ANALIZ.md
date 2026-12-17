# YouTube kapak repoları analizi (2026-12-18)

Kaynak: @simulart'ın X gönderisi (17 Ara 2026), 4 repo paylaşıyor. Repolar `gh api` ile okundu. Hiçbiri kurulmadı ve hiçbirinin kodu çalıştırılmadı.

| Repo | Lisans | Ne yapıyor | Bize maliyeti |
| --- | --- | --- | --- |
| AgriciDaniel/claude-youtube (1.053 yıldız) | MIT | Kanal analizi, SEO, Shorts, izleyici tutma ve kapak brief'i yazan bir skill | Script'leri YouTube API anahtarı istiyor; DataForSEO ve NanoBanana MCP ücretli. Kurallar ücretsiz okunabilir |
| Lovedevandgames/youtube-thumbnail-studio | MIT | Önce brief, sonra prompt, sonra kalite kontrol akışı; 4 küçük Pillow script'i | Görsel üretimi Woso üzerinden (ücretli). SKILL.md'de referans kodu var |
| Samin12/thumbnail-engine | **Lisans yok** | Tek seferde 4 konsept üretip 2×2 ızgara yapıyor | Higgsfield (ücretli) kullanıyor. Kodu alınamaz, yalnızca fikir |
| maciejdzierzek/nano-banana-prompt-generator | MIT | Gemini görsel modelleri için prompt yazma rehberi | Yalnızca metin. Model adları doğrulanmadı |

## Ne aldık

- **Kapak kuralları** (`~/.claude/skills/video-uretimi/SKILL.md` → Kapak):
  - hook 3–5 kelime ve başlığı tekrar etmez;
  - tek odak noktası, en fazla 3 öğe, 2–3 renk;
  - yazı yüzün üstüne gelmez;
  - güçlü bir duygu ve büyük karakter;
  - sağ alttaki süre etiketi alanı boş;
  - Gemini prompt'u için HEX renk, yüzdeyle yerleşim ve görsel düzenletme yöntemi;
  - uzun videolarda A/B testi ("Test ve karşılaştır", tek değişken).
- **Araç:** `videos/tools/thumb_check.py`. Kendi kodumuz, yalnızca Pillow. Fikir studio reposunun `check.py` dosyasından:
  - telefondaki küçük boyutlarda önizleme;
  - UI bölgeleri;
  - 1280×720 ve 2 MB sınırı;
  - A/B varyantlarını yan yana gösterme.
- **İzleyici tutma ve başlık** (SKILL.md → Senaryo, Yükleme):
  - Shorts'ta 2–3 saniyede bir görsel değişim;
  - uzun videoda ilk 30 saniyenin yapısı (0–5 / 5–15 / 15–30 sn) ve ~30 saniyede bir yeni öğe;
  - başlığın özü ilk 40–50 karakterde, en az 3 bölüm (chapters);
  - 48 saat sonra ölçüm: kaydırma oranı %75 iyi, %60'ın altında açılış değişir; uzun videoda 30. saniyede %70 iyi.

## Almadığımız ya da kuşkulu olanlar

- Ücretli motorlar: Woso, Higgsfield, NanoBanana MCP, Scrape Creators, DataForSEO, Gemini API'nin görsel modelleri. Bizde Gemini'nin web uygulaması kullanılmaya devam ediyor.
- Kaynaksız iddialar:
  - "Yapay zekâ seslendirmesi izleyici tutmayı %70 düşürür";
  - "%68 daha fazla izleyici sonuna kadar izliyor";
  - "%380 CTA dönüşümü";
  - "30–45 saniye ölü bölgedir" (repo kendi içinde de çelişiyor).
- Başlık uzunluğu çelişkili: aynı dosya hem "mobilde 40–50 karakterde kesilir" hem "70–100 karakter daha iyi" diyor. Biz kısa başlıkta kaldık.
- Yüz kuralının verisi (vidIQ, 500 video: %69'unda yüz var) gerçek insan yüzlerinden geliyor. Bizdeki çizgi karakter ifadeleri için ölçülmüş değil.
