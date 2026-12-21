# What makes faceless, narrated YouTube videos work (late 2025 to 2026)

For the "I Asked Claude" format (questioner + Claude, cartoon cards in a 3D world, Kokoro voices). Researched 2026-12-21.

**Labels:** **[official]** = YouTube Help, YouTube blog or YouTube staff on Creator Insider. **[study n=...]** = third-party dataset (all observational: they show what goes together, not what causes what). **[claim, no data]** = a strategist's or reporter's statement with no dataset. **[my sample]** = my own reading of YouTube search and watch pages on 2026-12-21 (about 15 queries plus metadata and transcripts; not a census). Where I found nothing, I say "no support found". Idea-level saturation notes are in `SATURATION_2026-12-21.md` in this folder.

---

## 1. How the recommendation system judges videos

**Long videos: no single metric decides.** This comes from Todd Beaupré, YouTube's Senior Director of Growth & Discovery, on Creator Insider "YouTube Algorithm 2026" (2026-09-01). I read the transcript myself. [official]
- **No single metric.** "No metric on its own is a good indicator of value." CTR shows "how attractive the thumbnail and the idea were." For a video that goes viral, CTR and average view duration fall as views rise.
- **Watch time isn't enough.** "We don't want to just assume that all time is valuable, which is why we bring in those surveys." His example: a viewer who "hung on for a long time hoping for a payoff at the end and it just didn't deliver."
- **Other signals.** Likes, dislikes and comments are used too. The weights differ by person and over time, and there is no fixed weighting.
- **Early numbers don't decide.** The system does not judge "based on the first hour or first 1000 people who see a video". It learns separately from subscribers, non-subscribers and people new to the channel. Some videos peak a month or more after upload.
- **Subscribers are a weak signal.** In the subscriptions feed, most videos get about a 10% CTR or less, even a channel's best ones. "The signal of subscribe isn't as strong as a lot of people think."
- **Brand-new channels.** These are matched to viewers by topic: "the user's topical preferences and what we understand about what this video is about". If no viewers bite, "maybe that video just won't get more impressions."
- **Series.** "This is why series tend to work on television": viewers pick a series once and don't have to decide again for hours. He ties the growth of long videos to TV viewing.
- **Same message in 2025.** An earlier interview (SEJ write-up, 2025-01-27) also names surveys, likes and dislikes as satisfaction signals, and advises looking at 90 days or more, not single dips. [official, via SEJ]

**Returning viewers** [official, YouTube Help 10246996]
- Analytics now splits viewers into new, casual and regular. This replaced "returning viewers" in July 2025.
- Viewers who come back often "are more likely to be recommended more of your videos in the future".
- YouTube's advice for growing regular viewers: "Upload consistent content about similar topics, or in a familiar format", and keep a consistent look.

**Topic consistency on a small channel**
- **Matching by subset.** Beaupré: when a viewer only cares about "one subset ... whether it's a format, a length, a topic", the system matches to that subset. Whether to split channels is "a very personal decision". [official]
- **Older advice.** Creator Insider in 2022 said "separate them out when your viewers have totally different interests." [official, via SEJ 2022]
- **This channel's own number.** `IDEAS_v2.md` records a median of 3.5 views for tech content (Chip Wars) on History Sketches.
- **Decision for the owner.** Run this series on History Sketches, rename that channel, or start a dedicated channel. The sources say the system adapts per viewer. They do not say a mixed channel gets punished.

**Shorts**
- **View counting since 2025-03-31.** A Shorts view counts every start or replay, with no minimum watch time. The old metric is now called "engaged views" (Analytics > Advanced mode). YPP eligibility and revenue still use engaged views. YouTube advises using engaged views when comparing with older Shorts. [official, via TechCrunch]
- **Later change, 2026-08-24.** A public view now counts from the first frame on every format: long-form, live and Shorts. Older videos keep their counts. Earnings and YPP are unaffected. This is vidIQ's summary. YouTube's Community thread "An update to how we count public views across YouTube" exists, but I could not read its text. Effect for us: late-2026 view counts in §5 are not directly comparable with 2025 ones.
- **Viewed vs swiped away.** This is "the percentage of times viewers viewed your Shorts versus swiped away" (YouTube Help 12220281). Creator Insider said Shorts performance depends on whether people choose to watch or skip, and that "every Short is given a chance ... no matter the channel". [official] No official "good" threshold found.
- **Up to 3 minutes.** Since 2024-10-15, square or vertical uploads up to 3 minutes count as Shorts. A Short over 1 minute with any active Content ID claim is **blocked worldwide** until the claim is resolved. Shorts of 1 minute or less are exempt. [official, Help 15424877] Our locally made music means no claims are expected.
- **Shorts to long-form.** In 2022 Creator Insider said Shorts and long-form watch histories are kept separate. [official, 2022] In 2026 Beaupré put it differently: if a viewer likes both, "we want to show all those things to that viewer"; if signals show they care about one "format, a length, a topic", the system matches to that. [official] The tool YouTube offers is the Related Video link on each Short. Its guide (2026-07-14) says to use a spoken CTA in the last 5 seconds, and to deliver the Short's promise in the first 5 to 10 seconds of the long video, with "no slow channel graphics, logos". [official] **No conversion-rate data found anywhere.**

**What a small channel can expect.** vidIQ studied new channels created in H1 2025 that posted at least 10 videos of one format. [study n=448,413 channels]
- **Long-form medians.** 180 views at 30 days for the 1st upload, 272 for the 10th.
- **Best of the first ten.** About 10.8 times the first upload's views.
- **Share of long videos that cross thresholds.** 30% reach 1,000 views and 10% reach 10,000.
- **Shorts.** Medians stay flat at about 1,300 views. 21% of Shorts reach 10,000.
- **Caveat.** It is selected and observational. Its own conclusion is that volume "buys you more tries".

## 2. Packaging (title and thumbnail)

| Topic | What the evidence says | Label |
|---|---|---|
| Title basics | Be accurate, be succinct, put the most important words first, and put "episode numbers and branding" at the end. Limit ALL CAPS and emoji. Searchable titles vs curiosity titles depend on how people find you. Judge CTR on Home and Suggested in the first 24 h, on videos with above-average impressions. | official (Help 12340300) |
| Title framing | In 4M+ 2026 uploads: "caught on camera" more than 4x average views, "nobody knows" more than 2.5x, "inside X" 2.5x, a specific superlative more than 1.5x, "X days/years" about 1.5x. Titles ending in a question: 0.82x. "I was wrong" confessions: below 0.5x. The common thread is "a concrete story promise". No dataset I found isolates the "curiosity gap" as such. | study n>4M (vidIQ, observational, no niche controls) |
| Title length | Studies conflict: 30-50 characters (AIR), 70-100 (10xCreator), and no reliable effect in 18,436 Shorts (OverseerOS). Only YouTube's "be succinct" holds up. | conflicting |
| Faces | Breakout thumbnails: 69% show a face (80% of the top 50). Exaggerated expressions: only 5%. The sample is only channels with 10K+ subscribers, so it shows how common faces are, not their effect. | study n=500 (vidIQ) |
| Faces | 300K+ viral 2025 videos: faces vs no faces "perform similarly" overall. Faces helped in finance and hurt in business. Several faces beat one. A face helped only above an unstated subscriber threshold. | study n≈300K (1of10, via SEJ) |
| Text on thumbnail | 72% of breakouts use text, with a median of 5 words. YouTube: "use a font that's easy to read", keep it simple, use the rule of thirds. | study n=500 + official |
| Title + thumbnail pairing | YouTube shows titles and thumbnails "working together to create interest and tell a story". No dataset on repeating vs complementing found. | official, no data |
| Test & Compare | Up to 3 titles or thumbnails, or both. **The winner is chosen by watch-time share, not CTR.** Desktop Studio only; not for Shorts or videos made for kids. Usually done within 2 weeks. Results are Winner, Performed Same or Inconclusive. YouTube advises clearly different options and testing older videos first. No published results on how much it helps. | official (Help 16391400) |
| Process | Write about 30 titles per video. "The packaging can mean the difference between a couple million and 28 million views." Keep thumbnail branding subtle (no corner logo). | claim, no data (Paddy Galloway, Colin & Samir 2025) |
| Shorts thumbnails | Jenny Hoyos (in the official YouTube post): "99.9% of the views are coming from the Shorts feed", so thumbnails matter little for Shorts. | official post, creator claim |

## 3. Retention

**Long videos**
- **The Intro metric.** "Intro" in Analytics is the share of viewers still watching at 30 seconds. If it is low, YouTube's first suggestion is to change the title and thumbnail "to better reflect your video content", then rework the opening. Retention moments need 60 s+ and 100+ views. "Typical retention" compares a video with your last 10 videos of similar length. [official, Help 9314415]
- **Paddy Galloway.** "The first seven seconds establish context"; introduce "a new hook" by about 30 s; "immediately deliver on the promise" of the title. [claim, no data] A secondhand roundup attributes to him a 60-70% loss in 10 s when the promise is missing. [claim, no data, secondhand]
- **MrBeast's leaked guide (2024).** "The first minute of each video is the most important." Minutes 1-3: "stop telling ... start showing". Around minute 3, re-engage viewers. [unverified leak]
- **Payoff at the end.** Beaupré's point about time that "didn't deliver" means the ending must pay off what the title promised. [official]
- **No support found** for:
  - an ideal rate of visual change (only practitioner rules of thumb, e.g. AIR's "every 15-25 s" for viewers aged 13-24);
  - chapters improving retention (YouTube describes chapters only as navigation; creator blogs say they can lower AVD);
  - an ideal length for this kind of explainer.
- **Length data points.**
  - Little Dot (800+ managed channels): the average length of popular videos fell from about 35 to about 28 min between Dec 2024 and May 2025. [study, n=800+ channels]
  - In my sample, small-channel breakouts in this niche ran 10:20 to 16:16, and the giants ran 34 to 41 min. [my sample]
- **Retention benchmarks.** vidIQ suggests about a 30% average percentage viewed for 6-9 minute videos. [claim, vendor] YouTube publishes no benchmark.

**Shorts**
- **The opening.** YouTube's guide: "Capture attention in the first few seconds." [official] Jenny Hoyos in the official YouTube post: "you have one second to hook someone". [official post, creator claim]
- **Loops.** No official source and no data found. Loops exist only as creator advice.
- **Length: studies conflict.**
  - Inflow (n=5,400, seen only via Piktochart): 50-60 s Shorts got about 22x the views of Shorts under 10 s.
  - Adobe survey of 507 creators: 53% say under 30 s works best. This is opinion, not view data.
  - My suggestion: test 30-60 s. Staying at or under 60 s also avoids the Content ID blocking rule.

## 4. Policy risks for this format

**"Inauthentic content" (YPP; renamed from "repetitious" on 2025-07-15).** Help 1311392, read 2026-12-21. [official]
- **Allowed:**
  - "Same intro and outro for your videos, but the bulk of your content is different."
  - "A series following a set of characters across episodes."
  - Each video having "a distinct storyline, focus, or concept".
- **Not allowed:**
  - "templated storylines ... with minimal or no narrative, commentary, or educational value";
  - "AI-generated content made with generic or unoriginal templates giving the impression of mass production";
  - "characters ... in the same situation over and over again with the same outcome".
- **Two newer sections are on the page now** (no 2026 date shown; Tubefilter dates the rewrite to 2026-07-13 and calls it a communication change, not a rule change):
  - "Unsatisfying or off-putting content": "emotionally manipulative formulas", or disturbing themes "without building a cohesive narrative".
  - "AI personas related to sensitive topics": content that "presents itself as a human expert providing advice ... on health, legal issues, finances, or politics".
- **My reading (interpretation).** Our Claude is openly an AI and gives forecasts, not personal advice, so the persona rule should not bite. Keep it that way: no "you should invest in...", no diagnoses.
- **The 5/10/20/50 skeleton.** Repeating it every episode is the main "template" risk. `IDEAS_v2.md` already plans ten different skeletons, which matches the policy's "distinct storyline" test.
- **Enforcement reports (reporting, not policy).** YouTube terminated 16 AI channels with about 35M subscribers in January 2026. TNW reports a "last 30 uploads" channel-level pattern and a ranking preference for faces. [claim, no data: no official statement found]

**AI disclosure label** [official, Help 14328491]
- **When it is required.** Only for *realistic* altered or synthetic content: a real person saying or doing something they didn't, real events or places altered, realistic scenes that never happened, or AI music as the main focus.
- **Exempt.** "Fantasy and animation" are listed as exempt, and AI-written scripts don't need disclosure.
- **TTS voices.** The page doesn't address a synthetic voice for a non-real character. A fully animated video should not need the label (interpretation).
- **No penalty.** The label alone does not reduce reach or monetization.
- **Our case.** Use "Yes" only if realistic AI imagery of real people or places ever appears.

**Using "Claude" in titles (not legal advice)**
- **YouTube's test.** Using someone's trademark is infringement when it is "likely to cause confusion as to the source". Disputes go through YouTube's trademark complaint form. [official, Help 6154218]
- **Anthropic's guidelines are strict on paper.** "Our trademarks include our names, logos, brand elements..." and "You may only use our trademarks as specifically permitted by us and only in materials we approve beforehand." Also: no use that "implies Anthropic's sponsorship or endorsement", and none that "could diminish or damage the reputation of Anthropic". They do not separately address editorial mentions in videos. [official, Anthropic]
- **OpenAI's guidelines.** These forbid "GPT"/"ChatGPT" in *product names* and any implied partnership. [official, OpenAI]
- **Nominative fair use.** In US law, naming a product to talk about it is generally treated as fair use, provided there is no implied endorsement and no more of the mark than needed. [legal commentary]
- **Live precedents** [my sample]:
  - "Bernie vs. Claude", 6.5M views;
  - "I Asked Claude To Make Me As Much Money As Possible" (Sabrina Ramonov), 516K;
  - "I Gave Claude 20 Years To Write A Funny Joke", 464K, whose thumbnail even uses Claude's logo;
  - the "I Ask AI" channel, 203K subscribers, built on titles naming AI products.
  - I found no case of such titles being taken down. I also found no rule that explicitly allows them. Read literally, Anthropic's text covers names too; in practice, plain-text naming for commentary rests on nominative fair use and on this precedent.
- **Practical line.**
  - Use the name in plain text only. No Claude or Anthropic logo, no Claude UI copy.
  - Put "Independent channel, not affiliated with Anthropic" in the description.
  - Claude's lines must be real answers (keep the chat logs). Invented quotes would be the genuinely misleading part.

## 5. The niche: AI-future videos (data read 2026-12-21)

Views are from the YouTube page. Subscriber counts are **today's**, not at upload, so breakout channels were smaller when they posted. Format is judged from the thumbnail plus one auto-captured mid-video frame. Hooks are the first spoken lines from the captions.

| Video (channel, subs now) | Views | Length · date | Format (1 frame) | Opening line(s) | Thumbnail |
|---|---|---|---|---|---|
| We're Not Ready for Superintelligence (AI In Context, 478K) | 11.5M | 34:11 · Jul 2025 | host on camera + tabletop props | "The impact of superhuman AI over the next decade will exceed that of the industrial revolution." + the author's track record | screenshot of a viewer comment over the host and a game board |
| MIT Explains the 12 Possible Endings for AI (Species, 481K) | 18.5M | 35:45 · Mar 2026 | faceless narration over interview clips | "...worst possible outcome, right? No, there are actually much worse outcomes." | chart: "WE'RE HERE" + labelled endings |
| AI 2027: A Realistic Scenario of AI Takeover (Species) | 5.4M | 37:45 · May 2025 | same | "you've probably heard ... But have you ever wondered how exactly that could happen?" | "It begins." + red Earth |
| A.I. ‐ Humanity's Final Invention? (Kurzgesagt, 25.9M) | 13.0M | 16:43 · Aug 2024 | 2D animation | "Humans rule Earth without competition. But we are about to create something that may change that." | "SUPERINTELLIGENCE" + creature |
| The Singularity, Year by Year: What Happens to You (Abundant Future, 14K) | 1.58M in 13 days | 16:16 · Dec 2026 | faceless + news/interview clips, 11 chapters (one per year) | Microsoft AI chief and Musk quotes, then "This is every year in between, and what happens to you in each one." | "2027 TO 2036" + robot |
| Why AI Will Transform the World by 2030 (Versors, 8.7K) | 1.17M | 16:12 · Oct 2026 | 3D-rendered animation | cold open on a real event: Ukraine's drone strike, June 2025 | "YEAR BY YEAR" staircase 2027 to 2030 |
| Your Life in 2050 If We Get AI Right (The Good Takeoff, 10.4K) | 475K | 10:20 · Nov 2026 | flat painted 2D illustration (closest to our look) | "This is your life in 2050. If we get AI right. Odds are, you'll live to see it." then a tiny scene with a granddaughter and an alarm clock | "THE GOOD 2050", family + robot |
| ...If We Get AI Wrong (same channel, 3 days later) | 59K | 10:54 · Dec 2026 | same | "One bullet in six..." (doom framing) | "2050 GONE WRONG" |
| Please Don't Die In The Next 5 Years (There's An AI For That, 79K) | 1.36M | 20:06 · Aug 2026 | faceless photo/news collage | "You've been told that aging is inevitable ... until now." | "DON'T DIE", robot in hospital bed |
| What Will AI Look Like in 10 Years? 2026–2036 (PlainX, 595) | 124K | 11:17 · Aug 2026 | photoreal footage, looks AI-generated | "Imagine a giant black aircraft..." | "THE NEXT 10 YEARS", woman + robot |
| What Life Will Actually Look Like in 2035 (According to AI) (Building Tomorrow, 1.9K) | 132K | 10:59 · May 2026 | stock footage | "Imagine waking up exactly 10 years from now..." | "LIFE IN 2035 / What AI Predicts" |
| I Gave Claude 20 Years To Write A Funny Joke (Intelligence Bench, 11.5K) | 464K | 7:32 · Dec 2026 | screen UI + motion graphics | the stunt + scale: "It wrote 145,000 original jokes" | fake Claude UI: "Thought for 20 years > Knock knock..." |
| I Asked 5 AIs to Choose: IMPEACHMENT or THIRD TERM for Trump (I Ask AI, 203K) | 986K | 14:48 · Feb 2026 | not checked | a real interview clip: Trump asked about still being president in 2029 | Trump face with crown, "AI PREDICTS TRUMP'S FUTURE" |
| I Asked Claude Fable 5.2 to Tell Me Ten Rules for Life in the AI Age... (Hemant, 452) | 58K in 3 days | 12:30 · Dec 2026 | kinetic typography | "For thousands of years, human beings have been writing down rules for living." | text only, restates the title |
| *Miss:* I Asked ChatGPT How Humanity Ends. It Gave Me a Number. (Silicon Doom) | 13 | 14:16 · Oct 2026 | real voice chat with ChatGPT | (no captions) | OpenAI logo + hooded figure |
| *Miss:* The AI 2027 Team Mapped Your Life to 2040 (Doodle Brain, 339) | 696 | 7:36 · Dec 2026 | not checked | "In 2040, you go to a party. Not a birthday, a handoff party." | "YOUR LIFE IN 2040 STEP BY STEP", generic AI art |

**Patterns** [my sample]
- **Small channels can break out here.** Five "AI future" channels under 15K subscribers today passed 100K views (Abundant Future, Versors, The Good Takeoff, PlainX, Building Tomorrow). What they share, counted:
  - **a year or time-span on the thumbnail: 5 of 5.** But the 696-view miss had one too, so it is common, not sufficient. Overall, 7 of the 17 thumbnails I viewed lead with a year or span.
  - **a named authority or real event in the first sentence: 2 of 5** (Abundant Future, Versors).
  - **a second-person title ("you", "your"): 2 of 5** (Abundant Future, The Good Takeoff). The miss also had one.
- **Hopeful beat doom.** The same channel, same style and same week: the hopeful version got 475K and the doom version 59K. One pair, so this is a hint, not proof.
- **Doom takeover is owned by big players.** Species and AI In Context own the scenario lane. Copies sit at 5-17K views (ScariestAI, AI Andrew, MarginUnfold).
- **Saturated or farmed.**
  - Generic "AI in 2050 / life in 2035 / what happens after AGI" titles: 26 videos in my results had under 2,000 views, many uploaded in the last two weeks with AI art and stock footage.
  - "I asked ChatGPT/AI about the future / my future": of the 14 such videos in 4 queries (all of them, not hand-picked), 10 had under 2,000 views. The two hits came from big channels reacting to someone else's viral chat (Be Inspired 1.1M, Dennis Gorcea 2.7M), plus Action Thrills at 132K.
  - "AI in 2030" Shorts (three queries mixed): 7 of the 10 I checked were uploaded on Dec 19-21. That shows the **upload rate**. Their view counts are too young to judge.
- **Looks open:** hopeful or "honest odds" framings; "I gave Claude [a task]" stunts with a concrete, checkable result; cartoon storytelling with a recurring cast, which almost no channel in this lane uses.
- **"I asked [AI]" titles work when they name a concrete object, not "the future".** Hits in the same result pages: I Ask AI (203K subs), seven videos at 96K-986K on elections and Trump; Sabrina Ramonov, "I Asked Claude To Make Me As Much Money As Possible", 516K; Smart Money Tactics, the same stunt, 326K; Hemant, 58K in 3 days from 452 subscribers. The misses ask about "the future" or "my future" in general. So the "I Asked Claude" frame is not the problem; a vague object is.

## 6. Do this next (ranked)

1. **Run Test & Compare on the 22 Dec video.** Keep the current "I Asked Claude to Be Honest About AI: 2031–2076" as one option. Test it against a stakes-first variant with a concrete object and the real horizons, e.g. "Your Next 5, 10, 20 and 50 Years With AI, Honestly (I Asked Claude)". Keep whichever wins on watch-time share. Check eligibility first: desktop Studio, advanced features enabled.
   - Basis: YouTube Help 12340300 and 16391400; vidIQ title study; the §5 "concrete object" pattern. The evidence does not say which title will win; that is what the test is for.
2. **Put the payoff in the first sentence.** Deliver the title's promise by about 10 s and open a new question by about 30 s. A named source or real event in line one worked for 2 of the 5 small-channel hits; it is an option, not a rule. Check the Intro (30 s) metric after 100 views.
   - Basis: Help 9314415; Galloway [claim]; my sample's hooks.
3. **Thumbnail: one big year-span (2-5 words) plus one cartoon scene that reads as hopeful or tense.** Faces are optional: the evidence is mixed. Never use Claude's or Anthropic's logo.
   - Basis: vidIQ n=500; 1of10 n≈300K; Anthropic trademark guidelines; my sample (5 of 5 small hits, 7 of 17 overall).
4. **Build the next episodes around a concrete object.** Start with "if we get it right", honest odds and stunts with a checkable result. Avoid generic "AI in 2050" and doom-takeover retellings.
   - Basis: §5 counts; The Good Takeoff pair; Intelligence Bench; Hemant.
5. **Make it a series: same cast and branding, a different storyline and skeleton each episode.** This is good for regular viewers and stays clear of the "template" clause.
   - Basis: Help 10246996 and 1311392; Beaupré on series.
6. **Decide where this series lives before episode 2.** History Sketches got a median of 3.5 views on tech topics, and YouTube matches viewers by topic and format. Weigh a separate channel or a rename; this is a big call, so get a second opinion.
   - Basis: Beaupré 2026; Creator Insider 2022; `IDEAS_v2.md`.
7. **Every Short gets a Related Video link to the long video, plus a spoken CTA in its last 5 s.** The long video must pay off that Short's promise within 5-10 s. Check eligibility in Studio first: one search snippet says a verified channel is needed (not checked).
   - Basis: YouTube related-videos guide, 2026-07-14.
8. **Shorts: payoff in the first second, 30-60 s, no licensed music.** Judge them on engaged views and viewed-vs-swiped, not raw views.
   - Basis: Shorts guide 2025-04-08; Hoyos; Help 15424877; March 2025 counting change.
9. **Claude's lines must be real (keep the chat logs).** Add "independent, not affiliated with Anthropic" to the description, and never let Claude give personal medical, legal or financial advice.
   - Basis: the project's own rule in `IDEAS_v2.md` plus my judgment (no source says lines must be real); Help 1311392 (AI personas); Anthropic trademark guidelines.
10. **Make the ending pay off the title's question.** Example: the 2076 answer plus "what you can do now". Beaupré says YouTube doesn't "assume that all time is valuable" and uses surveys to catch videos that "didn't deliver".
    - Basis: Beaupré 2026.
11. **Aim for 10-16 min on the next long video if the script supports it.** This is weak evidence: only where small-channel hits clustered in my sample. Use chapters, one per year or horizon, for navigation; Abundant Future used 11.
    - Basis: my sample; Help 9884579.
12. **Don't judge a video on day 1.** Review it at 7, 30 and 90 days. Use typical retention against your last 10 videos and Home/Suggested CTR in the first 24 h.
    - Basis: Beaupré 2026 and 2025; Help 12340300 and 9314415.
13. **Commit to about 10 long uploads in this format before deciding whether it works.** Expect medians in the low hundreds of views. The upside is mainly one breakout.
    - Basis: vidIQ first-10 study, n=448K channels.
14. **Disclosure: answer "No" for the cartoon videos.** Switch to "Yes" only if realistic AI imagery of real people or places ever appears.
    - Basis: Help 14328491.

## Sources scanned (read 2026-12-21 unless noted)

**YouTube Help** ("snippet" = search snippet only)
- support.google.com/youtube/answer/1311392 · YPP monetization policies, inauthentic content (updated 2025-07-15) · read
- support.google.com/youtube/answer/14328491 · GenAI disclosure · read
- support.google.com/youtube/answer/16391400 · A/B test titles and thumbnails · read
- support.google.com/youtube/answer/15424877 · three-minute Shorts · read
- support.google.com/youtube/answer/9314415 · retention key moments · read
- support.google.com/youtube/answer/10246996 · new, casual and regular viewers · read
- support.google.com/youtube/answer/12340300 · thumbnail and title tips · read
- support.google.com/youtube/answer/6154218 · trademark · read
- support.google.com/youtube/answer/12220281 · viewed vs swiped definition · snippet
- support.google.com/youtube/answer/9884579 · chapters · snippet

**YouTube staff and blog**
- youtube.com/watch?v=rHLjxrbXmmY · Creator Insider "YouTube Algorithm 2026" (Beaupré and Ritchie), 2026-09-01 · transcript read
- ppc.land/subscribers-skip-90-of-uploads-in-their-feed-youtube-director-says/ · summary of the same interview · read
- searchenginejournal.com/how-youtubes-recommendation-system-works-in-2025/538379/ · 2025-01-27 · read
- searchenginejournal.com/youtube-shorts-algorithm/543939/ · Creator Insider Q&A, 2022 · read
- techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted · 2025-03-26 · read
- vidiq.com/blog/post/youtube-view-count-update/ · 2026-08-24 change · read; support.google.com/youtube/thread/433409976 · title only
- blog.youtube/creator-and-artist-stories/youtube-related-videos-traffic-guide/ · 2026-07-14 · read
- blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/ · 2025-01-28 · read
- ppc.land/insider-tips-for-creating-viral-youtube-shorts-revealed/ · YouTube Shorts guide of 2025-04-08 · read
- tubefilter.com/2025/12/15/youtube-2025-culture-and-trends · Culture and Trends 2025 · read
- bloomberg.com/news/articles/2026-01-21/youtube-ceo-says-battling-ai-slop-a-top-priority-in-2026 · Mohan letter · snippet

**Policy reporting**
- tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/ · 2026-07-13 · read
- thenextweb.com/news/youtube-ai-slop-crackdown-faceless-creators-collateral-damage · 2026-06-15 · read

**Third-party studies**
- vidiq.com/research/youtube-first-10-videos-study/ · 2026-07-28 · read
- vidiq.com/research/youtube-title-formulas-study/ · 2026-07-16 · read
- vidiq.com/research/youtube-thumbnail-study/ · 2026-07-08 · read
- searchenginejournal.com/do-faces-help-youtube-thumbnails-heres-what-the-data-says/563944/ · 1of10 report, 2025-12-22 · read
- tubefilter.com/2026/02/12/little-dot-youtube-video-length-whitepaper-viewer-habits-2026 · read
- piktochart.com/blog/how-long-youtube-shorts/ (Inflow n=5,400) · snippet
- adobe.com/express/learn/blog/youtube-shorts-length-study · snippet
- air.io/en/youtube-hacks/advanced-retention-editing-cutting-patterns-that-keep-viewers-past-minute-8 · snippet
- overseeros.com/blog/best-youtube-shorts-title-length · snippet

**Strategists**
- alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/ · leaked guide, 2024 · read
- thetranscriptdesk.substack.com/p/the-new-rules-of-youtube-2025-edited · Galloway on Colin and Samir, 2025 · read
- becomeviral.com/blog/how-to-hook-viewers-in-the-first-10-seconds · snippet (secondhand Galloway quote)

**Trademark**
- anthropic.com/legal/trademark-guidelines · read
- openai.com/brand/ · read
- ce9.uscourts.gov/jury-instructions/civil/chapter-15/15-26-defenses-nominative-fair-use/ · snippet

**Niche sources**
- 80000hours.org/2025/07/the-ai-2027-scenario-and-what-it-means-a-video-tour/ · read
- forum.effectivealtruism.org/posts/RCRaBYSqBaMzHzTjF · AI in Context retrospective · **failed (HTTP 429 and 522), not read**
- YouTube search and watch pages for all videos in §5 (metadata, captions, i.ytimg.com thumbnails and mid-video frames) · read 2026-12-21
