# FABLE_IDEAS v3: ten "wait, WHAT?" channel formats (2026-12-16)

**Türkçe özet:** Trimline "belgesel gibi güvenli" kaldı. Burada 10 yeni kanal formatı var; her birinin imzası, yalnızca kod ya da gerçek veriyle hesaplanabilen bir görsel. Seçimim **Stand Here**: başka dünyalardaki gerçek yerler, gerçek uzay aracı verisinden, gerçek ölçekte ve gerçek zamanlı yerçekimiyle. Bu gecelik 60 saniyelik örnek: Güneş Sistemi'nin en yüksek uçurumundan (Miranda, Verona Rupes) atlarsan, uçurum gerçekten 20 km ise, yaklaşık 12 dakika düşersin (yükseklik 5-20 km arasında tartışmalı, önce doğrulanacak), ve köşedeki saat videonun sonuna kadar gerçek zamanlı işler. Bu örnek saat numarasını kanıtlar; gerçek arazi verisi hattını değil (Miranda için öyle bir veri yok), onun kanıtı ikinci örnek olur: Mars, Valles Marineris. İkinci: Other Skies, üçüncü: Freefall. Hiçbir başlığın doygunluğu taranmadı; sorgular her fikrin altında.

**Labels.** `[R-x]` = RESEARCH.md section. `[MEM]` = my memory, unchecked. `[VERIFY]` = two-source check before it is voiced or a dataset is used commercially. I did not browse. I know the §F hits only by title and view count, not their formats.

**What changed from Trimline.** Trimline explained an event. These formats open on a computed picture that looks wrong and is right. Rule for all ten: the first 10 seconds show the result, the next 20 minutes earn it. Target length 20-25 min `[R-F]`. Where a picture is illustrative and not computed, the screen says so.

---

## 1. Stand Here
**Promise:** real places on other worlds, at true scale, in real-time gravity, built from spacecraft elevation data where it exists.
- **Jaw-drop:** "Step off this cliff and you fall for twelve minutes. The clock in the corner is real." The physics is one line (t = √(2h/g)), so the absurd number is checkable on screen.
- **Device:** the signature is a real-time clock event that runs through the whole video (a fall, a sunset, a dropped hammer) with computed gravity and a computed sky. Under it, Blender terrain from real planetary elevation models where they exist, modelled and labelled where they do not. `tools/terrain_fly.py` does the terrain part for Earth today; black sky, planet disc and figure are new work. Data: Mars MOLA/HRSC, Moon LOLA, Pluto and Charon (New Horizons), Vesta/Ceres (Dawn), all NASA/USGS Astrogeology `[VERIFY licences and download sizes]`. Sky is computed: correct angular size of the Sun and parent planet.
- **Titles:** The 12-Minute Fall: The Tallest Cliff in the Solar System · Standing on Olympus Mons: Why You Can't See the Mountain You're On · Noon on Pluto Is Darker Than You Think (and Brighter) · The Canyon That Would Cross the United States · One Day on Venus, Minute by Minute
- **Queries:** `verona rupes 12 minute fall` · `what would it be like to stand on mars real data` · `tallest cliff in the solar system` · `olympus mons true scale`
- **Risk:** small moons have poor data (Miranda is one Voyager 2 flyby; cliff height is quoted 5-20 km `[VERIFY]`), so some terrain is modelled and must be labelled. The 12-minute fall is, I believe, an already-circulated NASA factoid `[MEM]`: good as a source, not new as a fact; what would be new is running it in real time. Verona Rupes is a fault scarp and may be sloped, not sheer `[VERIFY]`; if so the free fall is an idealisation and the screen says so. "What it's like on planet X" is a crowded title family; the real-time clock and real DEMs are the difference, and that is a guess until checked.

## 2. Other Skies
**Promise:** the sky you would actually see, computed from real star catalogues and real brightness.
- **Jaw-drop:** "The Andromeda galaxy is already six full Moons wide in your sky `[VERIFY]`. You just can't see it. Here is what tonight looks like if you could."
- **Device:** a physically computed sky dome (positions and magnitudes from Hipparcos / Yale Bright Star `[VERIFY licence]`; avoid CC-BY-SA catalogues) over a plain horizon silhouette, with an exposure slider on screen: "your eye" to "true". numpy + three.js.
- **Titles:** If Betelgeuse Exploded Tonight: What You'd See, Hour by Hour · The Night Sky in 4 Billion Years · The Sky From a Planet at the Centre of the Galaxy · What the Sun Looks Like From Every World · If Saturn Were as Close as the Moon
- **Queries:** `if betelgeuse exploded what would we see` · `andromeda true size in sky` · `night sky from other planets` · `if planets were as close as the moon`
- **Risk:** "planets at Moon distance" went viral years ago `[MEM]`; single ideas here are known, the channel is not. Mostly dark frames: thumbnails must carry it.

## 3. Freefall
**Promise:** one unbroken descent, every kilometre, with the real numbers on the gauge.
- **Jaw-drop:** no cuts. A depth/pressure/temperature gauge runs from the first second: "At this line, the pressure crushes a submarine. We are 2% of the way down."
- **Device:** a single continuous camera fall on a logarithmic ruler, gauges driven by published profiles (ocean CTD casts, GEBCO depth, the Galileo probe at Jupiter) `[VERIFY]`. Honest limit: the Galileo probe returned data only to roughly 20 bar, about 150 km down `[MEM, VERIFY]`, and no probe has ever entered Saturn `[MEM]`. So for the gas giants the gauge reads "measured" to that line and "modelled" below it, and changes colour when it crosses. Ocean descents are measured all the way. Cloud and water looks are illustrative shaders. Remotion/three.js.
- **Titles:** Falling Into Saturn: What Happens at Every Kilometre · The Mariana Trench at True Scale, No Cuts · Falling Into the Sun (You Never Arrive) · Drilling to the Centre of the Earth: Where We Actually Stopped · The Deepest Dive a Whale Ever Made
- **Queries:** `what if you fell into saturn` · `falling into jupiter` · `mariana trench to scale` · `how deep is the ocean animation`
- **Risk:** "what if you fell into X" is heavily served by large channels `[MEM]`. Matches the Saturn 6.2M and whale 5.5M hits `[R-A, R-F]` but that also means competition. Could live as a series inside #1.

## 4. Sea Level Zero
**Promise:** drain or raise the sea on the real seafloor and watch the map you know disappear.
- **Jaw-drop:** "Lower the sea 120 metres `[VERIFY]` and Britain is not an island. People lived here."
- **Device:** water plane moving over real bathymetry + terrain (GEBCO `[VERIFY terms]`) in Blender, with a level counter. Pure reuse of `terrain_fly.py`.
- **Titles:** Draining the Mediterranean: It Happened Before · What's Actually at the Bottom of the Great Lakes · The Country Under the North Sea · Earth at the Ice Age Low Tide · The Mountain Range No One Has Ever Seen
- **Queries:** `drain the oceans` · `doggerland documentary` · `messinian salinity crisis` · `ice age coastline map animation`
- **Risk:** NASA's own "draining the oceans" clip is famous `[MEM]`; closest to Trimline in feel, so the least "new" to the owner.

## 5. Perturbed
**Promise:** we change one thing in the solar system and run the real equations forward.
- **Jaw-drop:** "We deleted Jupiter and ran ten million years. This is the run. Nothing was animated by hand."
- **Device:** honest n-body integration (REBOUND, open source `[VERIFY licence]`, starting positions from JPL Horizons) drawn as trails with a year counter. Runs on an M1.
- **Titles:** We Deleted Jupiter and Ran the Solar System for 10 Million Years · In 1 of 100 Futures, Mercury Leaves `[VERIFY: Laskar & Gastineau 2009]` · The Star That Passed Through Our Solar System 70,000 Years Ago `[VERIFY]` · What If Earth Had Two Moons? We Ran It · Where the Moon Is Going
- **Queries:** `what if jupiter disappeared simulation` · `solar system n-body simulation` · `scholz star` · `2011 jupiter incident` (find out what that 6.4M video is)
- **Risk:** the honest answer is often "almost nothing happens"; that must become the twist, not be faked. Dots and lines are less cinematic. Hardest for farms to copy.

## 6. Every Single One
**Promise:** one dot is one real thing, and we show all of them.
- **Jaw-drop:** "Each dot is a real earthquake. Nobody drew the plates. Watch them draw themselves."
- **Device:** particle renderer (numpy) fed by whole public catalogues: USGS earthquakes, NASA meteorite landings, satellites (CelesTrak), exoplanets (NASA archive) `[VERIFY terms]`.
- **Titles:** Every Earthquake Since 1900, in 20 Minutes · Every Object Orbiting Earth Right Now · Every Meteorite Ever Found, and Where the Rest Went · Every Planet We've Found · All 117 Billion Humans `[VERIFY]`
- **Queries:** `every earthquake animation` · `every satellite orbiting earth visualization` · `every nuclear explosion map`
- **Risk:** reads as data-viz; narrative has to be written in. Awe is quieter. Closest to "templated" under the inauthentic rule `[R-B]` if scripts get lazy.

## 7. The Longest Second
**Promise:** twenty minutes on one second.
- **Jaw-drop:** "This video is 22 minutes long and covers 0.03 seconds."
- **Device:** a time ruler that keeps stretching (seconds → micro → nano) with a magnifier. Real US government high-speed test photographs where they exist `[VERIFY rights]`. Illustrative, not simulated, and labelled so.
- **Titles:** One Second Inside a Lightning Bolt · The First Second of the Universe · The First Millisecond of a Nuclear Explosion · What a Chip Does in One Billionth of a Second · One Second of the Sun
- **Queries:** `first second of the universe` · `what happens in one second lightning slow motion` · `first millisecond nuclear explosion`
- **Risk:** we cannot simulate these; accuracy rests on the script. Topics jump across fields, so research cost is high.

## 8. Deep Clock
**Promise:** Earth's history with a clock that never stops; one second is a million years.
- **Jaw-drop:** continents visibly moving under a running clock with oxygen, day-length and sea-level gauges: "At this point a day lasts 21 hours `[VERIFY]`."
- **Device:** globe driven by published plate reconstructions (GPlates models, several are CC-BY `[VERIFY]`), three.js/Blender.
- **Titles:** Earth's Whole History If One Second Is a Million Years · The Next 250 Million Years · When the Day Was Six Hours Long `[VERIFY]` · The Time Earth Froze to the Equator · The Billion Years When Almost Nothing Happened `[VERIFY span]`
- **Queries:** `4.6 billion years of earth history` · `plate tectonics animation 1 billion years` · `future of earth 250 million years`
- **Risk:** the 10M evidence is a Hindi-main channel `[R-A]`, weak for US RPM. A few videos cover the whole premise; runway about 15.

## 9. Lightcone
**Promise:** light is slow, and that changes what "now" means.
- **Jaw-drop:** "From this star, Earth is still showing the pyramids being built." A shell of light leaves Earth through the real 3D star map with a year counter.
- **Device:** real stellar distances (Hipparcos `[VERIFY]`), expanding shells, real-time light-speed travel segments.
- **Titles:** Every Star That Can See the Second World War Right Now · How Far Our Radio Has Actually Got (It's Tiny) · Crossing the Solar System at Light Speed, in Real Time · The Sun Could Be Gone and You'd Have 8 Minutes · The Oldest Light You Can See With Your Own Eyes
- **Queries:** `riding light speed of light real time` · `earth radio bubble` · `aliens seeing dinosaurs light years`
- **Risk:** runway maybe 12-15 videos. A real-time light-speed film already exists `[MEM]`.

## 10. Parked Over
**Promise:** the biggest things in the universe, set down at true scale on a city you know.
- **Jaw-drop:** "This is a neutron star over Manhattan, to scale `[VERIFY ~20 km]`. It weighs more than the Sun."
- **Device:** OSM buildings + real terrain in Blender, object at true size, a scale bar always on screen.
- **Titles:** A Neutron Star Over Manhattan · The Dinosaur-Killer, Parked Over London · Olympus Mons on Top of France · The Biggest Iceberg Ever, in Your City · Every Asteroid That Mattered, Side by Side Over New York
- **Queries:** `neutron star size comparison city` · `asteroid size comparison new york` · `olympus mons compared to france`
- **Risk:** great thumbnails, thin 20-minute stories. 3D size-comparison channels already exist `[MEM]`, and a farm can fake the still image even if not the video.

---

## Ranking

Scored on: jaw-drop in 10 s, match to §F evidence, farm-proofness, 30+ video runway, buildable tonight with our code.

| | Jaw | §F match | Farm-proof | Runway | Tonight |
|---|---|---|---|---|---|
| **1 Stand Here** | high | space dread: Saturn 6.2M, "terrifying" 4.7M, Voyager 3.5M | high for the clock + real-DEM videos, medium where terrain is modelled | high (every mapped world, many sites) | mostly (scenes.py yes; the Blender rim shot is new work) |
| **2 Other Skies** | high | same lane | high | medium-high | partly (new sky renderer) |
| **3 Freefall** | high | Saturn, whales 5.5M | medium | medium | partly |

Then: 5 Perturbed (most farm-proof, least cinematic), 4 Sea Level Zero, 10, 7, 9, 8, 6.

**My one pick: Stand Here.** It keeps what we built for Trimline and replaces the documentary feeling with a stunt: a real-time event that is running while you watch. That clock is also a retention device. Freefall and Other Skies can become series inside it later, so picking it closes no doors.

**What tonight's sample does and does not prove.** It proves the stunt: the real-time clock, the computed gravity and the computed sky. It does not prove the real-terrain pipeline, because Miranda has no public elevation model that I know of. Proof number two should: Valles Marineris on Mars from the MOLA/HRSC elevation model `[VERIFY source and size]`, same clock device ("a dropped rock takes this long to reach the floor").

---

## Tonight's 60-second proof: "The 12-Minute Fall"

**Step zero, before any overlay is rendered:** two-source the cliff height and whether the face is sheer. The whole sample hangs on 20 km. At 10 km the fall is about 8.4 minutes and at 5 km about 5.9 (same formula), and the Everest and airliner lines no longer hold. Rule: title, clock length and comparisons follow the sourced height; if sources give only a range, the voice says "as much as" and the screen shows the range.

About 125 voiced words. Every number `[VERIFY]`; the arithmetic is mine: g on Miranda ≈ 0.079 m/s², h = 20 km → t = √(2h/g) ≈ 711 s ≈ 11.9 min, landing speed ≈ 56 m/s ≈ 200 km/h; Uranus from Miranda ≈ 22° across ≈ 40 Moons (distance ≈ 130,000 km, diameter ≈ 50,700 km). If sources settle on a lower cliff, the fall time and title change; use the sourced figure.

| Time | On screen | Voice |
|---|---|---|
| 0:00-0:07 | Real Voyager 2 photo of Miranda's limb with the cliff, slow parallax. Caption: VOYAGER 2 · JANUARY 1986. No music. | "A real photograph. Miranda, a moon of Uranus. That notch on its edge is a cliff." |
| 0:07-0:17 | Code-drawn cross-section, true vertical scale. Cliff rises, counter runs to 20 km. Everest slides in beside it; an airliner line at 11 km. | "It may be as much as twenty kilometres, top to bottom. Everest would not reach halfway. Airliners would cruise below the rim." |
| 0:17-0:27 | Blender: a tiny figure on the rim, Uranus about 22° across, small hard Sun. Label: "terrain modelled from Voyager 2 measurements". Fallback if the Blender shot slips: draw this beat in the `scenes.py` style. | "Now stand on the edge. That is Uranus, forty times wider than our Moon. And step off." |
| 0:27-0:42 | Corner clock starts at 00:00. Figure drifts down in real time. Readouts: depth, speed. Label "idealised free fall" if the face is sloped. Split inset "EARTH (no air)": the same step, figure gone at once. | "On Earth, ten seconds would put you four hundred and ninety metres down. Here, gravity is under one percent of ours. Ten seconds in, you have fallen four metres." |
| 0:42-0:54 | Pull out to the whole cliff, the figure a dot near the top. A 12-minute progress bar, marker barely moved. Drone music enters. | "The clock in the corner is real time. You will fall for nearly twelve minutes, and hit the ground at about two hundred kilometres an hour." |
| 0:54-1:00 | Title over the cliff: THE 12-MINUTE FALL. Clock keeps running (00:33, depth 43 m). | "So we have twelve minutes. Here is how a moon gets a cliff like this." |

Build notes: reuse `scenes.py` xsec (swap the mountain profile and skyscraper for cliff and Everest), `parallax.py` on the Voyager frame (NASA/JPL, check the image credit), `terrain_fly.py` with a modelled cliff heightmap. Voice bm_fable 0.92 as in the Lituya sample. No whoosh.

## For the coordinator
1. Run the queries for #1, #2, #3 first. Drop a concept only if a recent video already uses the same device (real-time clock, computed sky, uncut gauge descent), not merely the same topic.
2. Two-source the Miranda numbers before rendering text overlays.
3. Check the name "Stand Here" for existing channels.
