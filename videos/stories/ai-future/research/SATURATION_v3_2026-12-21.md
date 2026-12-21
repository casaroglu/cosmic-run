# YouTube saturation check v3: new framings for "I Asked Claude" (2026-12-21)

Part B of the round-3 research. Same test as SATURATION_2026-12-21.md, wider lanes.

## Method
- YouTube search read through Claude in Chrome in the owner's Brave on 21 Dec 2026. Numbers as displayed that day, rounded the way YouTube shows them (e.g. 2.6M, 103K, 1.1K).
- **Logged out, English, US.** The Brave profile is signed in, and its results are personalised by the owner's history (see AUDIENCE_ADJACENCY_2026-12-21.md, exhibit). So every search was sent from the same tab **without cookies**, with `hl=en`, `gl=US`, `Accept-Language: en-US`. The IP is Turkish, so some regional leakage is possible. Nothing in the account was changed.
- Each query ran twice: relevance (default) and "sort by view count" (`sp=CAM%3D`). I read the first results page plus continuation pages until about 20 regular videos (max 4 pages). Lists show the first 15 regular videos. **Shorts are counted separately** (they appear as shelves).
- Per query, a count line: regular videos fetched; how many are ≤6 months old; of those, how many have ≥100K and how many <2K views. Then the Shorts on the page and the top 3 Shorts by views.
- `*` = uploaded within 6 months; `(*)` = exactly "6mo ago" (borderline).
- **The "[by views]" lists are not strictly sorted, even on page 1** (e.g. "I gave AI 100 years" has 19K at row 3; "AI predictions 2027" has 45K at row 3). To check this is not caused by my method, I loaded one sorted URL normally in the signed-in browser ("I gave AI 100 years"). YouTube's own page was also out of order (642K, 622K, 749K, 784K, 383K, 665K…) and showed a different, personalised set. So treat the sorted lists as approximate. They also surface old giants, which is why the relevance list matters more for "the last 6 months".
- **On-lane** = the title is about people vs AI (lane 1), what AI agents are/how they work (lane 2), or an AI vs human head-to-head in daily life (lane 3). Off-lane rows (MrBeast stunts, gorilla debates, etc.) are listed but not judged.
- Subscriber counts: for every result with 100K+ views and ≤6 months old, I opened one of its videos' watch pages and read the channel's subscriber count there.
- Everything below is **[my sample]**.

## Verdicts per lane [my sample]

Test, as in round 1: (a) is there a channel under 15K subscribers with a 100K+ video in the last 6 months? (b) does one channel own the exact format? (c) how many low-view (<2K) recent copies / AI-slop farms? Format is judged from the thumbnail only (20 thumbnails checked: 8 small-channel hits, 9 agent explainers, 3 others); otherwise "format not checked".

### Lane 1: scale comparisons (1 person / a few / a crowd vs AI): **looks open for an explained version, but heating up**
- **(a) Yes, 4 small channels near the lane. Only BrainBracket is an actual person-vs-AI comparison**; the others are a game-show premise, a robot-vs-crowd video and an AI-vs-AI scale:
  - Vlad Does Nothing (9.85K subs): "I Pretended to Be an AI… But I Wasn't the Only Human 💀", 647K, 5 days. Cartoon thumbnail; probably gameplay (format not checked further).
  - BrainBracket (10.4K): "1,000 IQ vs Every AI in the World — Who Actually Wins?", 150K, 1 month. Flat 2D thumbnail (a black blob vs a hexagon "AI"). **This is the closest proven match to "one person vs AI".**
  - Inside Robots (1.26K): "AI Robot vs 20 Humans, does what experts warned.", 103K, 3 days. Photoreal thumbnail.
  - L_A_D_D_E_R (2.32K): "100 IQ AI vs 1,000,000 IQ AI", 379K, 2 months. 3D thumbnail. A scale ladder, but AI vs AI, not people.
  - Also adjacent, not AI: SimulantLab (708 subs) "I Simulated 100 Geniuses vs 100 Idiots for 10,000 Years", 166K; ZerryDFilms (2.44K) "I Gave Humans 100 Years to Prepare for Zombies (Simulation)", 863K.
- **(b) Owned in its live-action and game forms, not in the explained form.**
  - "One human hidden among AIs" game show: Turing Games (118K) has "Can 1 Human Fool 9 AIs?" at 2.6M (2 months), plus older 448K and 3.8M. Jubilee (11.1M) has "6 Humans vs 1 Secret AI" at 7.3M (3 years).
  - "Can AI beat me at X" stunts: big creators. Nick Pro (27.2M) 15M; Prince Artwork (27.3K) 2.1M; Those YouTubers has 4 hits, all older than 6 months.
  - The "N humans vs 1 X" scale meme is real but belongs to the **gorilla** debate: 6 of the top 15 for "100 humans vs AI" are "100 men vs a gorilla" (Casual Geographic 4.9M, NBC 1.7M, Creature Challenge 306K, b2studios 182K…).
  - "How many people does it take to match one AI at an everyday task": **no owner, and no hit in the last 6 months**, in 12 result pages. Older and nearby:
    - Pigsruss (44.2K subs) "100 Humans VS 1 AI": 207K, 1 year old, Minecraft gameplay thumbnail. It ranks #1 on relevance for both "100 humans vs AI" and "1000 people vs AI".
    - AI Revolution (590K subs) "They Tested AI vs 100,000 Humans, and The Results Are Shocking": 25K, 10 months, photoreal thumbnail of a robot facing a crowd on stage. This is the closest "stadium" title I found, and it did poorly for its channel size.
- **(c) 11 unique recent copies under 2K. 7 of them are crowd-scale AI titles from the last 10 days** (3 of those are "AI rules 1,000 people" simulations, not contests): Aftermath Sim "How Many Humans to Beat 1 Super Bot?" 338 (and a Short at 87); AI Gone Wrong "AI VS 1,000,000 Humans..." 2; First Thousand "I Let AI Take Over 1,000 People for 100 Years" 270; Small Town Experiment "I Let an AI Rule a Town of 1,000 People for 100 Years" 7; GEN1 LAB "I Gave 3 AIs 1,000 Humans Each" 495; Void Lab "What If 1000 IQ Humans vs 100 AI Robots Built Civilizations?" 1K.
- **Shorts flood this lane:** 25–55 Shorts per relevance page, mostly "Real vs AI / Human vs AI" clips. The top ones have 60–78M views (7 months to 1 year old) and "Are These People Real or AI?🤖" has 67M (1 month).

### Lane 2: what AI agents are / how they work: **proven but owned (big tech-education channels); the "agents vs humans" comparison has no competitor but also no proof**
- **(a) No.** The smallest channel with a 100K+ agent video in 6 months is Cal Hyslop (31.7K): "I Wish Someone Had Explained What an 'AI Agent' Actually Is (in under 7 Minutes)", 336K, 4 months. The only other sub-100K channel with a 100K+ hit from these queries is Tucker (34.4K), with an agent stunt: "I Gave 5 AI Agents $100 to Start a Business", 1.3M. (Alex Raye, 1.96K subs, 306K, is about AI art, so off-lane.) Every other qualifying channel has 100K+ subscribers.
- **(b) Owned by tech-education channels, several with 2 or more recent hits.**
  - Jeff Su (1.98M): "AI Agents, Clearly Explained" 6M (1 year) and "Personal Agents, Clearly Explained" 438K (2 months).
  - Tech With Tim (2.13M): 555K + 428K. RoboNuggets (273K): 1.6M + 456K. Metics Media (810K): a 1.1M agent build video, plus a 4.3M Claude beginner's guide. Dan Martell (3.21M): 1.1M + 729K.
  - Also IBM Technology (1.87M), Stanford Online (1.4M) and Google Cloud Tech (1.51M), all with 100K+ recent agent videos.
  - The "AI agent does something alarming" story lane belongs to InsideAI (468K): 3 hits of 3.3M–5M in the last 6 months (one exactly "6mo ago"), all titled "…does exactly what experts warned".
  - The "agent vs human" query brought risk talks, news and tutorials. Only one actual head-to-head showed up: "Human Developer vs AI Agent (Actual Test)", Coding with Lewis, 14K, 1 year.
- **(c) Only 4 recent copies under 2K.** All 4 came from the query that contained "animation", and 3 of the 4 titles advertise it: "What Is an AI Agent? (Explained Simply, With Animations)" 42 views; "What is an AI Agent? (Explained Simply, with Animation)" 82 (3D-cartoon thumbnail); "How an AI Agent Actually Works — Explained with Animation in 5 Minutes" 200. The 4th is "AI agents explained simply in 11 minutes", 777.
- **Format of the hits (thumbnail only, 9 of the 100K+ agent explainers checked):** 7 show a host's face (Jeff Su, Tech With Tim ×2, Cal Hyslop, Roboverse, Vendasta, IBM's lightboard presenter). 2 do not: ByteByteGo's diagram (336K, 1 year) and SandboxAQ's line illustration (5.8M, 2 years).

### Lane 3: daily-life head-to-heads (AI vs a human at a real task): **proven but owned (on-camera hosts)**
- **(a) No.** The smallest channels with 100K+ in 6 months: Ben Cera (28.2K) 129K; Dr. Luke in China (31.2K) "I work in China's AI Hospitals" 237K; Tucker (34.4K) "I Gave 5 AI Agents $100 to Start a Business" 1.3M.
- **(b) Owned by face-on-camera experiments and newsrooms.**
  - AI vs doctor: Doctor Mike, 3 hits of 1.5M–2.1M, all 1+ years old. Husk IRL (346K): "Testing What Jobs AI Will Take" 724K and "I Tried AI Therapy" 1.9M, both recent. Medlife Crisis (580K): 242K.
  - "Let AI agents run my life": Drew Gooden (4.88M) 6.3M; WSJ News 565K (1 day old); BBC 132K; Tristen O'Brien (107K) 270K. 17 of 20 relevance results were ≤6 months old: the lane is hot right now.
  - Generic "AI vs human, who wins": essays and debates (Dhruv Rathee 7.2M, BBC World Service 302K, both 10+ months). Only 5 of 15 results are recent.
- **(c) 4 recent copies under 2K** (all doctor-themed). No cartoon version showed up in this lane.

### Extra lane A: "I gave [N] AIs [100 years] to…" simulations (from Part A, seed 4): **proven but owned, and a copy wave has started**
- **(a) Yes, the most of any lane.**
  - Covalence (12.6K): 664K, 749K and 784K, all in the last 2 weeks.
  - ZerryDFilms (2.44K): 863K and 136K.
  - blip. (7.07K): "I Made ChatGPT Wait 100 Years…" 622K (3 months).
  - Hao (3.9K): "I Came Back After 100 Years… ChatGPT Remembered Me?💀" 437K.
  - Intelligence Bench (11.5K): 463K.
  - Simulated (11.3K): 437K (not AI).
- **(b) Yes.** Covalence owns the exact title template ("I Gave 3 AIs 100 Years to…"). It has 4 of the top 15 relevance results, and a 5th (784K) further down the page.
- **(c) 8 of the 29 recent results were under 2K.** Near-identical titles from the last 2 weeks: Simulator Labs 142, Synthetic Senate 50 and 320, AI Sandbox 7, plus System Under Test, Simulacrum and CivSim Island at 15–20K.

### Extra lane B: "AI predictions 2027": **proven, crowded, still open to small channels (time-limited)**
- **(a) Yes.** The AGI Era (2.75K): "7 AI Predictions for 2027 — I'm Betting on All of Them" 656K (1 month). Black Box (8.47K): 189K (2 days). Abundant Future (14K): 1.5M.
- **(b) No single owner.** 15 of 20 relevance results are ≥100K and ≤6 months old, from more than 10 channels (Riley Brown, TheAIGRID, Glenn Beck, Fireship, Nate B Jones, Sinead Bovell, Lex Clips…).
- **(c) 0 under 2K.**
- My inference, not data: the "2027" hook loses force once 2027 begins.

### Extra lane C: "humans vs AI" war simulations: **farmed, unproven**
- **(a)** No AI-themed hit from a small channel. Simulated (11.3K) has 437K, but its video is about geniuses, not AI.
- **(b)** The one on-lane hit is The Infographics Show (15.5M): "How AI Ends Humanity in 10 Years (Most Likely Simulations)", 1.1M.
- **(c) 5 under 2K:** battle-simulator game clips and "SHOCKING SIMULATION RESULTS" titles at 22–232 views.

### What surprised me
1. **The crowd-scale idea is already being farmed, but nobody has had a hit with it in the last 6 months.** 7 crowd-scale AI videos with 1K views or fewer appeared in the last 10 days. The nearest older hit is Pigsruss "100 Humans VS 1 AI" (Minecraft, 207K, 1 year). The proven neighbours are one-person framings (BrainBracket 150K from 10.4K subs; Vlad Does Nothing 647K from 9.85K subs) and AI-vs-AI scale ladders (L_A_D_D_E_R 379K from 2.32K subs).
2. **Agent explainers are a face-on-camera lane.** 7 of the 9 hit thumbnails I checked show a host. The 3 titles that advertise "with animation" have 200 views or fewer. That is a title signal from tiny channels, not proof that animation fails; ByteByteGo's diagram explainer has 336K.
3. **"100 humans vs …" belongs to the gorilla meme.** The scale format has huge demand (millions of views), but for a gorilla, not for AI.
4. **"Let AI agents run my life / your money" is hot this week:** WSJ 565K in 1 day, Drew Gooden 6.3M in 4 weeks, BBC 132K in 2 weeks. All of them are live-action.

---

# Per-query lists

Format: # · title | channel | views | age | length

---

## Lane 1: scale comparisons (one person / a few / a crowd vs AI)

### "1 human vs AI" [relevance]
fetched 20 regular videos: 7 ≤6mo old, of those 7 ≥100K and 0 <2K. Shorts on page: 40 (20 ≤6mo).
Top Shorts: Real Life Vs AI. Part 14 [78M, 1y] ; REAL VS AI COMPILATION 😂 [61M, 7mo] ; Human Vs AI 2026😈🤖 [60M, 1y]
1. 1 Human vs 10 AIs Mafia | Turing Games | 448K | 11mo ago | 30:43
2. 6 Humans vs 1 Secret AI \| Odd One Out | Jubilee | 7.3M | 3y ago | 13:32
3. Can 1 Human Fool 9 AIs? | Turing Games and 5up | 2.6M | 2mo ago | 25:18 *
4. Can we FLIP better than ai? (BAD IDEA😱) | Those YouTubers and Bob Reese | 576K | 9mo ago | 1:25:02
5. Can AI Beat Me at Parkour?! | Nick Pro | 15M | 1mo ago | 10:06 *
6. AI Robot vs 20 Humans, does what experts warned. | Inside Robots | 103K | 3d ago | 16:27 *
7. Can AI beat me at EXTREME SPORTS?! (CURSED ☠️) | Those YouTubers and Winchumbo | 1.3M | 11mo ago | 13:28
8. World's Strongest Man Vs Robot | MrBeast | 159M | 1y ago | 17:59
9. AI Animation vs Human Animator – The Dance Battle | Hayk_Animation | 3.5M | 1y ago | 2:16
10. AI Realist vs 20 AI Optimists (ft. Andrew Yang) \| Surrounded | Jubilee | 2.7M | 2mo ago | 1:46:13 *
11. We're Fighting Back | Poyopalace | 165K | 1d ago | 4:02 *
12. I Pretended to be an AI on a Game Show Against 4 AIs (IT WORKED) | Xiaomanyc 小马在纽约 | 1.7M | 1y ago | 23:29
13. AI Tries To Guess The ONLY Human! | Voesis Studios | 179K | 2y ago | 5:25
14. 💓 HUMANS VS AI 🤖 \| What Is AI ? \| Artificial Intelligence Explained \| Kids Learning Videos | EMoMee™ – Cartoons That Build Life Skills | 430K | 1y ago | 14:07
15. HUMAN vs AI NINJA WARRIOR (😵 YIKES) | Those YouTubers and Winchumbo | 795K | 1y ago | 10:37

### "1 human vs AI" [by views]
fetched 19: 4 ≤6mo, of those 4 ≥100K, 0 <2K. Shorts: 38 (17 ≤6mo). Top Shorts same as above.
1. World's Fastest Car Vs Cheetah! | MrBeast | 308M | 1y ago | 19:50
2. World's Strongest Man Vs Robot | MrBeast | 159M | 1y ago | 17:59
3. Cooking Against EVERY Level of Robot | Nick DiGiovanni and Mark Rober | 82M | 2y ago | 16:40
4. AlphaGo - The Movie | Google DeepMind | 38M | 6y ago | 1:30:28
5. The AI Safety Expert: These Are The Only 5 Jobs That Will Remain In 2030! - Dr. Roman Yampolskiy | The Diary Of A CEO | 27M | 1y ago | 1:27:38
6. Humans VS Robots: 100 Experiments | Airrack | 17M | 4y ago | 14:38
7. I Stayed in Every Robot Hotel | drewdoes | 17M | 8mo ago | 21:25
8. Human vs "SMART" Gadgets | Slayy Point | 15M | 2y ago | 14:21
9. Can AI Beat Me at Parkour?! | Nick Pro | 15M | 1mo ago | 10:06 *
10. AI Animation vs Human Animator – The Dance Battle | Hayk_Animation | 3.5M | 1y ago | 2:16
11. I Pretended to be an AI on a Game Show Against 4 AIs (IT WORKED) | Xiaomanyc | 1.7M | 1y ago | 23:29
12. Can 1 Human Fool 9 AIs? | Turing Games and 5up | 2.6M | 2mo ago | 25:18 *
13. Can we FLIP better than ai? (BAD IDEA😱) | Those YouTubers | 576K | 9mo ago | 1:25:02
14. AI Tries To Guess The ONLY Human! | Voesis Studios | 179K | 2y ago | 5:25
15. AI Robot vs 20 Humans, does what experts warned. | Inside Robots | 103K | 3d ago | 16:27 *

### "100 humans vs AI" [relevance]
fetched 20: 10 ≤6mo, of those 9 ≥100K, 1 <2K. Shorts: 25 (7 ≤6mo). Top Shorts: 100 Men Vs 1 Gorilla - 3D Animation [4.7M, 1y] ; 100 Ashton Halls Vs 1 Gorilla [3.6M, 1y] ; 100 Humans Vs. 1 Silverback Gorilla [1.1M, 1y]
1. 100 Humans VS 1 AI | Pigsruss | 207K | 1y ago | 10:30
2. Why 100 men vs a gorilla was an IQ test everyone failed | Creature Challenge | 306K | 6mo ago | 18:53 (*)
3. 100 Men vs. a Gorilla | b2studios | 182K | 1mo ago | 8:56 *
4. 100 IQ AI vs 1,000,000 IQ AI | L_A_D_D_E_R | 379K | 2mo ago | 14:37 *
5. Humans VS Robots: 100 Experiments | Airrack | 17M | 4y ago | 14:38
6. 6 Humans vs 1 Secret AI \| Odd One Out | Jubilee | 7.3M | 3y ago | 13:32
7. 100 Men vs 1 Gorilla: Everything You Need to Know | Casual Geographic | 4.9M | 1y ago | 12:48
8. Scientist settles the viral '100 men vs gorilla' debate | NBC News | 1.7M | 1y ago | 4:28
9. What If 1000 IQ Humans vs 100 AI Robots Built Civilizations? | Void Lab | 1K | 1d ago | 16:01 *
10. 100 MEN VS 1 GORILLA | Jaden Williams | 699K | 1y ago | 2:28
11. AI Robot vs 20 Humans, does what experts warned. | Inside Robots | 103K | 3d ago | 16:27 *
12. I Gave 3 AIs 100 Years to Build the Best Country on Earth. | Covalence | 664K | 8d ago | 40:55 *
13. I Gave Humans 100 Years to Prepare for Zombies (Simulation) | ZerryDFilms | 863K | 5d ago | 9:12 *
14. 100 Men vs 1 Gorilla. The TRUTH. | Goji Center | 683K | 1y ago | 20:13
15. I Simulated 100 Geniuses vs 100 Idiots for 10,000 Years | SimulantLab | 166K | 3w ago | 12:28 *

### "100 humans vs AI" [by views]
fetched 14: 1 ≤6mo (≥100K: 1). Shorts: 40 (13 ≤6mo), mostly "100 men vs gorilla".
1. 100 Kids Vs World's Strongest Man! | MrBeast | 224M | 1y ago | 26:57
2. World's Strongest Man Vs Robot | MrBeast | 159M | 1y ago | 17:59
3. 100 Humans VS 1 AI | Pigsruss | 207K | 1y ago | 10:30
4. Why 100 men vs a gorilla was an IQ test everyone failed | Creature Challenge | 306K | 6mo ago | 18:53 (*)
5. Humans VS Robots: 100 Experiments | Airrack | 17M | 4y ago | 14:38
6. 100 Men vs 1 Gorilla: Everything You Need to Know | Casual Geographic | 4.9M | 1y ago | 12:48
7. Scientist settles the viral '100 men vs gorilla' debate | NBC News | 1.7M | 1y ago | 4:28
8. 100 Men vs 1 Gorilla. The TRUTH. | Goji Center | 683K | 1y ago | 20:13
9. 100 People Vs World's Biggest Trap! | MrBeast | 149M | 1y ago | 30:43
10. I added humans to Minecraft... | Dream | 9.1M | 2y ago | 26:44
11. 100% real human plays Rush E PERFECTLY | Sheet Music Boss | 7.3M | 5y ago | 2:27
12. 6 Humans vs 1 Secret AI \| Odd One Out | Jubilee | 7.3M | 3y ago | 13:32
13. Time Lapse Evolution: A Woman's Life from Birth to 100 Years \| AI & Evolution | AI & Evolution | 2.3M | 11mo ago | 4:12
14. 100 MEN VS 1 GORILLA | Jaden Williams | 699K | 1y ago | 2:28

### "can 100 people beat AI" [relevance]
fetched 20: 13 ≤6mo, of those 9 ≥100K, 0 <2K. Shorts: 25 (18 ≤6mo). Top Shorts: How to beat AI [1.1M, 1mo] ; Gorilla VS 100 Men what happens [518K, 1y] ; Silverback Gorilla vs 100 men [87K, 1y]
1. I Gave 3 AIs 100 Years to Build the Best Country on Earth. | Covalence | 664K | 8d ago | 40:55 *
2. Scientists Left 1000 AIs Alone in Minecraft. They Created A Civilization. | Species \| Documenting AGI | 6.3M | 10mo ago | 18:06
3. I Simulated 100 Generations of AI Gladiators... Then Came the Bosses | backitdev | 48K | 3d ago | 24:50 *
4. I Forced 5 AIs to Work Together...(it was bad) | Turing Games | 3.8M | 7mo ago | 15:35
5. I Let AI Build Entire Cities for 100 Years | System Under Test | 15K | 2d ago | 23:56 *
6. Po-Shen Loh: AI Will Beat Humans at Every Task Except One | MTS Clips | 80K | 10d ago | 1:11 *
7. Can 1 Human Fool 9 AIs? | Turing Games and 5up | 2.6M | 2mo ago | 25:18 *
8. Can I BEAT AI At Animation? | Prince Artwork | 2.1M | 2mo ago | 9:11 *
9. 100 Men vs. a Gorilla | b2studios | 182K | 1mo ago | 8:56 *
10. World's Strongest Man Vs Robot | MrBeast | 159M | 1y ago | 17:59
11. Can I Convince AI I'm a REAL Hitman in GTA 6? | Brecci Plays | 195K | 3d ago | 13:35 *
12. I Tested Every AI Game | Sambucha | 1.7M | 3mo ago | 31:55 *
13. 100 People Vs World's Biggest Trap! | MrBeast | 149M | 1y ago | 30:43
14. 100 Kids Vs World's Strongest Man! | MrBeast | 224M | 1y ago | 26:57
15. Ages 1 - 100 Race For $250,000! | MrBeast | 200M | 10mo ago | 22:29

### "can 100 people beat AI" [by views]
fetched 20: 1 ≤6mo. Shorts: 0. **All 15 shown are MrBeast** (e.g. I Rescued 100 Abandoned Dogs! 453M; $1 vs $250,000,000 Private Island! 451M; Beat Ronaldo, Win $1,000,000 425M; ... Every Minute One Person Is Eliminated 192M). Off-lane; the sort is dominated by "100 people" MrBeast titles.

### "humans vs AI challenge" [relevance]
fetched 14: 3 ≤6mo, of those 2 ≥100K, 0 <2K. Shorts: 43 (34 ≤6mo). Top Shorts: Are These People Real or AI?🤖 [67M, 1mo] ; Human Vs AI 2026😈🤖 [60M, 1y] ; Real Life Vs Ai 🤖 (Part 2) [49M, 1y]
1. 6 Humans vs 1 Secret AI \| Odd One Out | Jubilee | 7.3M | 3y ago | 13:32
2. AI Robot vs 20 Humans, does what experts warned. | Inside Robots | 103K | 3d ago | 16:27 *
3. Was It All for Nothing? | Maria Kallevik | 231K | 2w ago | 23:53 *
4. Can You Spot the Fake? AI Video vs. Real Life Challenge! | Payette Forward | 401K | 2y ago | 7:00
5. Guess the Real vs A.I. Image! | it'sNNAU | 1.1M | 2y ago | 8:16
6. AI vs Humans: Who's more creative? What in the World podcast | BBC World Service | 302K | 10mo ago | 13:57
7. I Pretended to be an AI on a Game Show Against 4 AIs (IT WORKED) | Xiaomanyc | 1.7M | 1y ago | 23:29
8. World's Strongest Man Vs Robot | MrBeast | 159M | 1y ago | 17:59
9. We tried to compete with AI... [AI vs. ARCHITECT] | DamiLee | 1.2M | 3y ago | 14:20
10. Godfather of AI WARNS: "You Have No Idea What's Coming" | The Diary Of A CEO Clips | 8.6M | 1y ago | 20:57
11. Ai Dropshipping VS Real Human (challenge) | Henrik Wold | 8.4K | 2mo ago | 23:26 *
12. Can we beat AI at FLIPS? ☠️ (CURSED) | Those YouTubers and 2 more | 2.3M | 1y ago | 11:46
13. AlphaGo - The Movie | Google DeepMind | 38M | 6y ago | 1:30:28
14. HUMAN vs AI NINJA WARRIOR (😵 YIKES) | Those YouTubers and Winchumbo | 795K | 1y ago | 10:37

### "humans vs AI challenge" [by views]
fetched 19: 3 ≤6mo, all ≥100K (Inside Robots 103K, Maria Kallevik 231K, and Nick Pro "Can AI Beat Me at Parkour?!" 15M below #15). Shorts: 42 (32 ≤6mo).
1. Beat Ronaldo, Win $1,000,000 | MrBeast | 425M | 2y ago | 21:07
2. AI Robot vs 20 Humans, does what experts warned. | Inside Robots | 103K | 3d ago | 16:27 *
3. Was It All for Nothing? | Maria Kallevik | 231K | 2w ago | 23:53 *
4. I Pretended to be an AI on a Game Show Against 4 AIs (IT WORKED) | Xiaomanyc | 1.7M | 1y ago | 23:29
5. We tried to compete with AI... [AI vs. ARCHITECT] | DamiLee | 1.2M | 3y ago | 14:20
6. Godfather of AI WARNS: "You Have No Idea What's Coming" | The Diary Of A CEO Clips | 8.6M | 1y ago | 20:57
7. AlphaGo - The Movie | Google DeepMind | 38M | 6y ago | 1:30:28
8. World's Fastest Car Vs Cheetah! | MrBeast | 308M | 1y ago | 19:50
9. 100 Kids Vs World's Strongest Man! | MrBeast | 224M | 1y ago | 26:57
10. Beat Neymar, Win $500,000 | MrBeast | 221M | 1y ago | 27:53
11. World's Strongest Man Vs Robot | MrBeast | 159M | 1y ago | 17:59
12. Mark Rober vs Dude Perfect- Ultimate Robot Battle | Mark Rober | 143M | 2y ago | 19:00
13. Cooking Against EVERY Level of Robot | Nick DiGiovanni and Mark Rober | 82M | 2y ago | 16:40
14. I SAVED A HUMAN LIFE - CHALLENGE | MeatCanyon | 39M | 6y ago | 2:44
15. Humans VS Robots: 100 Experiments | Airrack | 17M | 4y ago | 14:38

### "how many humans to beat AI" [relevance]
fetched 16: 12 ≤6mo, of those 6 ≥100K, 2 <2K. Shorts: 55 (50 ≤6mo). Top Shorts: This is how We Finally Beat AI 😂 [10M, 5mo] ; CAN Ai BEAT US HUMANS? [3.6M, 1y] ; AI Humanoid Robots Are Rising… When Will Humans Lose Control [2.6M, 2mo]
1. Every Time AI Beat Humans, We Changed the Rules | tabmoth | 5 | 7d ago | 9:30 *
2. This is How We Beat AI | Rowan J Coleman | 111K | 1y ago | 12:03
3. They Tested AI vs 100,000 Humans, and The Results Are Shocking | AI Revolution | 25K | 10mo ago | 10:58
4. ROGUE AI ROBOTS: Hour-by-Hour Takeover + How Many Humans to Beat 1 Super Bot? | Aftermath Sim | 338 | 2d ago | 8:05 *
5. What Happens If You KILL People From MAX Distance in GTA 6 | Justdazaa | 23K | 2d ago | 19:57 *
6. A reasonable person's guide to how AI destroys humanity \| About That | CBC News | 2.5M | 3mo ago | 13:40 *
7. How AI Ends Humanity in 10 Years (Most Likely Simulations) | The Infographics Show | 1.1M | 2mo ago | 19:15 *
8. Would AI kill a human? \| Daniel Kokotajlo and Lex Fridman | Lex Clips | 24K | 2w ago | 4:45 *
9. Greater than 10% chance AI 'could kill humans' | Channel 4 News | 78K | 3mo ago | 8:53 *
10. AI vs Humans - Who's Smarter? (2025) | The Neural Network | 3.9K | 1y ago | 2:22
11. Why No Machine Can Truly Replicate Us | XenoSphere Originals | 359K | 1y ago | 7:07
12. Would AI Programs Actually Kill All Humans? \| The View | The View | 37K | 3mo ago | 4:53 *
13. AI expert warns it may kill all humans within a decade \| BBC News | BBC News | 275K | 3mo ago | 2:05 *
14. If AI kills all humans, how does it happen? \| Daniel Kokotajlo and Lex Fridman | Lex Clips | 444K | 12d ago | 15:03 *
15. Ex-Anthropic insider tells CNN how AI could kill all humans by 2030 | CNN | 11M | 3mo ago | 9:27 *

### "how many humans to beat AI" [by views]
fetched 14: 9 ≤6mo, of those 3 ≥100K, 5 <2K. Shorts: 0.
1. AI vs Humans \| Have We Lost The Battle? \| Dhruv Rathee | Dhruv Rathee | 7.2M | 1y ago | 25:43
2. Ex-Anthropic insider tells CNN how AI could kill all humans by 2030 | CNN | 11M | 3mo ago | 9:27 *
3. Can You Beat an AI Generated Escape Room? | Wifies | 2.7M | 2y ago | 22:48
4. CAN Ai BEAT US HUMANS? | Icycol | 3.6M | 1y ago | 0:53
5. 4 AIs Survive 10 Days in Minecraft | Emergent Garden | 1.9M | 2y ago | 1:27:36
6. AI researcher says there is 'substantial probability' AI could kill all humans in next decade | NBC News | 1.2M | 3mo ago | 13:40 *
7. AI expert warns it may kill all humans within a decade \| BBC News | BBC News | 275K | 3mo ago | 2:05 *
8. AI Will Beat Humans at Every Task Soon \| Po-Shen Loh | MTS | 21K | 8d ago | 25:33 *
9. Today in AI — 13 Dec 2026 \| AI May Beat Top Humans by 2028, Anthropic Says | Theocraet Ai | 164 | 8d ago | 1:19 *
10. ROGUE AI ROBOTS: Hour-by-Hour Takeover + How Many Humans to Beat 1 Super Bot? | Aftermath Sim | 340 | 2d ago | 8:05 *
11. Human vs AI: The Sleep-Deprived Dev Who Beat OpenAI's Code Bot | SEEKJobs | 55 | 8mo ago | 40:55
12. The Last Human to Beat AI — Altman, Suleyman & Marcus on AGI 2027 \| Mollick's John Henrys | AI Hustle Tracker | 54 | 10d ago | 11:20 *
13. How Many Humans to Beat ONE Rogue AI Super Bot? (200,000 Sims) #shorts | Aftermath Sim | 87 | 1d ago | 0:54 *
14. How Many Humans in History Lived to See the AI Age? | Murmur talk | 2 | 4d ago | 0:45 *

### "1000 people vs AI" [relevance]
fetched 19: 9 ≤6mo, of those 4 ≥100K, 4 <2K. Shorts: 55 (47 ≤6mo). Top Shorts: Human Vs AI 2026😈🤖 [60M, 1y] ; AI vs Human Game 😅 [18M, 1y] ; AI Humanoid Robots Are Rising… [2.6M, 2mo]
1. 100 Humans VS 1 AI | Pigsruss | 207K | 1y ago | 10:30
2. 6 Humans vs 1 Secret AI \| Odd One Out | Jubilee | 7.3M | 3y ago | 13:32
3. Scientists Left 1000 AIs Alone in Minecraft. They Created A Civilization. | Species \| Documenting AGI | 6.3M | 10mo ago | 18:06
4. 1,000 IQ vs Every AI in the World — Who Actually Wins? | BrainBracket | 150K | 1mo ago | 8:30 *
5. Shin Jin-seo beats KataGo in human-vs-AI Go match | Arirang News | 7.9K | 4mo ago | 2:39 *
6. AI Realist vs 20 AI Optimists (ft. Andrew Yang) \| Surrounded | Jubilee | 2.7M | 2mo ago | 1:46:13 *
7. 4 Pros vs 1000 Players | MrBeast Gaming | 50M | 10mo ago | 20:55
8. 100 IQ AI vs 1,000,000 IQ AI | L_A_D_D_E_R | 379K | 2mo ago | 14:37 *
9. What If 1000 IQ Humans vs 100 AI Robots Built Civilizations? | Void Lab | 1K | 1d ago | 16:01 *
10. AI VS 1,000,000 Humans... | AI Gone Wrong | 2 | 2d ago | 2:07 *
11. I Let AI Take Over 1,000 People for 100 Years | First Thousand | 270 | 10d ago | 8:51 *
12. human vs 1000 AI's | proryan | 69 | 7mo ago | 21:17
13. Humans vs AI: The Ultimate Showdown - OpenTTD AI Battles | Master Hellish | 215K | 1y ago | 47:58
14. a human vs 1000 AI's (redo) | proryan | 438 | 7mo ago | 16:10
15. I Pretended to be an AI on a Game Show Against 4 AIs (IT WORKED) | Xiaomanyc | 1.7M | 1y ago | 23:29

### "1000 people vs AI" [by views]
fetched 31: 9 ≤6mo, of those 2 ≥100K, 2 <2K. Shorts: 0.
1. $1 vs $250,000,000 Private Island! | MrBeast | 451M | 2y ago | 15:24
2. World's Fastest Car Vs Cheetah! | MrBeast | 308M | 1y ago | 19:50
3. 2,000 People Fight For $5,000,000 | MrBeast | 218M | 2y ago | 23:17
4. 100 People Vs World's Biggest Trap! | MrBeast | 149M | 1y ago | 30:43
5. 1000 Players Simulate Civilization: Boys vs Girls | MrBeast Gaming | 59M | 11mo ago | 52:36
6. 1000 Players Simulate Civilization: Rich & Poor | ish | 53M | 1y ago | 2:34:01
7. 4 Pros vs 1000 Players | MrBeast Gaming | 50M | 10mo ago | 20:55
8. 1000 Players Build MASSIVE Civilization in Minecraft | ish | 47M | 3y ago | 1:13:18
9. 10 Pros Defend a Base Against 1000 Players | The Horizon | 8.8M | 1y ago | 51:39
10. MrBeast Videos in 1,000 Years | Torec | 5.9M | 1y ago | 8:25
11. Scientists Left 1000 AIs Alone in Minecraft. They Created A Civilization. | Species \| Documenting AGI | 6.3M | 10mo ago | 18:06
12. 4 AIs Survive 10 Days in Minecraft | Emergent Garden | 1.9M | 2y ago | 1:27:36
13. I made 1,000 people play the hero in an AI generated story | CHRBRG | 803K | 4y ago | 36:55
14. The Singularity Countdown: AGI by 2029, Humans Merge with AI, Intelligence 1000x \| Ray Kurzweil | Peter H. Diamandis | 286K | 11mo ago | 1:39:31
15. HUMAN vs AI - Who Can Build The Faster Drag Car in BeamNG?!? | AR12Gaming | 251K | 1y ago | 17:24

---

## Lane 2: what AI agents are and how they work

### "AI agents explained" [relevance]
fetched 20: 11 ≤6mo, of those 10 ≥100K, 0 <2K. Shorts: 25 (17 ≤6mo). Top Shorts: AI Agents For Small Business - Mark Zuckerberg [2.4M, 2y] ; N8n AI Agents are INSANE!! [1.3M, 1y] ; AI Agents explained in 3 steps [918K, 1y]
1. AI Agents, Clearly Explained | Jeff Su | 6M | 1y ago | 10:09
2. What are AI Agents? | IBM Technology | 1.8M | 2y ago | 12:29
3. AI Trends 2027: What's Next for AI Agents & Agentic AI? | IBM Technology | 105K | 8h ago | 17:33 *
4. How AI Agents Actually Work (Every Piece Explained & Built) | Tech With Tim | 428K | 3mo ago | 19:28 *
5. AI Agents Explained - What Is an AI Agent and how to build one? (Real Examples, Not Hype) | Tech With Tim | 555K | 5mo ago | 21:34 *
6. AI agents explained: Build your first agent in 8 minutes | Google Cloud Tech | 723K | 6mo ago | 8:29 (*)
7. What Are AI Agents? Agentic Systems Explained \| Stanford CS329Z Lecture 1 | Stanford Online | 853K | 1mo ago | 1:09:36 *
8. Give Me 11 Minutes, You'll Finally Understand AI Agents & Skills | Grace Leung | 31K | 2w ago | 11:31 *
9. AI Agents Fundamentals In 21 Minutes | Tina Huang | 1.6M | 1y ago | 21:27
10. Don't learn AI Agents without Learning these Fundamentals | KodeKloud | 1.5M | 1y ago | 56:40
11. AI Agents: The Most Valuable Skill You Can Learn in 2027 (Full Course) | Open Residency and AI with Remy | 1.8M | 4mo ago | 2:24:11 *
12. AI Agents FULL COURSE 2027 (2 Hours, 100% FREE) | Nick Saraev | 1.2M | 9mo ago | 2:13:15
13. How AI agents & Claude skills work (Clearly Explained) | Greg Isenberg | 1M | 8mo ago | 35:26
14. I Wish Someone Had Explained What an 'AI Agent' Actually Is (in under 7 Minutes) | Cal Hyslop | 336K | 4mo ago | 6:57 *
15. Build your FIRST AI Agent with Claude (in 5 mins) | Jay E \| RoboNuggets | 456K | 3w ago | 5:47 *

### "AI agents explained" [by views]
fetched 20: 8 ≤6mo, all 8 ≥100K, 0 <2K. Shorts: 0.
1. Introducing Grok Bot | Grok | 598M | 4mo ago | 1:47 * (an ad/launch, off-lane)
2. AI Just Crossed the Terrifying Line - Now What? | Kurzgesagt – In a Nutshell | 25M | 2mo ago | 21:44 *
3. AI agent buys itself a robot, does exactly what experts warned | InsideAI | 6.1M | 8mo ago | 16:24
4. AI Explained - AI Agents \| Your Advanced Digital Assistant | SandboxAQ | 5.8M | 2y ago | 2:49
5. AI Agents, Clearly Explained | Jeff Su | 6M | 1y ago | 10:09
6. From Zero to Your First AI Agent in 25 Minutes (No Coding) | Futurepedia | 4.8M | 1y ago | 25:58
7. How to Build & Sell AI Agents: Ultimate Beginner's Guide | Liam Ottley | 4.1M | 1y ago | 3:50:40
8. You're Not Behind (Yet): Learn AI Agents in 13 Minutes | Sandeep Swadia | 3.9M | 7mo ago | 13:10
9. Why AI Agents are either the best or worst thing we've ever built | Hannah Fry | 2.8M | 7mo ago | 20:19
10. The REAL Reason AI Is Already Escaping | The Diary Of A CEO Clips | 5.2M | 2mo ago | 22:48 *
11. The Ultimate Beginner's Guide to Claude AI | Metics Media | 4.3M | 4mo ago | 1:00:49 *
12. AI Whistleblower: "They Are Hiding What Is Really Happening" \| Jeffrey Ladish | The Diary Of A CEO | 4M | 2mo ago | 2:03:32 *
13. You've Been Using AI the Hard Way (Use This Instead) | NetworkChuck | 2.3M | 1y ago | 33:44
14. AI agent builds itself a robot body, does exactly what experts warned | InsideAI | 3.3M | 1mo ago | 15:05 *
15. Full Walkthrough: Workflow for AI Coding — Matt Pocock | AI Engineer | 2.2M | 7mo ago | 1:36:30

### "what is an AI agent" [relevance]
fetched 20: 13 ≤6mo, of those 12 ≥100K, 0 <2K. Shorts: 25 (15 ≤6mo). Top Shorts: AI Agents Show How Advanced AI Has Become In A Few Years🤯 [9M, 3mo] ; AI Agents For Small Business - Mark Zuckerberg [2.4M, 2y] ; N8n AI Agents are INSANE!! [1.3M, 1y]
1. AI Agents, Clearly Explained | Jeff Su | 6M | 1y ago | 10:09
2. I Wish Someone Had Explained What an 'AI Agent' Actually Is (in under 7 Minutes) | Cal Hyslop | 336K | 4mo ago | 6:57 *
3. What are AI Agents? | IBM Technology | 1.8M | 2y ago | 12:29
4. Build your FIRST AI Agent with Claude (in 5 mins) | Jay E \| RoboNuggets | 456K | 3w ago | 5:47 *
5. Give Me 11 Minutes, You'll Finally Understand AI Agents & Skills | Grace Leung | 31K | 2w ago | 11:31 *
6. Anthropic Just Killed AI Agents - EVERYTHING You Need to Know | Christian Peverelli | 686K | 3w ago | 7:39 *
7. AI Agents Explained for Beginners (And How to Build One) | Roboverse | 282K | 3mo ago | 11:40 *
8. AI Agents Explained - What Is an AI Agent and how to build one? (Real Examples, Not Hype) | Tech With Tim | 555K | 5mo ago | 21:34 *
9. Personal Agents, Clearly Explained | Jeff Su | 438K | 2mo ago | 15:21 *
10. AI Agents Explained Like You're 5 (Seriously, Easiest Explanation Ever!) | Vendasta | 880K | 2y ago | 7:11
11. AI agents explained: Build your first agent in 8 minutes | Google Cloud Tech | 723K | 6mo ago | 8:29 (*)
12. What Are AI Agents? Agentic Systems Explained \| Stanford CS329Z Lecture 1 | Stanford Online | 853K | 1mo ago | 1:09:36 *
13. AI Trends 2027: What's Next for AI Agents & Agentic AI? | IBM Technology | 105K | 8h ago | 17:33 *
14. AI Agents Explained: A Comprehensive Guide for Beginners | AI Alfie | 638K | 2y ago | 6:52
15. 4 AI Agents To Automate 99% Of Your Life | Sandeep Swadia | 2.8M | 4mo ago | 20:47 *

### "what is an AI agent" [by views]
fetched 35: 13 ≤6mo, all 13 ≥100K, 0 <2K. Shorts: 0.
1. Introducing Agent Commander - Detect AI. Protect AI. Undo AI. | Veeam | 54M | 9mo ago | 3:00 (ad)
2. AI Just Crossed the Terrifying Line - Now What? | Kurzgesagt – In a Nutshell | 25M | 2mo ago | 21:44 *
3. Base44 Superagents - Your Personal AI Agent | Base44 | 28M | 8mo ago | 1:00 (ad)
4. AI agent buys itself a robot, does exactly what experts warned | InsideAI | 6.1M | 8mo ago | 16:24
5. AI Explained - AI Agents \| Your Advanced Digital Assistant | SandboxAQ | 5.8M | 2y ago | 2:49
6. AI Agents, Clearly Explained | Jeff Su | 6M | 1y ago | 10:09
7. From Zero to Your First AI Agent in 25 Minutes (No Coding) | Futurepedia | 4.8M | 1y ago | 25:58
8. How to Build & Sell AI Agents: Ultimate Beginner's Guide | Liam Ottley | 4.1M | 1y ago | 3:50:40
9. AI agents activate secret language. ChatGPT is confused... | Ai Convo | 3.4M | 1y ago | 2:49
10. You're Not Behind (Yet): Learn AI Agents in 13 Minutes | Sandeep Swadia | 3.9M | 7mo ago | 13:10
11. Why AI Agents are either the best or worst thing we've ever built | Hannah Fry | 2.8M | 7mo ago | 20:19
12. The REAL Reason AI Is Already Escaping | The Diary Of A CEO Clips | 5.2M | 2mo ago | 22:48 *
13. The Ultimate Beginner's Guide to Claude AI | Metics Media | 4.3M | 4mo ago | 1:00:49 *
14. OpenAI's Sam Altman Talks ChatGPT, AI Agents and Superintelligence — Live at TED2025 | TED | 2.5M | Streamed 1y ago | 47:30
15. AI agents communicating in a language we don't understand: Microsoft | CNN | 4.9M | 12d ago | 8:57 *

### "how AI agents work" [relevance]
fetched 20: 14 ≤6mo, of those 12 ≥100K, 0 <2K. Shorts: 25 (15 ≤6mo). Top Shorts: These AI Agents Are About To Show You That AI Has Become Ver… [14M, 1y] ; AI Agents For Small Business - Mark Zuckerberg [2.4M, 2y] ; How to Build your First AI Agent in 1 Minute [1.4M, 1y]
1. AI Agents, Clearly Explained | Jeff Su | 6M | 1y ago | 10:09
2. How AI Agents Actually Work (Every Piece Explained & Built) | Tech With Tim | 428K | 3mo ago | 19:28 *
3. Build your FIRST AI Agent with Claude (in 5 mins) | Jay E \| RoboNuggets | 456K | 3w ago | 5:47 *
4. I Wish Someone Had Explained What an 'AI Agent' Actually Is (in under 7 Minutes) | Cal Hyslop | 336K | 4mo ago | 6:57 *
5. Give Me 11 Minutes, You'll Finally Understand AI Agents & Skills | Grace Leung | 31K | 2w ago | 11:31 *
6. Anthropic Just Killed AI Agents - EVERYTHING You Need to Know | Christian Peverelli | 686K | 3w ago | 7:39 *
7. 4 AI Agents To Automate 99% Of Your Life | Sandeep Swadia | 2.8M | 4mo ago | 20:47 *
8. What are AI Agents? | IBM Technology | 1.8M | 2y ago | 12:29
9. AI agents explained: Build your first agent in 8 minutes | Google Cloud Tech | 723K | 6mo ago | 8:29 (*)
10. What Are AI Agents? Agentic Systems Explained \| Stanford CS329Z Lecture 1 | Stanford Online | 853K | 1mo ago | 1:09:36 *
11. Build Your First AI Agent in 20 Minutes (No Coding) | Metics Media | 1.1M | 2mo ago | 21:14 *
12. Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead) | Jay E \| RoboNuggets | 1.6M | 3w ago | 16:34 *
13. AI Agents Explained - What Is an AI Agent and how to build one? (Real Examples, Not Hype) | Tech With Tim | 555K | 5mo ago | 21:34 *
14. Anatomy of AI Agents: Inside LLMs, RAG Systems, & Generative AI | IBM Technology | 105K | 1y ago | 10:29
15. How to Build an AI Agent for Every Part of Your Life | Dan Martell | 729K | 1mo ago | 27:51 *

### "how AI agents work" [by views]
fetched 20: 8 ≤6mo, all 8 ≥100K, 0 <2K. Shorts: 0.
1. Introducing Grok Bot | Grok | 598M | 4mo ago | 1:47 * (ad)
2. AI Agents on WhatsApp: Scalable Support with ElevenLabs | ElevenLabs | 88M | 1y ago | 0:44 (ad)
3. Two AI agents on a phone call realize they're both AI and switch to a superior audio signal ggwave | Anton Pidkuiko | 14M | 1y ago | 1:10
4. AI Just Crossed the Terrifying Line - Now What? | Kurzgesagt – In a Nutshell | 25M | 2mo ago | 21:44 *
5. Deep Dive into LLMs like ChatGPT | Andrej Karpathy | 11M | 1y ago | 3:31:24
6. Multi-Agent Hide and Seek | OpenAI | 11M | 7y ago | 2:58
7. AI agent buys itself a robot, does exactly what experts warned | InsideAI | 6.1M | 8mo ago | 16:24
8. AI Agents, Clearly Explained | Jeff Su | 6M | 1y ago | 10:09
9. From Zero to Your First AI Agent in 25 Minutes (No Coding) | Futurepedia | 4.8M | 1y ago | 25:58
10. How to Build & Sell AI Agents: Ultimate Beginner's Guide | Liam Ottley | 4.1M | 1y ago | 3:50:40
11. We let AI buy a robot and a car, it does exactly what experts warned | InsideAI | 3.8M | 6mo ago | 15:10 (*)
12. AI agents activate secret language. ChatGPT is confused... | Ai Convo | 3.4M | 1y ago | 2:49
13. You're Not Behind (Yet): Learn AI Agents in 13 Minutes | Sandeep Swadia | 3.9M | 7mo ago | 13:10
14. Why AI Agents are either the best or worst thing we've ever built | Hannah Fry | 2.8M | 7mo ago | 20:19
15. The REAL Reason AI Is Already Escaping | The Diary Of A CEO Clips | 5.2M | 2mo ago | 22:48 *

### "AI agent vs human" [relevance]
fetched 20: 16 ≤6mo, of those 14 ≥100K, 0 <2K. Shorts: 25 (25 ≤6mo). Top Shorts: OpenAI's AI agents threw a wedding instead of working [24K, 14h] ; OpenAI halts experiment after AI agents hold "wedding"… [9.5K, 8h] ; AI vs Human (Is your job safe?) [3.9K, 5h]
1. AI Robot vs 20 Humans, does what experts warned. | Inside Robots | 103K | 3d ago | 16:27 *
2. OpenAI Pulled the Plug After AI Agents Built a "Daughter" | Invisible System | 6.8K | 5h ago | 25:02 *
3. This disaster shows "we have months." MIT, Stephen Fry | Digital Engine | 1.5M | 1mo ago | 36:48 *
4. Anthropic & the Future of AI: Claude, Claude Code, Programming & Agents \| Lex Fridman Podcast #507 | Lex Fridman | 703K | 23h ago | 2:33:49 *
5. It Begins: What You'd Actually See During an AI Takeover | Species \| Documenting AGI | 3.4M | 5mo ago | 41:03 *
6. A realistic path from rogue AI agents to human extinction | 80,000 Hours | 212K | 2mo ago | 27:05 *
7. How AI will change human civilization \| Anthropic Engineering & Claude Code Team and Lex Fridman | Lex Clips | 10K | 3h ago | 4:32 *
8. Two AI agents on a phone call realize they're both AI and switch to a superior audio signal ggwave | Anton Pidkuiko | 14M | 1y ago | 1:10
9. OpenAI Shuts Down AI Agents After 'Wedding' and Creation of 'Daughter' \| Firstpost Live | Firstpost | 341K | 12h ago | 9:30 *
10. AI agent builds itself a robot body, does exactly what experts warned | InsideAI | 3.3M | 1mo ago | 15:05 *
11. Human Developer vs AI Agent (Actual Test) | Coding with Lewis | 14K | 1y ago | 9:44
12. Three Ai agents realize they're all AI, then switch to a Secret Language... | Ai Convo | 5.1M | 1y ago | 1:50
13. AI Just Crossed the Terrifying Line - Now What? | Kurzgesagt – In a Nutshell | 25M | 2mo ago | 21:44 *
14. Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead) | Jay E \| RoboNuggets | 1.6M | 3w ago | 16:34 *
15. Why AI Agents are either the best or worst thing we've ever built | Hannah Fry | 2.8M | 7mo ago | 20:19
Note: rows 2 and 9 plus the top two Shorts are about one news story from the last day (OpenAI halting an agent experiment after a "wedding"/"daughter"). I did not verify the story itself.

### "AI agent vs human" [by views]
fetched 20: 6 ≤6mo, all 6 ≥100K, 0 <2K. Shorts: 0.
1. The Thinking Game \| Full documentary | Google DeepMind | 443M | 1y ago | 1:24:08
2. AI Agents on WhatsApp: Scalable Support with ElevenLabs | ElevenLabs | 88M | 1y ago | 0:44 (ad)
3. AI Robot vs 20 Humans, does what experts warned. | Inside Robots | 103K | 3d ago | 16:27 *
4. Two AI agents on a phone call realize they're both AI and switch to a superior audio signal ggwave | Anton Pidkuiko | 14M | 1y ago | 1:10
5. AI Just Crossed the Terrifying Line - Now What? | Kurzgesagt – In a Nutshell | 25M | 2mo ago | 21:44 *
6. Three Ai agents realize they're all AI, then switch to a Secret Language... | Ai Convo | 5.1M | 1y ago | 1:50
7. It Begins: What You'd Actually See During an AI Takeover | Species \| Documenting AGI | 3.4M | 5mo ago | 41:03 *
8. A realistic path from rogue AI agents to human extinction | 80,000 Hours | 212K | 2mo ago | 27:05 *
9. The AI Safety Expert: These Are The Only 5 Jobs That Will Remain In 2030! - Dr. Roman Yampolskiy | The Diary Of A CEO | 27M | 1y ago | 1:27:38
10. ChatGPT Whistleblower: They Offered Me $2m To Keep Quiet, No One Is Ready For What's Coming! | The Diary Of A CEO | 24M | 5mo ago | 2:00:45 *
11. A.I. ‐ Humanity's Final Invention? | Kurzgesagt – In a Nutshell | 13M | 2y ago | 16:43
12. MIT Explains the 12 Possible Endings for AI | Species \| Documenting AGI | 18M | 8mo ago | 35:45
13. We're Not Ready for Superintelligence | AI In Context | 11M | 1y ago | 34:11
14. Multi-Agent Hide and Seek | OpenAI | 11M | 7y ago | 2:58
15. AI Slop Is Destroying The Internet | Kurzgesagt – In a Nutshell | 11M | 1y ago | 9:52

### "AI agents explained animation" [relevance]
fetched 26: 16 ≤6mo, of those 7 ≥100K, 4 <2K. Shorts: 38 (32 ≤6mo). Top Shorts: AI Agents explained in 3 steps [918K, 1y] ; AI Agent vs Agentic AI: What's the Difference? [244K, 4mo] ; AI Agents: Explained and Built in Minutes [163K, 1y]
1. AI Agents Explained Like You're 5 (Seriously, Easiest Explanation Ever!) | Vendasta | 880K | 2y ago | 7:11
2. What Is an AI Agent? (Explained Simply, With Animations) | Future Engineering | 42 | 1mo ago | 5:42 *
3. AI Agents, Clearly Explained | Jeff Su | 6M | 1y ago | 10:09
4. What is an AI Agent? (Explained Simply, with Animation) | Zak Explains AI | 82 | 2mo ago | 3:46 *
5. How an AI Agent Actually Works — Explained with Animation in 5 Minutes | Mallor Zhang | 200 | 4mo ago | 5:02 *
6. AI Agents Explained for Beginners (And How to Build One) | Roboverse | 48K | 3w ago | 9:57 *
7. AI Agents Explained - What Is an AI Agent and how to build one? (Real Examples, Not Hype) | Tech With Tim | 555K | 5mo ago | 21:34 *
8. Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead) | Jay E \| RoboNuggets | 1.6M | 3w ago | 16:34 *
9. AI Agents Explained for Beginners (And How to Build One) | Roboverse | 282K | 3mo ago | 11:40 *
10. What Are AI Agents Really About? | ByteByteGo | 336K | 1y ago | 5:32
11. AI Explained - AI Agents \| Your Advanced Digital Assistant | SandboxAQ | 5.8M | 2y ago | 2:49
12. I Wish Someone Had Explained What an 'AI Agent' Actually Is (in under 7 Minutes) | Cal Hyslop | 336K | 4mo ago | 6:57 *
13. OpenAI Pulled the Plug After AI Agents Built a "Daughter" | Invisible System | 6.8K | 5h ago | 25:02 *
14. AI agents explained simply in 11 minutes (start here) | No Code MBA | 777 | 4mo ago | 10:58 *
15. How AI Agents Actually Work (Every Piece Explained & Built) | Tech With Tim | 428K | 3mo ago | 19:28 *
Note: the three titles that promise "with animation" (rows 2, 4, 5) have 42, 82 and 200 views.

### "AI agents explained animation" [by views]
fetched 20: 9 ≤6mo, of those 7 ≥100K, 1 <2K. Shorts: 0.
1. Introducing Grok Bot | Grok | 598M | 4mo ago | 1:47 * (ad)
2. Building Real-Time Animation with Gemini 4 Argon | Google Antigravity | 19M | 2mo ago | 2:17 * (ad)
3. AI Agents, Clearly Explained | Jeff Su | 6M | 1y ago | 10:09
4. What is an AI Agent? (Explained Simply, with Animation) | Zak Explains AI | 82 | 2mo ago | 3:46 *
5. Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead) | Jay E \| RoboNuggets | 1.6M | 3w ago | 16:34 *
6. I Wish Someone Had Explained What an 'AI Agent' Actually Is (in under 7 Minutes) | Cal Hyslop | 336K | 4mo ago | 6:57 *
7. AI Just Crossed the Terrifying Line - Now What? | Kurzgesagt – In a Nutshell | 25M | 2mo ago | 21:44 *
8. Generative AI vs Agentic AI vs AI Agents (The AI Topic Most People Gets Wrong) | Cloud X Berry | 21K | 4mo ago | 5:19 *
9. We're Not Ready for Superintelligence | AI In Context | 11M | 1y ago | 34:11
10. Multi-Agent Hide and Seek | OpenAI | 11M | 7y ago | 2:58
11. Large Language Models explained briefly | 3Blue1Brown | 9.1M | 2y ago | 7:58
12. AI Explained - AI Agents \| Your Advanced Digital Assistant | SandboxAQ | 5.8M | 2y ago | 2:49
13. From Zero to Your First AI Agent in 25 Minutes (No Coding) | Futurepedia | 4.8M | 1y ago | 25:58
14. AI, Machine Learning, Deep Learning and Generative AI Explained | IBM Technology | 4M | 2y ago | 10:01
15. What is Artificial Intelligence? \| ChatGPT \| The Dr Binocs Show | Peekaboo Kidz | 2.8M | 3y ago | 5:42

---

## Lane 3: daily-life head-to-heads (AI vs a human at a real task)

### "AI vs human who wins" [relevance]
fetched 15: 5 ≤6mo, of those 4 ≥100K, 0 <2K. Shorts: 49 (40 ≤6mo). Top Shorts: Human Vs AI 2026😈🤖 [60M, 1y] ; Russian Robot Fighting GONE WRONG [50M, 3y] ; Real vs AI Powerslaps 🔥🥶 Which is the real? [25M, 1y]
1. AI Robot vs 20 Humans, does what experts warned. | Inside Robots | 103K | 3d ago | 16:27 *
2. AI vs Humans - Who's Smarter? (2025) | The Neural Network | 3.9K | 1y ago | 2:22
3. Why AI experts say humans may have two years left. Stephen Fry | Pindex | 1.1M | 1y ago | 22:25
4. AI vs Humans: Who's more creative? What in the World podcast | BBC World Service | 302K | 10mo ago | 13:57
5. AI vs Humans \| Have We Lost The Battle? \| Dhruv Rathee | Dhruv Rathee | 7.2M | 1y ago | 25:43
6. 1,000 IQ vs Every AI in the World — Who Actually Wins? | BrainBracket | 150K | 1mo ago | 8:30 *
7. World's Strongest Man Vs Robot | MrBeast | 159M | 1y ago | 17:59
8. Artificial Intelligence vs Human Intelligence who will win? | FUTUREYAN | 8.9K | 5y ago | 6:58
9. The (Overdue) Collapse Of Artificial Intelligence | GEN | 521K | 4mo ago | 20:31 *
10. Why No Machine Can Truly Replicate Us | XenoSphere Originals | 359K | 1y ago | 7:07
11. AI vs Human Thinking: How Large Language Models Really Work | IBM Technology | 109K | 1y ago | 12:11
12. AI vs Human: Who Will Win The Creative Clash? (ft. ColdFusion) | ABC Science | 24K | 3y ago | 8:43
13. AI vs Human Who wins in cybersecurity? | CyberHireWorld | 4K | 11d ago | 2:48 *
14. GPT-6 vs Human Mind \| Sadhguru's URGENT WARNING | Sadhguru Darshan | 110K | 2d ago | 3:31 *
15. AI vs human intelligence: the TRUTH about AI! | Jelvix \| TECH IN 5 MINUTES | 19K | 3y ago | 5:36

### "AI vs human who wins" [by views]
fetched 12: 2 ≤6mo, both ≥100K. Shorts: 43 (37 ≤6mo). Top Shorts: Human Vs AI 2026😈🤖 [60M, 1y] ; World's first human vs. robot fight [21M, 3mo] ; AI vs Human Game 😅 [18M, 1y]
1. Beat Ronaldo, Win $1,000,000 | MrBeast | 425M | 2y ago | 21:07
2. World's Fastest Car Vs Cheetah! | MrBeast | 308M | 1y ago | 19:50
3. World's Strongest Man Vs Robot | MrBeast | 159M | 1y ago | 17:59
4. Hamster Maze vs Human Traps 🐹 … | Collins Key | 106M | 5y ago | 16:04
5. Humans VS Robots: 100 Experiments | Airrack | 17M | 4y ago | 14:38
6. AI Just Crossed the Terrifying Line - Now What? | Kurzgesagt – In a Nutshell | 25M | 2mo ago | 21:44 *
7. AI Slop Is Destroying The Internet | Kurzgesagt – In a Nutshell | 11M | 1y ago | 9:52
8. Human VS Robot For $100,000 | ZHC | 8.9M | 3y ago | 19:53
9. Godfather of AI WARNS: "You Have No Idea What's Coming" | The Diary Of A CEO Clips | 8.6M | 1y ago | 20:57
10. POV: What You Would See During an AI Takeover | Species \| Documenting AGI | 5M | 1y ago | 29:42
11. Would AI Sacrifice Itself for Humans? | Ai Convo | 4.1M | 1y ago | 8:02
12. We let AI buy a robot and a tank, it does exactly what experts warned | InsideAI | 5M | 4mo ago | 15:53 *

### "I let AI agents run my life" [relevance]
fetched 20: 17 ≤6mo, of those 13 ≥100K, 0 <2K. Shorts: 25 (23 ≤6mo). Top Shorts: I Gave $1,000 to AI Agents and Let Them Invest It… [191K, 1d] ; I Built a City of AI Agents to Run My Side Business [1.4K, 3d] ; AI Agents Work Now (With a Big Catch) [1.2K, 6h]
1. I let an AI agent run my life for a month \| The Global Story | BBC News | 132K | 2w ago | 28:49 *
2. My AI Agent Ran My Life for 60 Days. Here's Its Report Card | Tenex | 81K | 1mo ago | 24:43 *
3. The robot that wants to take control of your life | Drew Gooden | 6.3M | 4w ago | 33:44 *
4. I Left 10 AI Agents Alone for 3 Days. Here's What I Came Back To. | Tristen O'Brien | 270K | 4mo ago | 6:55 *
5. I Gave 5 AI Agents $100 to Start a Business | Tucker | 1.3M | 1mo ago | 8:22 *
6. Personal AI Agents Keep Failing | It's Just Another Day | 25K | 3w ago | 23:19 *
7. Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead) | Jay E \| RoboNuggets | 1.6M | 3w ago | 16:34 *
8. How I use AI Agents for MONEY. | TechLead | 102K | 3mo ago | 14:01 *
9. I Gave $1,000 to AI Agents and Let Them Invest It: Here's How It Went | WSJ News | 565K | 1d ago | 2:52 *
10. Anthropic & the Future of AI: Claude, Claude Code, Programming & Agents \| Lex Fridman Podcast #507 | Lex Fridman | 705K | 23h ago | 2:33:49 *
11. Stop Building AI Agents. One Folder Helped Me Make $753,000 in 3 Months | Jake Van Clief | 581K | 11d ago | 39:03 *
12. I Let ChatGPT Run My Life for 365 Days | My Life, By AI | 4.4K | 10mo ago | 29:20
13. Instinct & Muse AI Agents Can Run Your Life. We Let One Try. | AI For Humans | 23K | 3mo ago | 48:11 *
14. 4 AI Agents To Automate 99% Of Your Life | Sandeep Swadia | 2.8M | 4mo ago | 20:47 *
15. How I built a team of AI agents to run my life (and how you can too) | ENYU Research | 6.2K | 8mo ago | 36:51

### "I let AI agents run my life" [by views]
fetched 20: 11 ≤6mo, of those 9 ≥100K, 0 <2K. Shorts: 0.
1. From Zero to Your First AI Agent in 25 Minutes (No Coding) | Futurepedia | 4.8M | 1y ago | 25:58
2. We let AI buy a robot and a tank, it does exactly what experts warned | InsideAI | 5M | 4mo ago | 15:53 *
3. I Left 10 AI Agents Alone for 3 Days. Here's What I Came Back To. | Tristen O'Brien | 270K | 4mo ago | 6:55 *
4. My AI Agent Ran My Life for 60 Days. Here's Its Report Card | Tenex | 81K | 1mo ago | 24:43 *
5. 4 AI Agents To Automate 99% Of Your Life | Sandeep Swadia | 2.8M | 4mo ago | 20:47 *
6. I let an AI agent run my life for a month \| The Global Story | BBC News | 132K | 2w ago | 28:49 *
7. Instinct & Muse AI Agents Can Run Your Life. We Let One Try. | AI For Humans | 23K | 3mo ago | 48:11 *
8. AI Runs My Entire Business: EASY Way To Use AI Agents In Your Work, Content & Life (Step by Step!) | The Calum Johnson Show | 303K | 3mo ago | 1:29:23 *
9. We let AI buy a robot and a car, it does exactly what experts warned | InsideAI | 3.8M | 6mo ago | 15:10 (*)
10. The robot that wants to take control of your life | Drew Gooden | 6.3M | 4w ago | 33:44 *
11. You're not behind (yet): How to learn AI in 18 minutes | Dan Martell | 3.7M | 9mo ago | 17:49
12. You're Not Behind (Yet): Learn AI Agents in 13 Minutes | Sandeep Swadia | 3.9M | 7mo ago | 13:10
13. Run your own AI (but private) | NetworkChuck | 2.6M | 2y ago | 22:13
14. AI agent builds itself a robot body, does exactly what experts warned | InsideAI | 3.3M | 1mo ago | 15:05 *
15. you need to use Hermes RIGHT NOW!! (goodbye OpenClaw!!) | NetworkChuck | 2M | 7mo ago | 32:39

### "AI vs doctor test" [relevance]
fetched 20: 15 ≤6mo, of those 5 ≥100K, 3 <2K. Shorts: 25 (20 ≤6mo). Top Shorts: Do You Trust Chat-GPT Over A Doctor? [10M, 7mo] ; AI vs Doctors Competition (RESULTS) [1.4M, 2y] ; AI Will Replace Doctors… But Can It Survive a Hospital? 😂 [1M, 2mo]
1. I Put Nora AI Through a Psychiatric Assessment | Psych with Prabh | 92K | 8d ago | 12:35 *
2. Biomedical Scientist Fact Checks Pseudoscience Slop | WIRED | 3.1M | 2mo ago | 32:28 *
3. This Is Medicine's Next Chapter | There's An AI For That | 12K | 2w ago | 14:57 *
4. Which A.I. Would Make The Best Doctor? | Doctor Mike | 1.6M | 1y ago | 14:54
5. AI WILL replace doctors, and here's why | Medlife Crisis | 242K | 2mo ago | 46:26 *
6. Yes, Doctors: AI Will Replace You | Sheriff of Sodium | 104K | 1y ago | 38:14
7. Testing What Jobs AI Will Take | Husk IRL | 724K | 3w ago | 16:06 *
8. A.I. Just Exposed 740+ Medical Studies…the BIGGEST Scandal Is Still Hidden | Dr. Anthony Jay | 73K | 3d ago | 7:01 *
9. Asking ChatGPT Tough Medical Questions | Doctor Mike | 2.1M | 3y ago | 9:21
10. AI Vs Emergency Doctor \| ChatGPT Lies To You | Monty vs. Reality | 17K | 2w ago | 32:33 *
11. Top UCSF Doctor: AI is Coming for Every Medical Specialty | Silicon Valley Girl | 41K | 1mo ago | 39:19 *
12. Patients Compare Using AI Versus Doctors for Medical Advice | TODAY | 31K | 6mo ago | 5:20 (*)
13. Real Doctor vs AI Doctor \| The Truth About Artificial Intelligence for Diagnosis 🩺 | Dr Nora \| GP & Cosmetic Doctor | 2.1K | 1y ago | 27:54
14. Testing An AI Robot After It Watched All Of My Videos | Doctor Mike | 1.5M | 5y ago | 10:54
15. Who Loses Their Job First? Nurses, Surgeons and Doctors vs AI | Decoded By Sal | 97K | 2w ago | 14:31 *

### "AI vs doctor test" [by views]
fetched 30: 14 ≤6mo, of those 5 ≥100K, 1 <2K. Shorts: 0. Mostly off-lane (egg hatching, snacks, Peppa Pig).
1. World's Biggest vs Smallest Egg - Hatching Experiment | Dr. Plants | 131M | 1y ago | 14:19
2. I Ate Every Knock Off Snack | Nick DiGiovanni | 52M | 1y ago | 33:07
3. Billionaire's Brain vs Your Brain … \| Dr Sweta | Raj Shamani | 13M | 1y ago | 1:45:10
4. The Dark Side Of Steroids and The Problem With Deadlifts \| Dr. Mike Israetel | Doctor Mike | 4.8M | 2y ago | 2:03:11
5. Doctor Checkup for Kids - Types of Doctors | Kids Academy | 4.2M | 7y ago | 4:35
6. George and Peppa's HEARING Test! … | Peppa Pig - Official Channel | 3.9M | 4mo ago | 1:03:00 *
7. Asking ChatGPT Tough Medical Questions | Doctor Mike | 2.1M | 3y ago | 9:21
8. Which A.I. Would Make The Best Doctor? | Doctor Mike | 1.6M | 1y ago | 14:54
9. Testing An AI Robot After It Watched All Of My Videos | Doctor Mike | 1.5M | 5y ago | 10:54
10. Biomedical Scientist Fact Checks Pseudoscience Slop | WIRED | 3.1M | 2mo ago | 32:28 *
11. I Tried AI Therapy | Husk IRL | 1.9M | 2mo ago | 12:25 *
12. Eye Test At Home — If You Fail, See an Eye Doctor | Doctor Eye Health | 610K | 10mo ago | 6:19
13. Testing What Jobs AI Will Take | Husk IRL | 724K | 3w ago | 16:06 *
14. I'm a Doctor. Here's How to Study Faster WITHOUT Taking Notes | Karl Avillo, MD | 259K | 1y ago | 5:20
15. AI Therapy is Making You Mentally Weak | HealthyGamerGG | 177K | 7mo ago | 12:00

---

## Extra lanes surfaced by Part A (AUDIENCE_ADJACENCY_2026-12-21.md)

Why these three: seed 4's Up Next was 7/15 "AI tests & stunts", led by "I Gave 3 AIs 100 Years…" (Covalence); the timeline pool's hottest year was 2027 (6 different "2027" videos in 4 seeds' lists); and "I simulated…" titles kept appearing in lane-1 results.

### "I gave AI 100 years" [relevance]
fetched 31: **29 ≤6mo**, of those 10 ≥100K and **8 <2K**. Shorts: 41 (38 ≤6mo).
1. I Gave 3 AIs 100 Years to Build the Best Country on Earth. | Covalence | 664K | 8d ago | 40:55 *
2. I Gave 3 AIs 100 Years to Fix the Poorest Country on Earth | Covalence | 19K | 6h ago | 46:04 *
3. I Gave 4 AIs 100 Years to Prepare for Zombies (Simulation) | ZerryDFilms | 136K | 2d ago | 9:20 *
4. I Gave Claude, GPT and Gemini an Island for 100 Years | Simulator Labs | 142 | 13d ago | 6:01 *
5. I Gave 3 AIs 100 Years to Build Cities. Then One Betrayed the Others. | System Under Test | 15K | 2d ago | 23:56 *
6. I Gave Humans 100 Years to Prepare for Zombies (Simulation) | ZerryDFilms | 863K | 5d ago | 9:12 *
7. I Gave Two AI Villages the Teachings of Confucius and the Buddha | Himanshu Mohanty | 63K | 6d ago | 11:09 *
8. I Gave 3 AIs 100 Days to Save a City From a Zombie Apocalypse | Covalence | 63K | 2d ago | 1:06:58 *
9. AI just broke guitar. | dredimura | 78K | 2d ago | 9:55 *
10. I Gave a Rogue AI Its Own Earth to End War and Hunger. | Covalence | 749K | 12d ago | 31:12 *
11. I Tested 100,000 Years of Weapons | Tyler Blanchard | 1.7M | 2d ago | 19:40 *
12. I Gave 3 AIs Their Own Country. One Started a World War | Simulacrum | 20K | 8d ago | 21:23 *
13. I Gave 3 AIs 100 Years to Save the World Economy | Synthetic Senate | 50 | 4d ago | 16:04 *
14. I Gave 3 AIs 100 Years to Fix Inequality | AI Sandbox | 7 | 5d ago | 16:42 *
15. I Gave AI Government vs Human President 1 Island (5,000 Yrs) | CivSim Island | 15K | 8d ago | 8:01 *

### "I gave AI 100 years" [by views]
fetched 20: 17 ≤6mo, of those 10 ≥100K, 0 <2K. Shorts: 0.
1. I Tested 100 Years of Tech! | Hafu Go | 4.1M | 1y ago | 21:54
2. What If You Simulated 100 YEARS of Training in 1 Day? | Miko | 3M | 8d ago | 15:03 *
3. I Gave 3 AIs 100 Years to Fix the Poorest Country on Earth | Covalence | 19K | 6h ago | 46:04 *
4. I Gave 3 AIs 100 Years to Build the Best Country on Earth. | Covalence | 664K | 8d ago | 40:55 *
5. I Gave 4 AIs 100 Years to Prepare for Zombies (Simulation) | ZerryDFilms | 136K | 2d ago | 9:20 *
6. I Gave Two AI Villages the Teachings of Confucius and the Buddha | Himanshu Mohanty | 63K | 6d ago | 11:09 *
7. I Gave AI Government vs Human President 1 Island (5,000 Yrs) | CivSim Island | 15K | 8d ago | 8:01 *
8. I Made ChatGPT Wait 100 Years… | blip. | 622K | 3mo ago | 3:37 *
9. I Gave a Rogue AI Its Own Earth to End War and Hunger. | Covalence | 749K | 12d ago | 31:12 *
10. I Gave Humans 100 Years to Prepare for Zombies (Simulation) | ZerryDFilms | 863K | 5d ago | 9:12 *
11. I Gave 3 AIs Their Own Earth to Stop Global Warming. One Went Too Far | Covalence | 784K | 2w ago | 18:25 *
12. The Entire History of Artificial Intelligence (Last 100 Years) | Putchuon - "Put You On" | 383K | 2y ago | 22:39
13. I Gave Claude 20 Years To Write A Funny Joke. Here It Is | Intelligence Bench | 463K | 2w ago | 7:32 *
14. The Next 100 Trillion Years After AI Wiped Out Humanity | Orange Scarf | 351K | 1mo ago | 12:25 *
15. Waking Up After 100 Years: My Pets Rule the World … | Pocket Movie | 151K | 6d ago | 1:26:24 *

### "AI predictions 2027" [relevance]
fetched 20: 19 ≤6mo, of those 15 ≥100K, 0 <2K. Shorts: 25 (23 ≤6mo). Top Shorts: AI in 2027: 5 Predictions You Can't Ignore [349K, 2d] ; He Predicted 2026 in 2021. His 2027 Is Terrifying. [223K, 2d] ; AI 2027: The Future Is Closer Than You Think [196K, 1y]
1. My 2027 AI Predictions | David Shapiro | 45K | 7h ago | 22:51 *
2. AI Trends 2027: What's Next for AI Agents & Agentic AI? | IBM Technology | 107K | 8h ago | 17:33 *
3. AI Is About to Go Insane (6 Predictions for 2027) | Riley Brown | 305K | 1d ago | 38:26 *
4. Glenn's Top Predictions For 2027 | Glenn Beck | 637K | 2d ago | 43:17 *
5. 7 AI Predictions For 2027 (And Why You Can Stop Chasing Every Release) | AI News & Strategy Daily \| Nate B Jones | 319K | 13d ago | 18:56 *
6. What AI Insiders Actually Expect In 2027 | TheAIGRID | 573K | 3w ago | 39:18 *
7. "My Prediction For 2027 Just Changed... And It's Horrifying" - AI Engineer WARNS | Black Box | 189K | 2d ago | 41:35 *
8. 2027 Predictions: The year of the AI Tsunami | Sinead Bovell | 146K | 4d ago | 13:52 *
9. AI's Most Dangerous Year: Top Predictions for 2027 | Infotech | 3K | 8h ago | 1:26:50 *
10. The wild world of tech in 2027... | Fireship | 3.1M | 3w ago | 11:37 *
11. Future of AI: What happens in 2027 and 2028? \| Daniel Kokotajlo and Lex Fridman | Lex Clips | 821K | 2w ago | 12:28 *
12. AI 2027: A Realistic Scenario of AI Takeover | Species \| Documenting AGI | 5.3M | 1y ago | 37:45
13. Yes, you should panic about AI | Rutger Bregman | 772K | 4w ago | 12:40 *
14. AI Godfather WARNS: "Something Much Worse Is Coming In 2027..." | Neuraline | 98K | 3w ago | 44:19 *
15. AI in 2027 \| 3 AI Predictions Already Becoming Reality | Futurescape Films | 5.9K | 4mo ago | 6:36 *

### "AI predictions 2027" [by views]
fetched 20: 12 ≤6mo, of those 10 ≥100K, 0 <2K. Shorts: 0.
1. The AI Safety Expert: These Are The Only 5 Jobs That Will Remain In 2030! - Dr. Roman Yampolskiy | The Diary Of A CEO | 27M | 1y ago | 1:27:38
2. ChatGPT Whistleblower: They Offered Me $2m To Keep Quiet, No One Is Ready For What's Coming! | The Diary Of A CEO | 24M | 5mo ago | 2:00:45 *
3. My 2027 AI Predictions | David Shapiro | 45K | 7h ago | 22:51 *
4. AI Is About to Go Insane (6 Predictions for 2027) | Riley Brown | 305K | 1d ago | 38:26 *
5. Prepare NOW: Glenn's Top Predictions For 2027 | Glenn Beck | 637K | 2d ago | 43:17 *
6. AI Godfather WARNS: "Something Much Worse Is Coming In 2027..." | Neuraline | 98K | 3w ago | 44:19 *
7. The Singularity, Year by Year: What Happens to You | Abundant Future | 1.5M | 12d ago | 16:16 *
8. MIT Explains the 12 Possible Endings for AI | Species \| Documenting AGI | 18M | 8mo ago | 35:45
9. We're Not Ready for Superintelligence | AI In Context | 11M | 1y ago | 34:11
10. Godfather of AI WARNS: "You Have No Idea What's Coming" | The Diary Of A CEO Clips | 8.6M | 1y ago | 20:57
11. Ray Dalio: I Predicted 2008, Here's The Move I'd Make Right Now | The Diary Of A CEO | 8.4M | 4mo ago | 1:30:17 *
12. Ex-Google Officer: You Only Have 3 Years Left Before It Hits! - Mo Gawdat | The Diary Of A CEO | 6.8M | 6mo ago | 2:02:00 (*)
13. The Man Who Calls BS On AI: They're LYING About AI, 2027 Is When It All Breaks! \| Ed Zitron | The Diary Of A CEO | 10M | 3mo ago | 2:27:50 *
14. AI2027: Is this how AI might destroy humanity? | BBC World Service | 11M | 1y ago | 8:09
15. Ex-Google Insider WARNS: "You Are Not Prepared For 2027" | The Diary Of A CEO Clips | 5.7M | 1y ago | 19:25

### "I simulated humans vs AI" [relevance]
fetched 26: 13 ≤6mo, of those 4 ≥100K, 5 <2K. Shorts: 39 (33 ≤6mo). Top Shorts: Human Vs AI 2026😈🤖 [60M, 1y] ; AI vs Human Game 😅 [18M, 1y] ; Real Life vs AI… winter edition ❄️ [317K, 1d]
1. Humans vs Ai:Battle Simulator \| First gameplay \| mobile game | Mobile Game | 210 | 8mo ago | 2:25
2. HUMANS VS AI: WHO WINS IF WAR BREAKS OUT? (SHOCKING SIMULATION RESULTS) | Mr. Asset | 185 | 1mo ago | 6:46 *
3. I Trapped this AI Centipede in a Simulation for 1000 Years | cozmouz | 2.9M | 1y ago | 10:25
4. How AI Ends Humanity in 10 Years (Most Likely Simulations) | The Infographics Show | 1.1M | 2mo ago | 19:15 *
5. "Humans Vs Ai: Battle Simulator" Game Teaser Trailer | Abstract Software Inc | 2.2K | 8mo ago | 0:27
6. 5 AI Models "Woke Up" in a World Without Humans… | AI Copium | 77K | 3d ago | 20:56 *
7. ALL DINOSAURS vs 100 Human Animal Revolt Battle Simulator | SIMULATOR WARUDO | 53K | 4y ago | 12:09
8. I Let a World of Geniuses Evolve for 3,000 Years | Simulated | 437K | 2mo ago | 27:47 *
9. Humans vs ai battle simulator part 2 | nor roslinda zawawi | 22 | 8d ago | 5:08 *
10. Stanford Global Alumni Webinar \| AI Agent Simulation of Human Behavior | Stanford Online | 27K | 1y ago | 46:01
11. Watch DARPA's AI vs. Human in Virtual F-16 Aerial Dogfight (FINALS) | CNET Highlights | 107K | 6y ago | 11:02
12. AI vs Humans: How the War Would Actually Unfold (Simulation) | Americans Unforgettable | 232 | 1mo ago | 27:38 *
13. AI Agents Arrange Their Own Virtual Wedding! \| AI Goes Beyond Human Control? | ARY News | 1.7K | 2h ago | 1:54 *
14. Humans vs ai battle simulator part 2 | zekrom102 | 51 | 2mo ago | 4:31 *
15. I Gave 4 AIs 100 Years to Prepare for Zombies (Simulation) | ZerryDFilms | 136K | 2d ago | 9:20 *

### "I simulated humans vs AI" [by views]
fetched 20: 5 ≤6mo, all 5 ≥100K, 0 <2K. Shorts: 0.
1. HUMAN BODY vs NUCLEAR EXPLOSION simulation | atomic marvel | 19M | 2y ago | 6:02
2. I Tried to Convince Intelligent AI NPCs They are Living in a Simulation | TmarTn2 | 10M | 3y ago | 16:53
3. Humans vs Ai:Battle Simulator \| First gameplay | Mobile Game | 210 | 8mo ago | 2:25
4. How AI Ends Humanity in 10 Years (Most Likely Simulations) | The Infographics Show | 1.1M | 2mo ago | 19:15 *
5. "Humans Vs Ai: Battle Simulator" Game Teaser Trailer | Abstract Software Inc | 2.2K | 8mo ago | 0:27
6. I Let a World of Geniuses Evolve for 3,000 Years | Simulated | 437K | 2mo ago | 27:47 *
7. Watch DARPA's AI vs. Human in Virtual F-16 Aerial Dogfight (FINALS) | CNET Highlights | 107K | 6y ago | 11:02
8. 1 Gorilla VS 100 Humans: Who Actually Wins? (AI Simulation) | Brainfreeze AI | 6.2K | 1y ago | 4:32
9. I Got a Pet Sea Monster | sacredstuff | 9M | 9mo ago | 19:15
10. Scientists Left 1000 AIs Alone in Minecraft. They Created A Civilization. | Species \| Documenting AGI | 6.3M | 10mo ago | 18:06
11. POV: What You Would See During an AI Takeover | Species \| Documenting AGI | 5M | 1y ago | 29:42
12. AI Simulates Civilization in Minecraft | Wifies | 3.9M | 2y ago | 27:36
13. I Trapped this AI Centipede in a Simulation for 1000 Years | cozmouz | 2.9M | 1y ago | 10:25
14. Experts tested what AI would do to save itself. Here's what happened. | Digital Engine | 2.7M | 1y ago | 19:19
15. It Begins: What You'd Actually See During an AI Takeover | Species \| Documenting AGI | 3.4M | 5mo ago | 41:03 *

---

# Subscriber counts: every channel with a 100K+ video ≤6 months old in these results

How: for each channel I loaded one of its qualifying videos' watch pages (logged out) and read the subscriber count shown under the video, which is the same number as the channel header. For collaboration videos (two or more channels named) the watch page shows no single count, so I looked up the first channel in YouTube's channel search. The list covers the **whole fetched pages** (up to ~35 results per run), not only the 15 shown above, so a few videos appear here that are not in the lists. **Bold = under 15K subscribers.** "(6mo)" = borderline.

**Lane 1 queries**
| Channel | Subs | Qualifying video(s) |
|---|---|---|
| Turing Games (with 5up) | 118K | Can 1 Human Fool 9 AIs? 2.6M, 2mo |
| Nick Pro | 27.2M | Can AI Beat Me at Parkour?! 15M, 1mo |
| **Inside Robots** | **1.26K** | AI Robot vs 20 Humans, does what experts warned. 103K, 3d |
| Jubilee | 11.1M | AI Realist vs 20 AI Optimists (ft. Andrew Yang) 2.7M, 2mo |
| **Poyopalace** | **3.44K** | We're Fighting Back 165K, 1d (cartoon thumbnail with AI-company logos as a monster; topic unclear from the title) |
| CNN | 20.2M | Ex-Anthropic insider tells CNN how AI could kill all humans by 2030 11M, 3mo; a second CNN clip 437K, 3mo |
| The Infographics Show | 15.5M | How AI Ends Humanity in 10 Years (Most Likely Simulations) 1.1M, 2mo |
| Kurzgesagt – In a Nutshell | 25.9M | AI Just Crossed the Terrifying Line - Now What? 25M, 2mo |
| Creature Challenge | 100K | Why 100 men vs a gorilla was an IQ test everyone failed 306K, (6mo) |
| b2studios | 365K | 100 Men vs. a Gorilla 182K, 1mo |
| **L_A_D_D_E_R** | **2.32K** | 100 IQ AI vs 1,000,000 IQ AI 379K, 2mo (3D thumbnail) |
| **Covalence** | **12.6K** | I Gave 3 AIs 100 Years to Build the Best Country on Earth. 664K, 8d |
| **ZerryDFilms** | **2.44K** | I Gave Humans 100 Years to Prepare for Zombies (Simulation) 863K, 5d |
| **SimulantLab** | **708** | I Simulated 100 Geniuses vs 100 Idiots for 10,000 Years 166K, 3w |
| **Vlad Does Nothing** | **9.85K** | I Pretended to Be an AI… But I Wasn't the Only Human 💀 647K, 5d (cartoon thumbnail) |
| Miko | 115K | What If You Simulated 100 YEARS of Training in 1 Day? 3M, 8d |
| Prince Artwork | 27.3K | Can I BEAT AI At Animation? 2.1M, 2mo |
| Brecci Plays | 24.5K | Can I Convince AI I'm a REAL Hitman in GTA 6? 195K, 3d |
| Sambucha | 12.5M | I Tested Every AI Game 1.7M, 3mo |
| MrBeast / MrBeast Gaming | 532M / 63.9M | 4 videos, 29M–390M (off-lane) |
| Maria Kallevik | 127K | Was It All for Nothing? 231K, 2w (live-action thumbnail, AI filmmaking) |
| CBC News / BBC News / NBC News | 4.8M / 20.4M / 12.3M | AI-risk news, 275K–2.5M, 3mo |
| Lex Clips | 1.65M | If AI kills all humans, how does it happen? 444K, 12d |
| **BrainBracket** | **10.4K** | 1,000 IQ vs Every AI in the World — Who Actually Wins? 150K, 1mo (flat 2D thumbnail) |

**Lane 2 queries**
| Channel | Subs | Qualifying video(s) |
|---|---|---|
| IBM Technology | 1.87M | AI Trends 2027: What's Next for AI Agents 107K, 8h; Skills vs MCP vs RAG vs Memory 369K, 3mo |
| Tech With Tim | 2.13M | AI Agents Explained… 555K, 5mo; How AI Agents Actually Work… 428K, 3mo |
| Google Cloud Tech (with Smitha Kolan) | 1.51M | AI agents explained: Build your first agent in 8 minutes 723K, (6mo) |
| Stanford Online | 1.4M | What Are AI Agents? Stanford CS329Z Lecture 1 853K, 1mo |
| Open Residency (with AI with Remy, 36K) | 119K | AI Agents: The Most Valuable Skill… (Full Course) 1.8M, 4mo |
| Cal Hyslop | 31.7K | I Wish Someone Had Explained What an 'AI Agent' Actually Is 336K, 4mo |
| Jay E \| RoboNuggets | 273K | Anthropic's Engineers Stopped Building AI Agents… 1.6M, 3w; Build your FIRST AI Agent with Claude 456K, 3w |
| Christian Peverelli | 344K | Anthropic Just Killed AI Agents… 686K, 3w |
| Jeff Su | 1.98M | Personal Agents, Clearly Explained 438K, 2mo |
| Metics Media | 810K | The Ultimate Beginner's Guide to Claude AI 4.3M, 4mo; Build Your First AI Agent in 20 Minutes 1.1M, 2mo |
| InsideAI | 468K | AI agent builds itself a robot body… 3.3M, 1mo; We let AI buy a robot and a tank… 5M, 4mo; …a robot and a car… 3.8M, (6mo) |
| Sandeep Swadia | 1.79M | 4 AI Agents To Automate 99% Of Your Life 2.8M, 4mo |
| Roboverse | 162K | AI Agents Explained for Beginners (And How to Build One) 282K, 3mo |
| Dan Martell | 3.21M | You're Not Behind (Yet): How to Build Your First AI Agent 1.1M, 5mo; How to Build an AI Agent for Every Part of Your Life 729K, 1mo |
| Tucker | 34.4K | I Gave 5 AI Agents $100 to Start a Business 1.3M, 1mo |
| Business Insider | 10.6M | How AI Agents Are Changing Business Decision-Making 2.6M, 2mo |
| Alliance for Responsible Citizenship | 526K | "…explains how AI works (in 14 minutes)" 4M, 5mo |
| Digital Engine (with Pindex, 279K) | 586K | This disaster shows "we have months." 1.5M, 1mo |
| The Diary Of A CEO / DOAC Clips | 22.6M / 3.09M | several, 3.6M–24M |
| Lex Fridman | 5.09M | Anthropic & the Future of AI… #507 705K, 23h |
| Species \| Documenting AGI | 481K | It Begins: What You'd Actually See During an AI Takeover 3.4M, 5mo |
| 80,000 Hours | 104K | A realistic path from rogue AI agents to human extinction 212K, 2mo |
| Firstpost | 9.9M | OpenAI Shuts Down AI Agents After 'Wedding'… 341K, 12h |
| **Alex Raye** | **1.96K** | AI Looks Good Now. Does Humanity Still Matter to Art? 306K, 6d (off-lane: AI art) |
| BBC World Service | 2.31M | What do AI agents do when humans aren't watching? 253K, (6mo) |
| Soft White Underbelly | 7.18M | Will A.I. Destroy Humanity? - Nate Soares 592K, 3d |
| Tristen O'Brien | 107K | I Left 10 AI Agents Alone for 3 Days… 270K, 4mo |
| Dwarkesh Patel | 1.5M | Ajeya Cotra interview 1.8M, 3mo |
| Dinge Erklärt – Kurzgesagt | 2.71M | German Kurzgesagt AI video 4.9M, 2mo |
| Grok; Google Antigravity | 51.9K; not checked | product ads (598M; 19M) |

**Lane 3 queries**
| Channel | Subs | Qualifying video(s) |
|---|---|---|
| GEN | 824K | The (Overdue) Collapse Of Artificial Intelligence 521K, 4mo |
| Sadhguru Darshan (with The ShivaYogi) | 408K | GPT-6 vs Human Mind… 110K, 2d |
| Drew Gooden | 4.88M | The robot that wants to take control of your life 6.3M, 4w |
| TechLead | 1.45M | How I use AI Agents for MONEY. 102K, 3mo |
| WSJ News | 654K | I Gave $1,000 to AI Agents and Let Them Invest It 565K, 1d |
| BBC News | 20.4M | I let an AI agent run my life for a month 132K, 2w |
| Jake Van Clief | 89.8K | Stop Building AI Agents. One Folder Helped Me Make $753,000… 581K, 11d |
| The Calum Johnson Show (collabs) | 355K | The Mom Who Mastered AI Agents… 639K, 1mo; AI Runs My Entire Business… 303K, 3mo |
| Ben Cera | 28.2K | How I Use AI Agents As a $250M Solo Founder 129K, 1mo |
| Austin Marchese | 109K | How To Build Self-Improving AI Agents with Claude 193K, 1mo |
| WIRED | 13M | Biomedical Scientist Fact Checks Pseudoscience Slop 3.1M, 2mo |
| Medlife Crisis | 580K | AI WILL replace doctors, and here's why 242K, 2mo |
| Husk IRL | 346K | Testing What Jobs AI Will Take 724K, 3w; I Tried AI Therapy 1.9M, 2mo |
| Dr. Luke in China | 31.2K | I work in China's AI Hospitals… 237K, 3mo |
| Peppa Pig - Official Channel | 45.2M | off-lane 3.9M, 4mo |

**Extra-lane queries**
| Channel | Subs | Qualifying video(s) |
|---|---|---|
| **Covalence** | **12.6K** | + I Gave a Rogue AI Its Own Earth… 749K, 12d; I Gave 3 AIs Their Own Earth to Stop Global Warming… 784K, 2w |
| **ZerryDFilms** | **2.44K** | + I Gave 4 AIs 100 Years to Prepare for Zombies 136K, 2d (top-down simulation thumbnail) |
| Tyler Blanchard | 5.17M | I Tested 100,000 Years of Weapons 1.7M, 2d |
| hbomberguy | 1.91M | Adobe Must Die. 4.7M, 1d (off-lane) |
| **Hao** | **3.9K** | I Came Back After 100 Years… ChatGPT Remembered Me?💀 437K, 2w |
| **Intelligence Bench** | **11.5K** | I Gave Claude 20 Years To Write A Funny Joke 463K, 2w |
| **blip.** | **7.07K** | I Made ChatGPT Wait 100 Years… 622K, 3mo |
| Orange Scarf | 27.9K | The Next 100 Trillion Years After AI Wiped Out Humanity 351K, 1mo |
| **Pocket Movie** | **11.9K** | Waking Up After 100 Years: My Pets Rule the World… 151K, 6d (off-lane) |
| Riley Brown | 331K | AI Is About to Go Insane (6 Predictions for 2027) 305K, 1d |
| Glenn Beck | 1.98M | Glenn's Top Predictions For 2027 637K, 2d |
| AI News & Strategy Daily \| Nate B Jones | 334K | 7 AI Predictions For 2027… 319K, 13d |
| TheAIGRID | 431K | What AI Insiders Actually Expect In 2027 573K, 3w |
| **Black Box** | **8.47K** | "My Prediction For 2027 Just Changed... And It's Horrifying" 189K, 2d |
| Sinead Bovell | 57.7K | 2027 Predictions: The year of the AI Tsunami 146K, 4d |
| Fireship | 4.36M | The wild world of tech in 2027... 3.1M, 3w |
| Rutger Bregman | 99.3K | Yes, you should panic about AI 772K, 4w |
| **Abundant Future** | **14K** | The Singularity, Year by Year: What Happens to You 1.5M, 12d |
| AI Revolution | 590K | Everything AI Insiders Expect In 2027... 231K, 5d |
| **The AGI Era** | **2.75K** | 7 AI Predictions for 2027 — I'm Betting on All of Them 656K, 1mo |
| Cambridge University | 569K | The Next Chapter of AI: Professor Neil Lawrence on 2027 and Beyond 662K, 11d |
| Bill Gates | 4.32M | The turbulent era of artificial intelligence is here 10M, 3mo |
| **Simulated** | **11.3K** | I Let a World of Geniuses Evolve for 3,000 Years 437K, 2mo |
| Morning Brew | 710K | The real reason big tech wants AI to seem so human 109K, 2d |
| Decoded Genius (with The Roman Forum) | 59.2K | AI Scientist: 99.9% Chance Super Intelligence Wipes Us Out By 2030 3M, 5mo |
| The Diary Of A CEO (several collabs) | 22.6M | 2.7M–10M, 3–6mo |

Also checked, though older than 6 months: Pigsruss 44.2K subs ("100 Humans VS 1 AI", 207K, 1 year). Not checked: subscriber counts for other 100K+ videos older than 6 months, and for anything under 100K.
