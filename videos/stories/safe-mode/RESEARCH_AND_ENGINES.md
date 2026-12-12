# Araştırma notları ve motor seçimi (2026-12-12)

## Taranan kaynaklar (web, standart arama; çoğu araç-satıcı blogu, rakamlar temkinli)
- YouTube "Shorts Series": Shorts'ları sezon/bölüm olarak gruplar, sırayla oynatır (tubefilter 2026-09-24, mediapost, tvtechnology). Bizim 5 bölümlük yapı için doğrudan uygun.
- Mikrodrama trendi: 60 sn'lik çok bölümlü dramalar (blog.youtube "evolution of web series").
- Tekrar eden karakterli mini seriler iyi gidiyor (MostTechy "Agent Red" örneği, blog.youtube).
- Hook: ilk 1-2 sn ödül vermeli; loop izlenme/tekrar oynatmayı artırır; Mart 2025'ten beri her oynatma/tekrar view sayılıyor (vidIQ, opus.pro, dev.to). "84% üçüncü saniye" gibi rakamlar kaynaksız, kullanılmadı.
- Zack D. Films (~29M abone): ilk kareden aksiyon, düz anlatım, 3D. Analizler ikincil kaynak.
- Murder Drones (GLITCH): YouTube'a özgü animasyon dizisinin pilotla başlayıp seriye dönüştüğü uzun format örneği.
Doğrulanmamış: belirli kanalların bölüm başı izlenme ve süre verisi; kanal sayfaları tek tek açılıp ölçülmedi.

## Motor seçimi (mevcut araçlardan)
- **Görünüm:** beyaz, neredeyse renksiz dünya; sadece deniz/alev/çizim renkli; yüzsüz/silüet insanlar (Fable önerisi). Yüz ve dudak senkronu gerekmiyor.
- **Blender** (kurulu, 5.3) + Antigravity: robotlar, şehir, depo, sahil setleri; EEVEE render. Wrong Show denemesindeki "oyuncak" görünümden kaçınmak için gerçekçi ışık, sis, sığ alan derinliği, minimal palet.
- **Kokoro TTS** (yerel): ses; chipwar `_shorts/gen_voice.py` desenleri (sessiz beat, hız).
- **ffmpeg**: miks, altyazı, loop dikişi.
- Ücretli AI video yok.

Sıradaki adım: EP3 soğuk açılışının (kibrit + dönen drone'lar) 3 sn'lik görsel örneği, onaydan sonra tam üretim.
