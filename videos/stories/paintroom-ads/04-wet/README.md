# Paintroom reklam 04 "It's wet!": BİTTİ, yüklenmedi (23 Aralık 2026)
Video: `Paintroom_ad04_its_wet.mp4` (21,5 sn, 1080x1920, 24 fps, -14,2 LUFS). Çalışma klasörü `~/cizgi/paintroom-wet`. Akış: Tommy bağırır 0-2,1 | peçeteyle siler -4 | "It's... dry?" -5,6 | kova + koltukta ıslak sünger -8,6 | "Whoa." -10 | uygulama -13 | oturur, sıçrama, "Now THAT is wet." -17 | kart "Watercolor. Nothing to mop up."
- Senaryo farkı: ıslak peçete yerine **ıslak sünger**. Peçete kuru kalıyor (Fable önerisi); Tommy süngeri koltuğa bırakır, Büyükanne üstüne oturur.
- Ekran gerçek uygulama: `cocuk-balina` sayfası, sulu boya aracı. "Sızıntı" izleri gerçek fırça darbeleridir. Boya ıslakken koyu, kuruyunca açılır; kendiliğinden az yayılır, hareketi darbelerle ver.
- Tablet ekranı hep Tommy'ye bakar; ekran yalnız üstten karelerde görünür. Maskede turkuaz kol için `g - max(r,b)` kullan.
- `story.py`, `~/cizgi/paintroom-brush/story.py` dosyasını yükler.
- Üretim sırası: `voice/lines.py` > `rec.py` (sanal saatle kare kare uygulama kaydı, sulu boya gerçek hızda) > `anim.py` (3 paralel parça) > `voice/mix.py` > `post.py`.
- Dersler: tablet ışığı `UL` çeneyi beyazlatıyor, enerji A=9, E=5. Sulu boyada büyük fırça (250-270) kullan, yoksa darbe aralarında beyaz kalıyor. Bir render parçasını durdurursan bütün kare aralığını yeniden ver.
- v2 (23 Aralık 2026, kullanıcı düzeltmesi): kollar gövdeye bağlı değildi, eller kovanın içinden geçiyordu. `arms.py` her karede omuz-dirsek-bilek kolu kurar (`hand_arm` serbest el, `tab_arm` tabletteki el). Yeni reklamlarda da bunu kullan.
- v3 (23 Aralık 2026, kullanıcı isteği): kapanış kartı 2,5 yerine 4,5 sn. Sonraki reklamlarda da kart ~4,5 sn kalsın.

**Gallery ending (2026-12-23):** the closing card is now 7 s: the ad picture first, then five more finished paintings next to it (`../endcard/endcard.py`). Total length 24.0 s. Story part unchanged.
