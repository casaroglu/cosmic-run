# Wrong Show (çalışma adı) — crossover parodi kanalı

Karar (2026-12-08): History Sketches teması bırakıldı. Yeni kanal: ünlü dizi/film karakterleri absürt crossover'larda. İngilizce, Shorts + uzun video, hedef YPP.

## Ad önerileri (Fable)
Wrong Show (seçim, @WrongShowHQ) · Crossed Wires · Cast Away Wrong · Wrong Door Studio · Offscript
Handle uygunluğu kontrol edilmedi.

## İlk 10 Short
1. PİLOT: Kimya öğretmeni (sarı tulum, maske) x kağıt şirketi ofisi: "yeni satış temsilcisi", takım ruhu toplantısı
2. Baltimore dedektifi x çöl karavanı: "yemek programı çekiyoruz"
3. Kuzeyli kürklü kılıççı x ofis İK: kılıçla işe gelmek
4. Kasketli Birmingham çetesi x yeşil eşofmanlı oyun: kuralları pazarlıkla değiştirmek
5. New Jersey mafya babası x Hawkins bodrumu: terapiste "canavar" anlatıyor
6. Medya imparatoru x demir taht: tahtı çocuklarına bırakmıyor
7. Ejderha kraliçesi x ofis otoparkı: ejderhaya park yeri yok
8. Pembe tulumlu maskeli görevli x mafya restoranı: hesabı kim ödeyecek oyunu
9. Baltimore köşe çocukları x kasketli çete: aynı köşe, aksanlar
10. Kimya öğretmeni x medya ailesi yönetim kurulu: "ürün kalitesi %99"

## Uzun format (8-12 dk)
"The Wrong Show Office": hepsi aynı ofiste, mockumentary, tek hikâye. Rig/set tekrar, diyalog ve çekimler yeni. Short derlemesi YOK (reused content).

## Para kazanma kuralları
- Yüz stilize, oyuncuya benzemez; tanınma kostüm/aksesuar/siluet/mekândan. Her modelde oyuncu fotoğrafıyla benzerlik kontrolü.
- Diyalog ve kapakta karakter/dizi adı yok, lakap var. Dizi adı yalnızca açıklamada "unofficial fan parody of…, not affiliated".
- Logo, jenerik fontu, tema müziği, ünlü replik, oyuncu ses taklidi yok. Kokoro hazır sesleri.
- Uyuşturucu üretimi/grafik şiddet gösterilmez; ilk 30 sn küfür yok. "Not made for kids".
- Günde en fazla 1 yükleme; her bölüm gözle görülür farklı.
- Claim gelirse itiraz etme, bölümü kaldır.
- Kalan risk: karakterlerin kendisi telifli; sonuç hak sahiplerinin toleransına bağlı. Pilotu yayınla, 2-3 hafta tepkiyi izle, sonra 10 bölüme yatırım.

## İş bölümü
- Claude: senaryo, karakter/set spesifikasyonu, Kokoro ses, zamanlama JSON, kurgu, altyazı, miks, Gemini kapak, yükleme.
- Antigravity: Blender rig + setler (`assets/characters/`, `assets/sets/`), JSON'a göre animasyon/kamera, render (1080x1920, 30 fps, `ep01_s03.mp4`).
- Akış: spec + ses + JSON → Antigravity tek kare önizleme → benzerlik kontrolü + kullanıcı onayı → tam render.
