# Money channel research (2026-12-16, overnight)

## A. Own YouTube scan (Claude in Chrome, search sorted by views, uploaded this year, 2026-12-16)
History documentary (long): Graham Hancock/DOAC 13.9M; "Destruction of Pompeii" Astraway 11.3M (1:10, ch 1.69M subs);
"ENTIRE History of ROME [No AI]" Historically 11.6M (38 min, 1.69M); "4.6 Billion Years of Earth's History" Story Plug Studio 10.1M (35 min, channel only 26.8K subs, Hindi main);
"500 Years Frozen: Inca children" 6.9M.
Sleep documentary: "Everything We Know About Dreams" Duncan Clarke 6.4M (1:52, 284K subs); "What If Dinosaurs Never Went Extinct | Documentary for Sleep" Silence of the Earth 3.2M (2:13, 63K subs);
"What Did Early Humans ACTUALLY Do All Day? | History for Sleep" Sleepy Time Historian 3.0M (177K subs).
Psychology explained: "The Psychology Of Gen X" Big Brain Explains 6.1M (11 min, 55K subs; its other videos 2K-73K = one outlier);
"Every Mental Disorder Explained" EverythingProfessor 6.8M; "Every Feeling You Can't Name Explained" Brainosophy 5.1M (59K subs); Psychology Simplified 275K subs.
Space: "Why Saturn is the Scariest Planet" Cosmic Lens 6.2M (100K subs); "Why Space Is Genuinely Terrifying" 4.7M; Astrum 3.9M.
True crime animated: "Worst Crimes People Got Away With" Simple Paint 2.2M (559K subs); "Unsolved Murder in Room 1046" fern 6.7M.
Geography: Geography Explored "50 Facts About Texas" 2.0M; FactSpark "The Alps Explained" 2.0M.
Shorts (views, this year): kids animal facts 232M/95M; "animation story" family/cozy-village builds 378M/195M/113M (Indian/AI village channels);
"How Early Humans Made Their First Footwear" 26M (1:09).
Pattern: long-form outliers hit on SMALL channels (26K, 55K, 59K, 63K subs) with 10-35+ min narrated videos. Most channel videos stay low; hits-driven.

## B. Monetisation research (subagent; sources in the agent report)
- Median long-form RPM $2.30 (AIR, 300 channels); Education & Science median $10.22; Kids $0.33; US CPM $14.67 vs India $0.74.
- Shorts earn 3-14% of long-form RPM; <2% of revenue for most channels; creators report Shorts RPM ~$0.18-0.20.
- YPP: 1,000 subs + 4,000 h/12 mo, or 1,000 subs + 10M Shorts views/90 days.
- Inauthentic content (2025-07-15): not monetisable = slideshows with minimal narrative, templated AI, reading text you didn't write. OK = own script/commentary, varied visuals.
- Fast faceless growers: EverythingProfessor (Jan 2025, stickman "Every X explained", 728K subs); The Paint Explainer (2.02M, flat now = saturated);
  Casual Finance (Jul 2025, 410K); Zack D. Films (3D fact Shorts, 30M). AI sleep-history marathons slowing + press backlash.
- January RPM lowest ($1.56 vs $2.35 Nov) -> Q1 = build library.

## C. Production methods (subagent)
- Best cheap look: archive/PD photo documentary with 2.5D depth parallax + cut-out collage + maps, own script. Second: Remotion motion graphics.
- Safe models for monetised use: Depth-Anything-V2 SMALL (Apache-2.0, cached locally), rembg (MIT), LaMa (Apache). Avoid DA-V2 Base/Large, RMBG-2.0, Depth Pro weights (non-commercial).
- Photos: PD / CC0 / NASA / LoC (check source) / Commons PD; CC-BY with credit; avoid CC-BY-SA, news/Getty/Google Images.
- Local test done: scratchpad parallax.py (DA-V2 Small + cv2.remap) on Thomas Cole and Bierstadt paintings -> clean 6 s 1080p parallax.

## D. Our assets
Skills: hs-motion (Blender + lip-sync), cizgi engine (three.js cartoon), story-video, anything2explainer (Remotion MG), lemo-opuscar (90+ code styles:
archive-lighttable, dark-documentary, map-explainer, vintage-collage, halftone-dossier, stick-explainer, satellite-briefing, newsreel...), onetake, Remotion.
Local: Kokoro + Chatterbox TTS, faster-whisper, SDXL + SDXL-Lightning (local, free), Depth-Anything-V2-Small, rembg, ACE-Step music.
Channels 28-day (2026-12-13): History Sketches 48 subs/15.9K views/155 h; ToastBlox 13 subs/15.3K views/39 h; Dolly Unbothered new.

## E. Saturation check of Fable's first pick (Chrome, 2026-12-16 ~03:30)
- "how did people keep food cold before refrigerators": winners are OLD + human hosts (Townsends 3.0M 2y, Adam Ragusea 1.6M 6y, Amish America 1.4M 4y).
  New uploads: "The Untold Objec.." 53 views (2 days), "Things Through T.." 423 (1 mo), "Before Modern Th.." 102 (4 mo), Historidame 15K (2y).
- Ice trade/Frederic Tudor: Matthew Li 17K, others 7K/8K/1K/16 views. Swill milk: Bailey Sarian (host) 51K; faceless ones 1K/2K/67/29/19/345.
- "how cities worked with horses": KhAnubis 568K (2y), SideQuest 192K (2y); new ones "The Way Americans Lived" 141 (3 wk), "Before It Was Easy" 9 views (3 wk).
- Channel search "Before It Was Easy": FIVE channels already use the name (@BeforeItWasLife, @needletorocket, @LifeBeforeItWasEasy, @BeforeItWasEasyFilms, @BeforeItWasEasy-l6u).
- Result list also shows History Sketch, Chronicle Sketch, Time Capsule Stories, City Explainer, Replacify = AI history farms in the same lane.
=> "how life worked before X" is a farmed lane: AI channels upload daily and get 9-400 views. Old hits were made by human hosts.

## F. Last-30-days winners (sorted by views, this month, >20 min)
- history doc: Dieck Docs "The STORY of ROCKSTAR GAMES" 5.3M; space: Joe Bartolozzi "The 2011 Jupiter Incident" 6.4M, Astrum "What Voyager 1 Found" 3.5M, SolarBalls movie 1.2M;
  ocean: Veritasium rogue waves 14.5M, Squidium sperm whales 5.5M, "THE MEGATSUNAMI TRAGEDY" Arthur Revives 2.2M; engineering: Veritasium stealth 9.3M, Practical Engineering 2.0M;
  disaster: RealLifeLore Cascadia 2.2M.
- "retirement psychology": Clara Vance Psychology 420K/260K in a month (25.5K subs) BUT it is an AI persona claiming to be a 55-year-old therapist -> exactly what the inauthentic-content policy excludes; not for us.

## G. Check of Fable v2 (event reconstructions), 2026-12-16 ~04:00
- Name "Trimline": only unrelated small channels (Trimline Records 1.5K, Trimline TV barbering 317, two interiors firms). No documentary channel.
- "lituya bay megatsunami": Watch Historical Events "The Tallest Wave Ever Recorded: The 1958 Lituya Bay Megatsunami" 1.18M views in 4 days (11:34).
  That channel (@WatchHistoricalEvents): 5.1K subs, 21 videos, ~2 weeks old, labelled "AI" (Yapay zeka) by YouTube: cinematic AI-generated footage + small place labels.
  Its videos: 2004 tsunami 4.2K (5 h), Titanic 282, Katrina 974, Japan 2011 tsunami 811K (1 day), Lituya 1.1M (4 days), Pompeii 22K, part-videos 600-4.5K.
  => the event-reconstruction lane works RIGHT NOW for a brand-new faceless channel; hits are bimodal (1M vs 1K).
- Carrington 1859: Kurzgesagt 15.5M (6 y), Fascinating Horror 3.3M (5 y), The History Guy 324K; nothing recent big.
- New Madrid "Mississippi ran backward": 2-118 views, all AI farms (Chronicle Lant.., Lanternwell, Vanished Ameri.., Hidden History) -> farmed title, avoid or make visually unique.

## H. Round 3 checks (2026-12-16, after "not mindblowing enough")
- Giant weapons: Blue Paw Print (760K subs, 40 videos, 3D cutaways) "Inside the Schwerer Gustav" 6.6M, "Inside the Maus" 6.5M, "Inside the T-34-85" 6.4M; Yarnhub tank battles 9-10M; VEXR "Biggest Bombs That Aren't Nukes" 2.7M (1 mo); Veritasium machine 72M.
- Armor: "I Tested 5000 Years of Armor" (human host) 6.3M; rest Minecraft. Fastest vehicles: dominated by games/Red Bull/Top Gear; SR-71 doc 3.6M but AI farms 369-995.
- Fable v3 (FABLE_IDEAS_v3.md, pick "Stand Here"): "tallest cliff in solar system" no recent video (gap, but low search); Olympus Mons climb 30K; "fell into Saturn" Stargaze 1.77M, Lightbound 604K (1 mo), VR 651K = lane exists, competition medium.
- Era-vs-era warriors: "What If US Marines Fought History's Greatest Empires?" Last Brain Cell 2.05M; "1M cavemen vs 5,000 SWAT" (UEBS game sim) millions; knight vs samurai = farmed (3K-66K, new AI channels); "caveman vs modern" game uploads 244-306.
