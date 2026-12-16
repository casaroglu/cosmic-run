# FABLE_PLAN v2: the money channel (2026-12-16)

**Türkçe özet:** Niş değişti. Yeni kanal: tek bir gerçek doğa olayını (dev dalga, patlama, güneş fırtınası, deprem) dakika dakika ve ölçekli olarak yeniden kuran 12-14 dakikalık belgeseller. Görseller: USGS/NOAA/NASA kamu malı fotoğrafları + gerçek arazi verisinden Blender uçuşları + kodla çizilmiş simülasyon ve haritalar. AI çiftliklerinin yapamadığı şey tam olarak bu. İlk video: Lituya Körfezi 1958, 524 metrelik dalga. İsim önerisi: Trimline. İsim ve doygunluk yine taranmadı, koordinatör doğrulayacak.

**v1 rejected because** (RESEARCH §E): "how life worked before X" is a farmed lane. AI channels upload it daily and get 9-400 views, five channels already use the name "Before It Was Easy", and the old hits there belonged to human hosts (Townsends, Ragusea). A still-photo history documentary was also the one thing the farms can copy. v2 moves to where our pipeline does things they cannot.

**Evidence labels.** `[R-A]`...`[R-F]` = sections of RESEARCH.md. `[MEM]` = my own knowledge, not checked. `[VERIFY]` = fact that must pass the two-source check before it is voiced. I did not browse; the name and the saturation of each title are unchecked.

---

## 1. The channel

**Niche:** one real natural event per video, reconstructed minute by minute and to scale. Earth, ocean and sky: megatsunamis, eruptions, great earthquakes, solar storms, impacts.

**Angle:** not "top 10 disasters" and not a general explainer about tsunamis. One date, one place, one clock. The video rebuilds the event on the real terrain from the survey data, and the mystery is always physical: how could this happen, and how do we know?

**One-line promise:** "One real event. Minute by minute. To scale."

**The farm test.** Every video must contain three things a slideshow channel cannot produce:
1. a flyover of the real terrain rendered in Blender from public elevation data (USGS / NASA),
2. a code-drawn simulation with a running clock (wave front, ash cloud, shock wave),
3. a to-scale comparison (the wave against a known building, the plume against a flight altitude).
If a script cannot carry all three, it is the wrong topic for this channel.

**Names** (not checked; the coordinator verifies handles and duplicates):
1. **Trimline** (my pick). A trimline is the sharp line on a mountainside where an event stripped the forest away. It is the evidence a catastrophe leaves, which is what the channel reads. Short, concrete, explained in video #1. Risk: the word is used by unrelated businesses; if a documentary channel already holds it, use the next one.
2. **Run-Up** (the height a wave reaches on land)
3. **Earth, Minute by Minute**

**Start fresh, not on History Sketches.** Unchanged from v1 and stronger now: this is earth science, not history. HS's 155 h are Shorts hours `[R-D]`, which do not count toward 4,000 h `[MEM]`, and 48 subs carry nothing over. Condition unchanged: this is the only long-form channel, it gets first call on capacity, and no fifth channel before 30 videos.

---

## 2. The format

**Length:** 12-14 minutes for the first 12 videos. The winners in §F are over 20 minutes, so lengthen to 18-25 once average view duration passes 45%.

**Structure:**
- 0:00-0:30 cold open inside the event, present tense, exact date and time, one named witness.
- 0:30-1:30 the scale shock (one to-scale comparison), then the promise and one open mystery held to the end.
- 5-6 chapters: the place, the people, the trigger, the event on the clock, the aftermath, the detective work, could it happen again.
- An on-screen clock runs whenever we are inside the event. It is the channel's signature.
- Close on what is still visible today.

**Visual mix:**

| Share | Method | Use |
|---|---|---|
| ~30% | USGS / NOAA / NASA / NPS photos with DA-V2-Small parallax | the real place, before and after |
| ~25% | Blender terrain flyovers from public elevation data, satellite texture | geography, camera moves along the event's path |
| ~25% | Code-drawn simulations and cross-sections (Remotion, three.js) with clock | the mechanism: slide, wave, plume |
| ~15% | map-explainer, satellite-briefing style | location, reach, timing |
| ~5% | documents: survey reports, old newspapers, charts | the evidence |

Rules:
- Every simulation carries the label "reconstruction, based on [source]". We show measured values (heights, times, distances) and never invent a number to make a graphic.
- Source credit on every photo; rights log per video in `sources.csv`. Federal works first `[R-C]`. Photos taken by private individuals during an event (many famous eruption and tsunami pictures) are NOT public domain even when a federal site displays them: check each one.
- SDXL is never used to fake a photograph of an event. Stylised textures only.
- No graphic imagery, no victim photos, calm tone. These are deaths of real people; the respectful treatment is also what keeps the videos advertiser-friendly `[MEM]`.

**Voice:** one narrator. Default Kokoro `bm_fable` at about 0.95; render 60 s in bm_fable and Chatterbox, the user picks, then lock it. Years and numbers read naturally.

**Music and sound:** ACE-Step low drones and sparse piano; silence at the key moment of each event. No whoosh, swish or riser. Sound effects only when the source is on screen, CC0 or synthesised.

**Shorts:** two per long video, 30-45 s, cut from the simulation (the wave against the skyscraper is a ready-made Short), payoff in the first 1.5 s, loop ending, linked with "related video". Trailers only: Shorts earn 3-14% of long-form RPM `[R-B]`.

**Covers:** Gemini, 4-5 word hook, built around one to-scale image.

**Description line:** "Photographs are authentic and credited. Terrain is rendered from public elevation data. Animations are reconstructions based on the cited sources. Narration is synthesised."

**Capacity, honestly:** terrain and simulation work make these slower than a photo documentary. Plan 1-2 a week for the first month, 2-3 once the terrain and wave tools are reusable.

---

## 3. Why this beats the alternatives

| Candidate | PD imagery + our tools | Education/Science RPM, US | Not farmed / flat | Sustainable without a template |
|---|---|---|---|---|
| **Single natural events, reconstructed** | Pass: federal science agencies photograph and survey exactly these events | Pass: Science median $10.22 `[R-B]` | Farms can narrate the topic but cannot build the reconstruction; unverified, see risk 1 | Pass: every event has different physics and people |
| v1 "life before X" | Pass | Pass | **Fail** `[R-E]` | Pass |
| Psychology "every X" stickman | Pass | Pass | **Fail**: The Paint Explainer flat `[R-B]`; the fresh winner is an AI persona we must not imitate `[R-F]` | Fail: list template |
| Sleep documentaries | Weak (2 h of visuals) | Uncertain | **Fail**: slowing, press backlash `[R-B]` | Fail at our capacity |
| Finance / company stories | **Fail**: needs brands and press photos (the Rockstar Games hit in §F is this) | Pass | Pass | Pass |
| General science how-it-works | Weak: competes head-on with Veritasium (14.5M, 9.3M `[R-F]`) | Pass | Dominated by large hosted channels | Weak |

**Evidence for the pick** `[R-F]`, last 30 days: "The 2011 Jupiter Incident" 6.4M, "THE MEGATSUNAMI TRAGEDY" 2.2M, RealLifeLore Cascadia 2.2M, Voyager 3.5M, rogue waves 14.5M. The pattern is one specific dramatic event or object, and several winners are faceless. From `[R-A]`: "Destruction of Pompeii" 11.3M, and hits on channels with 26K-100K subs.

**Honest risks:**
1. **Saturation is again unverified.** The lane has strong players (RealLifeLore, Veritasium, disaster channels). We do not out-research them; we compete on the specific event plus a reconstruction on real terrain. The coordinator checks titles 1-3. Rule: a recent big video on the same event is fine if it is a talking overview; swap the title only if someone already published a minute-by-minute reconstruction in the last 6 months.
2. **"The megatsunami tragedy" (2.2M, last month) may be the same event as our #1.** That proves demand, but check it. If it is Lituya Bay with a full reconstruction, launch with #2 and move Lituya to slot 4.
3. **Hits-driven** `[R-A]`. Most of the first 12 will stay under 1,000 views.
4. **Simulation honesty.** A wrong wave height in an animation is worse than a wrong sentence. Label reconstructions, cite sources.
5. **Tragedy and ads.** Launch order favours events with few or historical casualties; recent mass-casualty events come later or not at all.
6. **TTS aversion** and **photo rights** as in v1.
7. **Build cost.** If the terrain pipeline takes more than a week to stand up, ship video #1 with simulations and maps only and add terrain from video #2.

---

## 4. First 12 videos (launch order)

All numbers are `[VERIFY]`. Thumbnail text follows the sources, never rounded up.

| # | Title | Thumbnail text | Main PD material |
|---|---|---|---|
| 1 | The 1,720-Foot Wave: Lituya Bay, Minute by Minute | "TALLER THAN ANY SKYSCRAPER THEN" | USGS 1958 aerial survey photos, NPS, elevation data |
| 2 | The Solar Storm That Set Telegraph Offices on Fire (1859) | "IF THIS HIT TODAY" | NASA SDO imagery, Carrington's 1859 sunspot drawing, old newspapers |
| 3 | Mount St. Helens: The Minute a Mountain Disappeared | "1,300 FEET GONE" | USGS photo archive (check each photographer) |
| 4 | The Earthquakes That Made the Mississippi Run Backward | "THE RIVER REVERSED" | USGS maps, 19th-century engravings |
| 5 | The Loudest Sound Ever Recorded: Krakatoa, 1883 | "HEARD 3,000 MILES AWAY" | 1888 Royal Society report plates, barograph charts |
| 6 | The Tsunami With No Earthquake: Japan, 1700 | "THE WAVE CAME FROM AMERICA" | USGS ghost-forest photos, NOAA models |
| 7 | The Comet We Watched Hit Jupiter | "EACH SCAR BIGGER THAN EARTH" | NASA / Hubble 1994 images |
| 8 | The Eruption Seen From Space: Tonga, 2022 | "THE PLUME REACHED SPACE'S EDGE" | NOAA GOES and NASA satellite imagery |
| 9 | The Lake That Suffocated a Valley Overnight | "THE LAKE EXHALED" | USGS field photos from the 1986 investigation |
| 10 | Four Minutes of Shaking: Alaska, 1964 | "MAGNITUDE 9.2" | USGS and NOAA photo archives |
| 11 | The Flood That Carved a State in Days | "A LAKE EMPTIED IN 48 HOURS" | USGS, NASA Landsat, terrain data |
| 12 | 1816: The Year Summer Never Came | "SNOW IN JUNE" | PD paintings, weather diaries, NASA aerosol graphics |

Spares: Tunguska 1908; Hebgen Lake 1959; the 1946 Hilo tsunami.

---

## 5. Video #1: The 1,720-Foot Wave: Lituya Bay, Minute by Minute

Target about 12:10, about 1,750 words.

### First 90 seconds (script, 206 words: about 90 s at a slow pace with pauses)

> **[0:00] VISUAL: Blender terrain, a still fjord in low evening light. Clock in the corner: "JULY 9, 1958 · 10:15 PM". No music.**
>
> July ninth, 1958. A quarter past ten at night. In Alaska, in July, it is still light.
>
> **[0:09] VISUAL: map-explainer top view of the bay; one small boat marker labelled EDRIE.**
>
> Howard Ulrich is anchored in a quiet bay. His seven-year-old son is asleep below deck.
>
> Then the boat starts to shake. Not the water. The boat.
>
> **[0:22] VISUAL: parallax on a USGS photo of the mountains at the head of the bay; the clock ticks.**
>
> He climbs on deck. At the head of the bay, six miles away, the mountains are moving.
>
> **[0:32] VISUAL: code-drawn cross-section, to scale. A slab of the mountain detaches and drops.**
>
> And then a piece of one lets go. Forty million cubic yards of rock fall three thousand feet into the water. All at once.
>
> **[0:44] VISUAL: the splash climbs the opposite slope in the cross-section; a height counter runs to 1,720 ft; a skyscraper silhouette slides in beside it, shorter.**
>
> The water climbs the far slope and tears every tree off it, up to seventeen hundred and twenty feet. Higher than the Empire State Building.
>
> **[0:58] VISUAL: top view, a wave front sweeps down the bay toward three boat markers; speed readout.**
>
> What is left of that wave is now coming down the bay, at about a hundred miles an hour, toward three small fishing boats.
>
> Ulrich gets a life jacket on his son, and turns the bow toward it.
>
> **[1:12] VISUAL: USGS aerial of the stripped shoreline, slow parallax. Music enters.**
>
> Two of those three boats had survivors. So we know, almost minute by minute, what it is like to meet the tallest wave ever recorded.
>
> In this video we rebuild that night on the real terrain: the fault, the fall, the wave.
>
> And the strangest part. This bay had done it before. And the trees had kept the record.
>
> **[1:28] VISUAL: title card over the bare rock line on the mountainside: TRIMLINE.**

`[VERIFY]` for the cold open, all from memory: date and local time (about 10:15 pm, July 9, 1958); Howard Ulrich, boat *Edrie*, son aged 7; his account of the mountains moving; rockslide volume (about 40 million cubic yards) and fall height (about 3,000 ft); run-up 1,720 ft (524 m); Empire State Building height (1,454 ft with antenna, 1,250 ft roof); wave speed in the bay (about 100 mph); three boats, two deaths on the third; "tallest wave ever recorded" (it is the highest recorded run-up; word it exactly as the sources do); earlier waves dated from older trimlines.

### Beat outline

| Time | Chapter | Content | Visual |
|---|---|---|---|
| 1:30-3:00 | 1. The bay | A T-shaped fjord on the Gulf of Alaska, about 7 miles long, with a narrow, dangerous entrance; La Pérouse lost 21 men there in 1786 `[VERIFY]`. The Fairweather Fault runs along the top of the T, under two glaciers. Fishermen use it as a refuge. | Blender flyover from the ocean through the entrance to the head; map with the fault drawn; La Pérouse's 1786 chart (PD) |
| 3:00-4:20 | 2. Three boats | *Edrie* (Ulrich and his son), *Badger* (Bill and Vivian Swanson), *Sunmore* (Orville and Mickey Wagner) `[VERIFY names, positions]`. Where each anchors that evening. Ends on: 10:15 pm. | Top-view map with three markers; period photos of trollers of that type (credited as examples, not the actual boats unless confirmed) |
| 4:20-6:00 | 3. The fall | The earthquake: magnitude about 7.8, the fault slips by feet in seconds `[VERIFY magnitude and offset]`. Shaking lasts minutes. At Gilbert Inlet the rock face fails and hits the water and the glacier front. Why a falling mass makes a splash wave, unlike a seafloor tsunami. | Clock on screen. Map pulse along the fault; to-scale cross-section of the slide; diagram comparing impact wave and tectonic tsunami |
| 6:00-8:10 | 4. The wave | Run-up to 1,720 ft on the spur opposite. The wave then runs the length of the bay. Ulrich rides over the crest. The Swansons are carried across the spit at the entrance, above the treetops, and their boat sinks; they are picked up `[VERIFY]`. The *Sunmore* runs for the entrance and is lost. | Clock on screen. The channel's showpiece: top-view wave simulation with boat markers, cut against terrain shots along the wave's path; height comparison graphic; silence at the crest |
| 8:10-9:20 | 5. Morning | The bay full of logs and ice. Bare rock to a clean line on both shores; square miles of forest gone `[VERIFY area]`. Ulrich's radio call `[VERIFY wording before quoting]`. | USGS 1958 aerials in parallax, the trimline traced in colour; before/after terrain render |
| 9:20-11:00 | 6. The trees kept the record | USGS geologist Don Miller had already been studying older trimlines in this bay and flew over the next day `[VERIFY]`. Tree rings date earlier giant waves (1936, 1853-54) `[VERIFY]`. How a trimline is read. | Document pulls from the USGS report (PD); diagram of stacked trimlines on the slope; tree-ring graphic |
| 11:00-12:10 | 7. Again? | Same mechanism since: Taan Fiord 2015, Greenland 2017 `[VERIFY heights]`. Slopes that scientists monitor today, such as Barry Arm `[VERIFY]`. Close: from the air you can still see the line, the younger forest a lighter green. That line is the channel's name. End screen to video #2. | Satellite imagery (NASA/USGS Landsat) of the bay today; map of other fjords; final slow terrain pull-out |

**Shorts:** (a) the wave against the skyscraper, (b) "a boat was carried over the treetops, and the couple lived".

---

## 6. The money path

**YPP:** 1,000 subs + 4,000 long-form hours in 12 months `[R-B]`.

**Arithmetic:** 4,000 h = 240,000 minutes = 48,000 views at 5 minutes average, 60,000 at 4. Subscribers are likely the tighter gate: at 0.5-1% of views subscribing `[MEM, rough]`, 1,000 subs needs 100,000-200,000 views. Working target: **about 150,000 long-form views**.

**Timeline:**
- January (4-8 videos): tens to low hundreds of views each; January RPM is the year's lowest `[R-B]`, so it costs nothing to be small then.
- Optimistic: one video passes 50K in months 2-3, YPP in months 3-4.
- Base: one or two mid hits (20-50K), YPP in months 6-9.
- Pessimistic: nothing over 5K after 30 uploads; change packaging and topics before the channel.

**What a hit looks like:** impressions from Browse and Suggested keep growing after day 3 and the video climbs for weeks. §F shows single-event videos doing this at 2-6M.

**Revenue, discounted:** plan on **$4-6 RPM**, not the $10.22 Science median `[R-B]`, because disaster-adjacent content can draw lower ad rates and a new channel's audience is mixed. 100,000 views a month = $400-600; a 1M-view video = $4,000-6,000. Nothing is spent to get there.

**Three metrics per video at day 7:**
1. **CTR.** Under 4%: redo title and cover first. 6%+ is healthy `[MEM]`.
2. **Retention at 0:30 and average view duration.** Targets 65% and 40%. Check whether the simulation chapters hold or lose viewers; that tells us how much reconstruction to build.
3. **Browse + Suggested impressions** growing after 48 hours.

Side check: US share of views (US CPM $14.67 vs India $0.74 `[R-B]`).

**Decision rule:** after 12 videos with CTR under 4% and nothing over 5,000 views, rework titles and covers. After 30 with nothing over 10,000, revisit the niche.

---

## Next steps for the coordinator

1. Verify the name "Trimline" and check titles 1-3, especially whether last month's megatsunami video is Lituya Bay.
2. hs-researcher on video #1: clear every `[VERIFY]` with two sources (the USGS report on Lituya Bay is the primary one).
3. Technical test before anything else: public elevation data for Lituya Bay into Blender, one 8-second flyover. If it looks good, the channel's look is proven.
4. Render the first 90 seconds only, in both voices, for the user's approval.
5. For the user: approve the name, create the channel.
