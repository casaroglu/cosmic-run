import json, re, sys
OUT = "/Users/canberkasaroglu/cosmic-run/videos/stories/money-channel/era-battles/episode.json"
ALL = ["hunter","archer","legion","rider","knight","samurai","arq","rifleman","mg","op"]
CORNER = {
 "hunter":("The loser's corner. One thing the hunter still does better.","No bowstring, no arrowheads, no workshop. When his weapon breaks, he sharpens another stick."),
 "archer":("The loser's corner. The archer ran out of arrows before he ran out of distance. Hold on to that thought.","His bow still reaches further: 30 to 50 metres against 15 to 20."),
 "legion":(None,"Rome did find an answer: high ground, a sudden sally, and, Dio says, especially the slingers."),
 "knight":("The loser's corner. The knight of 1241 rode out about two centuries too early.","Plate that could turn most arrows only became common in the 1400s. He wore mail."),
 "samurai":("He gets a corner anyway, though he is no loser.","He never lost the beach. For weeks, behind twenty kilometres of stone."),
 "rider":("The loser's corner. The first gun needed a wall to win.","Out in the open, he still wins the duel. One shot a minute is not enough."),
 "arq":("The loser's corner. Before the arquebusier, the hardest hit we could source was an arrow.","He was the first on this ladder to hit with more than a thousand joules."),
 "rifleman":("The loser's corner. The new champion is a team, tied to one spot.","One man, one rifle. The gun needs three to fire it and six to eight to move it."),
 "mg":("The loser's corner. A drone needs a link to its operator, and radio can be jammed. Some drones now trail a fibre-optic cable instead.","Nothing links him to his gun but his own hands. There is no signal to cut."),
}
def B(narr, shot, ov=None, **kw):
    ov = dict(ov) if ov else {}
    if shot == "caption":
        # on-screen caption strings live in ov.caption / ov.small (beat "text" is the narration)
        if "text" in kw: ov["caption"] = kw.pop("text")
        if "small" in kw: ov["small"] = kw.pop("small")
    if shot == "corner":
        pre, line = CORNER[kw["who"]]
        out = []
        if pre:
            p = {"text": pre, "shot": "caption", "ov": {"caption": "THE LOSER'S CORNER"}}
            if ov.get("source"): p["ov"]["source"] = ov["source"]
            out.append(p)
        c = {"text": line, "shot": "corner", "who": kw["who"]}
        if ov: c["ov"] = ov
        out.append(c)
        return out
    d = {"text": narr, "shot": shot}; d.update(kw)
    if ov: d["ov"] = ov
    return d
S = lambda s, **k: dict(source=s, **k)

ch = []
# ---------------- ch01 cold open
ch.append({"id":"ch01","title":"Cold open","lad":[4,3],"beats":[
 B("A knight could not take this belt. A samurai never got the chance. One belt, ten fighters, winner stays on.",
   "payoff", champ="rider", down=["knightF"], stand=["samurai"], stampAt=0.72, stamp="WINNER STAYS ON", light="golden", ov={"fadeIn":True}),
 B("On our ladder, he keeps that belt for centuries, until gunpowder. And the fighter who finally beats him loses the duel in the open.",
   "payoff", champ="rider", down=["knightF"], stand=["samurai"], light="golden", flick=[4,5], ov={"caption":"CHAMPION · ON OUR LADDER"}),
 B("Ten fighters, from a sharpened stick to a machine that is not even on the field. Every number has a source. We start in the Stone Age.",
   "lineup", ids=ALL, champ="hunter", lad=[1,0], light="day", ov={"fadeOut":True}),
]})
# ---------------- ch02 rules
RI = ["Three rounds: DUEL, HUNDRED, SUPPLY","Two rounds take the belt","Never met? We say so","A fighter includes his crew","Every number shows its source","Loser's corner: one fair word"]
ch.append({"id":"ch02","title":"The rules","lad":[1,0],"beats":[
 B("The rules. Every fight has three rounds. The duel: one against one, open ground, daylight, 200 metres apart, each with his normal kit.",
   "rules", items=RI, step=1, ov={"chapter":"THE RULES","sub":"ONE BELT · THREE ROUNDS","source":"Format rule: our own"}),
 B("The hundred: a hundred against a hundred, each side fighting the way it really fought. And supply: what it takes to arm and feed them.",
   "rules", items=RI, step=1, ov={"source":"Format rule: our own"}),
 B("Win two rounds of three and the belt is yours. A draw leaves it where it is.", "rules", items=RI, step=2),
 B("If two fighters never really met, we say so. We stamp it hypothetical, or no contest, and show the measurements we used.",
   "rules", items=RI, step=3, ov={"stamp":"HYPOTHETICAL"}),
 B("A fighter is one weapon and whoever it takes to work it. The rider gets his horse. The gun gets its crew. Supply sends the bill.",
   "rules", items=RI, step=4),
 B("Every number carries its source on screen. When the arithmetic is ours, it says illustrative.",
   "rules", items=RI, step=5, ov={"illustrative":True}),
 B("And every loser gets a corner: one thing he still did better. Five levers decide the belt: reach, protection, mobility, rate and cost.",
   "rules", items=RI, step=6, ov={"caption":"REACH · PROTECTION · MOBILITY · RATE · COST"}),
]})
# ---------------- ch03 hunter + archer
ch.append({"id":"ch03","title":"The hunter and the archer","lad":[1,0],"beats":[
 B("The first champion is a Stone Age hunter. His weapon is a wooden spear, thrown by hand.",
   "intro", who="hunter", title="STONE AGE HUNTER", l1="Wooden spear, thrown by hand", l2="REACH about 20 m", face="smug", belt=True,
   ground="grass", light="day", ov={"chapter":"ROUND 1","sub":"THE FIRST CHAMPION"}),
 B("In a 2019 test, expert throwers hit the target 58 times in a hundred at 5 metres. At 20 metres, 17 times. At 25, never. Call his reach about 20.",
   "meter", kind="bar", title="SPEAR HIT RATE · EXPERT THROWERS",
   rows=[{"label":"5 m","value":58,"unit":"%","col":"#c98a3a"},{"label":"10 m","value":25,"unit":"%","col":"#c98a3a"},{"label":"15 m","value":25,"unit":"%","col":"#c98a3a"},{"label":"20 m","value":17,"unit":"%","col":"#c98a3a"},{"label":"25 m","value":0,"unit":"%","col":"#c98a3a"}],
   note="The test counted hits, not killing power", source="Milks et al., 2019", ov=S("Throwing test: Milks et al., 2019")),
 B("The challenger is an archer. Our model is the Iceman, the man found frozen in the Alps with his kit. His bow is yew, and 1.82 metres long.",
   "intro", who="archer", title="ARCHER", l1="Yew bow, 1.82 m", l2="REACH 30–50 m", vs="hunter", face="sly", lad=[2,0],
   ov={"chapter":"ROUND 2","sub":"THE ARCHER","source":"South Tyrol Museum of Archaeology; Smithsonian Magazine"}),
 B("The duel. Experiments suggest a bow like his kills at 30 to 50 metres. That is one museum's figure, so we name the museum.",
   "range", a="archer", b="hunter", ra=[30,50], rb=[0,20], label="NO COVER", small="Bow 30–50 m · spear about 20 m", source="South Tyrol Museum of Archaeology (experiments)",
   ov=S("Range: South Tyrol Museum of Archaeology (experiments) · one source", caption="DUEL")),
 B("That leaves a strip of open ground with no cover. The hunter has to cross it while the archer keeps shooting. He never does. The duel goes to the archer.",
   "duel", a="archer", b="hunter", attacker="archer", loser="hunter"),
 B("The hundred. A hundred spears still have to cross the same gap, now under a hundred bows. That reasoning is ours, so it says illustrative. The archer again.",
   "duel", a="archer", b="hunter", attacker="archer", loser="hunter", n=100, ov={"illustrative":True,"caption":"HUNDRED"}),
 B("Supply. The Iceman's quiver held 14 arrows, and only 2 were finished. His bow was not finished either.",
   "dossier", img="arrow", title="Stone arrowhead", l1="Italian peninsula, c. 10,000–5000 BC", credit="The Met, Gift of Garrett C. Pier, 1908 · Public domain",
   ov=S("Iceman's kit: South Tyrol Museum of Archaeology; Smithsonian Magazine", caption="SUPPLY")),
 B("Arrows are slow work. A spear is one sharpened stick. Neither man needs anybody else, so we call supply even.",
   "caption", text="SUPPLY: EVEN", small="Our judgment", ov={"illustrative":True}),
 B("Two rounds to none. The belt changes hands for the first time, and the lever is reach.",
   "belt", **{"from":"hunter","to":"archer","lever":"REACH","rounds":["W","W","="]}, lad=[2,1]),
 B("The loser's corner. The hunter needs no string, no arrowheads and no workshop. When his weapon breaks, he sharpens another stick.",
   "corner", who="hunter"),
]})
# ---------------- ch04 legionary
ch.append({"id":"ch04","title":"The legionary","lad":[3,1],"beats":[
 B("Next, a Roman legionary. He carries a javelin, and the thing that matters today: a tall, curved shield.",
   "intro", who="legion", title="ROMAN LEGIONARY", l1="Curved shield + javelin", l2="REACH 15–20 m", vs="archer", face="determined",
   ov={"chapter":"ROUND 3","sub":"THE LEGIONARY","source":"Javelin range: Wikipedia, Pilum; Karwansaray"}),
 B("This is a real one, from Dura-Europos. As restored, about 105 centimetres tall and 41 wide. Three layers of thin wood strips, glued, covered and painted.",
   "dossier", img="shield", title="Roman shield, Dura-Europos", l1="105.5 × 41 cm · three layers of glued wood", credit="Yale University Art Gallery · Public domain (CC0)",
   ov=S("Yale University Art Gallery; The Met")),
 B("The duel. On reach, the archer should win. His bow works at 30 to 50 metres. The Roman javelin, at 15 to 20.",
   "range", a="archer", b="legion", ra=[30,50], rb=[15,20], label="ARCHER SHOOTS FIRST", small="Bow 30–50 m · javelin 15–20 m", source="South Tyrol Museum of Archaeology; Wikipedia, Pilum",
   ov=S("South Tyrol Museum of Archaeology · Wikipedia, Pilum", caption="DUEL")),
 B("But reach only counts if the arrows land on something. We hand the archer the Iceman's quiver. 14 arrows. 14 chances to hit what the shield does not cover.",
   "duel", a="archer", b="legion", attacker="archer", loser=None, shieldArrows=True,
   counter={"label":"ARROWS","from":14,"to":0,"note":"Example quiver: the Iceman's (14 arrows)"}, ov=S("Quiver: South Tyrol Museum of Archaeology")),
 B("The quiver runs dry, and the legionary is still walking. Then he arrives. We did not test penetration. This is a counting test, and the shield wins it.",
   "duel", a="legion", b="archer", attacker="legion", action="walkin", loser="archer", shieldArrows=True),
 B("The hundred. A hundred shields side by side leave even less to aim at. Illustrative again, and the round goes to the legionary.",
   "duel", a="archer", b="legion", attacker="archer", loser="archer", n=100, shieldArrows=True, ov={"illustrative":True,"caption":"HUNDRED"}),
 B("Supply. That shield comes out of a workshop. The Iceman carried his own bow and arrows half made. We have no numbers to weigh that, so there is no score.",
   "caption", text="SUPPLY: NOT SCORED", small="Workshop shield against a self-made kit · no sourced numbers"),
 B("Two rounds to none. The belt goes to the legionary. Notice: the longer reach just lost. The lever is protection.",
   "belt", **{"from":"archer","to":"legion","lever":"PROTECTION","rounds":["W","W","="]}, lad=[3,2]),
 B("The loser's corner. The archer never lost on reach. He ran out of arrows before he ran out of distance. Hold on to that thought.",
   "corner", who="archer", text="His bow still reaches further: 30 to 50 metres against 15 to 20.", ov=S("South Tyrol Museum of Archaeology · Wikipedia, Pilum")),
]})
# ---------------- ch05 horse archer
ch.append({"id":"ch05","title":"The horse archer","lad":[4,2],"beats":[
 B("Then this man rides up. A composite bow, a quiver, and a horse. By our rules, the horse is part of the fighter.",
   "intro", who="rider", title="HORSE ARCHER", l1="Composite bow, on horseback", l2="SPEED about 40 km/h", vs="legion", face="grin", ground="steppe",
   ov={"chapter":"ROUND 4","sub":"THE HORSE ARCHER","source":"Gallop: Wikipedia, Canter and gallop"}),
 B("The duel. The javelin works at 15 to 20 metres. A gallop is about 40 kilometres an hour. So the rider circles just outside it and shoots inward. The circle is our staging.",
   "map", **{"def":"legion","att":"rider","ring":20,"orbit":40,"ringLabel":"JAVELIN 15–20 m","orbitLabel":"GALLOP about 40 km/h","labels":["DUEL"]},
   ov=S("Wikipedia, Pilum · Canter and gallop", illustrative=True)),
 B("The legionary can not reach him and can not catch him. The shield still works. It just has to work all day. The duel goes to the rider.",
   "duel", a="rider", b="legion", attacker="rider", loser="legion", shieldArrows=True),
 B("The hundred. This round is real. Carrhae, 53 BC. Plutarch gives the Parthian general Surena about 10,000 men, facing a much larger Roman army.",
   "caption", text="CARRHAE · 53 BC", small="Plutarch: Surena, about 10,000 men", ov=S("Plutarch, Life of Crassus", stamp="REAL")),
 B("Remember the archer's empty quiver? This man does not have that problem. Plutarch describes many camels loaded with arrows.",
   "map", **{"def":"legion","att":"rider","ring":20,"orbit":40,"ringLabel":"JAVELIN 15–20 m","orbitLabel":"HORSE ARCHERS","labels":["CARRHAE · 53 BC"],"resupply":True,"resupplyAt":0.5,"resupplyLabel":"CAMELS: MORE ARROWS"},
   ov=S("Plutarch, Life of Crassus", illustrative=True)),
 B("Plutarch counts 20,000 Romans killed and 10,000 captured. Those are his figures, and historians handle them with care. The hundred goes to the rider.",
   "caption", text="Plutarch: about 20,000 killed, 10,000 captured", small="His figures: said to be", ov=S("Plutarch, Life of Crassus")),
 B("Supply. He is the expensive one: a horse to feed, and a camel train behind him. We have no fair numbers for either side, so we call it even.",
   "caption", text="SUPPLY: EVEN", small="No sourced numbers · our judgment", ov={"illustrative":True}),
 B("Two rounds to none. The belt goes to the horse archer. The lever is mobility.",
   "belt", **{"from":"legion","to":"rider","lever":"MOBILITY","rounds":["W","W","="]}, lad=[4,3]),
 B("The loser's corner. In 38 BC, the Roman general Ventidius camped on high ground. The Parthian cavalry attacked uphill, into a sudden counter-attack.",
   "caption", text="GINDARUS · 38 BC", small="A camp on high ground, and a sudden sally", ov=S("Cassius Dio, Roman History 49.20")),
 B("The historian Cassius Dio credits the heavy infantry, and especially the slingers. So Rome did find an answer. It needed a hill.",
   "corner", who="legion", text="Rome won later: high ground, a sudden sally, and especially the slingers.", ov=S("Cassius Dio, Roman History 49.20")),
]})
# ---------------- ch06 knight
ch.append({"id":"ch06","title":"The knight","lad":[5,3],"beats":[
 B("Challenger five is the one many of you came for. A knight, on a warhorse, with a lance.",
   "intro", who="knight", title="KNIGHT · 1241", l1="Mail over padding, lance", l2="Mounted charge", vs="rider", face="determined", ground="grass",
   ov={"chapter":"ROUND 5","sub":"THE KNIGHT","source":"Armour: Wikipedia, Plate armour"}),
 B("Our knight rides in 1241. His armour is mostly mail over padding, not the shining plate of the posters. Full suits of plate arrive around 1420.",
   "caption", text="1241: MAIL, NOT PLATE", small="Full suits of plate: around 1420", ov=S("Wikipedia, Plate armour · Cambridge History of Warfare")),
 B("The duel. For once the challenger has a horse too, so he can charge. But a lance has to touch its target. An arrow does not.",
   "duel", a="knight", b="rider", attacker="knight", action="charge", loser=None, ov={"caption":"DUEL"}),
 B("The rider gives ground and keeps shooting. The lance arrives where he used to be. No measured test exists for this, so it is illustrative. It goes to the champion.",
   "duel", a="rider", b="knight", attacker="rider", loser="knight", beltOn="rider", ov={"illustrative":True}),
 B("The hundred. This is real, and it happens twice. Legnica, the 9th of April 1241. The riders turn and run. The knights chase them. The retreat is a fake.",
   "caption", text="LEGNICA · 9 APRIL 1241", small="A feigned retreat", ov=S("Wikipedia, Battle of Legnica · polishhistory.pl", stamp="REAL")),
 B("Two days later, at Mohi, there is no chase. At dawn, seven stone-throwers clear the guards off a bridge.",
   "map", **{"def":"knight","att":"rider","labels":["MOHI · 11 APRIL 1241","BRIDGE: 7 STONE-THROWERS"]}, light="dramatic",
   ov=S("Wikipedia, Battle of Mohi · EBSCO, Battle of the Sajó River", illustrative=True)),
 B("A second force crosses the river elsewhere and comes in from behind. The knights fall back into their own camp: a ring of wagons.",
   "map", **{"def":"knight","att":"rider","labels":["MOHI · 11 APRIL 1241","BRIDGE","SECOND CROSSING","WAGON CAMP"]}, light="dramatic", ov={"illustrative":True}),
 B("And the wagon fort becomes the trap. It is pounded with siege engines and arrows, and it burns. Remember that ring of wagons.",
   "wall", kind="wagon", who="knight", vs="rider", attack="arrows", light="dramatic", ov=S("Wikipedia, Battle of Mohi")),
 B("Supply. Each steppe rider brought 3 or 4 spare horses. We found no sourced count for the knight, so this round is not scored.",
   "meter", kind="stack", title="SPARE HORSES PER RIDER", rows=[{"label":"STEPPE RIDER","value":4,"unit":"spare horses (3–4)","col":"#2f6db5"}],
   note="Knight: no sourced figure · round not scored", source="Wikipedia, Military of the Mongol Empire", ov=S("Wikipedia, Military of the Mongol Empire", caption="SUPPLY")),
 B("Two rounds lost. The belt stays. And look how he kept it: once with a trick, once with engineers. The champion was never just a horse and a bow.",
   "stay", champ="rider", challenger="knight", result="loss", rounds=["L","L","="]),
 B("The loser's corner. Plate that could turn most arrows only became common in the 1400s. The knight of 1241 rode out in mail, about two centuries too early.",
   "corner", who="knight", text="", ov=S("Wikipedia, Plate armour · contested: jury still out")),
]})
# ---------------- ch07 samurai
ch.append({"id":"ch07","title":"The samurai","lad":[6,3],"beats":[
 B("Challenger six. A samurai, around 1274. If you expected a sword, look again: a bow more than 2 metres long, shot from the saddle.",
   "intro", who="samurai", title="SAMURAI · 1274", l1="Mounted archer", l2="Bow over 2 m long", vs="rider", face="determined", ground="sand",
   ov={"chapter":"ROUND 6","sub":"THE SAMURAI","source":"Wikipedia, Yumi · one source"}),
 B("The duel. Put the two cards side by side. Horse and bow. Horse and bow. A mirror match, with no lever to score.",
   "duel", a="samurai", b="rider", attacker="samurai", loser=None, beltOn="rider", ov={"stamp":"HYPOTHETICAL","caption":"DUEL"}),
 B("And there is a bigger problem. The fight everyone wants never happened. The invaders of 1274 came by ship, and on the beach they fought on foot.",
   "caption", text="HAKATA BAY · 1274", small="The invaders fought on foot", ov=S("Wikipedia, Mongol invasions of Japan · National Archives of Japan")),
 B("Japan's National Archives describes infantry with drums, gongs and bombs. One account adds a dense mass behind a screen of shields. The bombs frightened the horses.",
   "caption", text="DRUMS · GONGS · BOMBS", small="Shield screen: one account, Turnbull", ov=S("National Archives of Japan · Turnbull, via Wikipedia")),
 B("The samurai rode out one by one. Takezaki Suenaga charged with five followers. So on that beach, the mounted archer was the samurai.",
   "intro", who="samurai", title="ON THE BEACH · 1274", l1="The mounted archer here", l2="is the samurai", face="determined", ov=S("National Archives of Japan")),
 B("So the duel is a hypothetical draw. The hundred never fought as riders. And a fleet against a home coast is no fair supply test. Three rounds, none scored.",
   "duel", a="samurai", b="rider", attacker="samurai", loser=None, beltOn="rider", ov={"stamp":"NO CONTEST"}),
 B("What he did do is real. After 1274, a stone wall went up along Hakata Bay: about 20 kilometres long and about 2 metres high.",
   "wall", kind="stonewall", who="samurai", ov=S("Wikipedia, Genkō Bōrui · Fukuoka city guide", caption="HAKATA BAY · begun 1276")),
 B("In 1281 the fleets came back. The beach held for weeks, while samurai raided the ships from small boats. Then a typhoon struck. How much the storm decided is still debated.",
   "wall", kind="stonewall", who="samurai", light="dramatic", ov=S("Wikipedia, Mongol invasions of Japan", caption="1281 · THE WALL HOLDS FOR WEEKS")),
 B("No contest. The belt stays where it is. Not because the samurai lost, but because these two never met as riders.",
   "stay", champ="rider", challenger="samurai", result="draw", rounds=["=","=","="], ov={"stamp":"NO CONTEST"}),
 B("He gets a corner anyway, though he is no loser. For weeks, with the sea in front of him, he never gave up that beach.",
   "corner", who="samurai", ov=S("Wikipedia, Genkō Bōrui · Mongol invasions of Japan")),
 B("So, the picture we opened with. Knight against samurai is the wrong question. One lost to this man. The other never met him on horseback. Neither took the belt.",
   "payoff", champ="rider", down=["knightF"], stand=["samurai"], light="golden", flick=[4,5]),
]})
# ---------------- ch08 arquebusier
ch.append({"id":"ch08","title":"The arquebusier","lad":[7,3],"beats":[
 B("Challenger seven does not look like much. An arquebusier: a man on foot, with a matchlock gun on a forked rest.",
   "intro", who="arq", title="ARQUEBUSIER", l1="Matchlock gun on a rest", l2="About 1 shot a minute", vs="rider", face="nervous", ground="grass",
   ov={"chapter":"ROUND 7","sub":"THE ARQUEBUSIER","source":"Wikipedia, Arquebus · one source"}),
 B("The duel. Reloading takes 20 to 60 seconds. Call it about one shot a minute. That is a single source, so treat it as rough.",
   "duel", a="arq", b="rider", attacker="arq", loser=None, counter={"label":"RELOAD, seconds","from":60,"to":0,"note":"20–60 s per shot · one source"},
   ov=S("Wikipedia, Arquebus · one source", caption="DUEL")),
 B("He does not outrange the bow either. Aimed arquebus fire is good to about 100 metres. A steppe bow, on one chain of sources, hits a target at about 150.",
   "range", a="arq", b="rider", ra=[0,100], rb=[0,150], label="THE GUN DOES NOT OUTRANGE THE BOW", small="Arquebus about 100 m · steppe bow about 150 m (one source chain)",
   source="Royal Armouries via Forces News · Saunders via Wikipedia", ov=S("Royal Armouries, Forces News · Saunders 2001, via Wikipedia")),
 B("At a gallop, a horse covers a few hundred metres in one reload. That is our sum. One shot, and the rider is on him. The duel goes to the champion.",
   "duel", a="rider", b="arq", attacker="rider", action="charge", loser="arq", beltOn="rider", ov=S("Our arithmetic: 40 km/h for 20–60 s", illustrative=True)),
 B("So why is he here? Energy. A longbow arrow carries about 80 joules. An arquebus ball, 1,300 to 1,750. Ten to twenty times the punch, though energy is not penetration.",
   "meter", kind="bar", title="ENERGY AT THE MUZZLE AND AT THE BOW",
   rows=[{"label":"LONGBOW ARROW","value":80,"unit":"J (70–130)","col":"#3f7d4e"},{"label":"ARQUEBUS BALL","value":1750,"unit":"J (1,300–1,750)","col":"#d4a72c"}],
   note="Energy is not penetration. Longbow figure, not a steppe bow.", source="Williams, Graz tests · Wikipedia, Arquebus", ov=S("Alan Williams, Graz tests · Wikipedia, Arquebus")),
 B("Now the hundred, and our crew rule. The rider gets his horse. The gunner gets his cart.",
   "wall", kind="wagon", who="arq", vs="rider", attack="charge", ov={"caption":"HUNDRED","stamp":"HYPOTHETICAL"}),
 B("Chaldiran, 1514. Ottoman guns stood behind a barrier of carts. Safavid cavalry, with no firearms of their own, charged that line and lost.",
   "caption", text="CHALDIRAN · 23 AUGUST 1514", small="Cavalry charged guns behind carts", ov=S("Wikipedia, Battle of Chaldiran · EBSCO")),
 B("To be straight with you: we could not confirm those riders were horse archers. The sources show cavalry charging guns behind carts, and losing.",
   "caption", text="NOT CONFIRMED AS HORSE ARCHERS", small="What we can show: cavalry against guns behind carts", ov={"stamp":"HYPOTHETICAL"}),
 B("The closest real case is Molodi, 1572. A mobile wooden fort held off a larger force of Crimean Tatar horse archers. We can not say the guns did it.",
   "caption", text="MOLODI · 1572", small="A mobile wooden fort held off horse archers · role of guns unproven", ov=S("Wikipedia, Battle of Molodi · Russian Life")),
 B("Think back to Mohi, where a wagon ring trapped the knights. Put guns behind it, and the charge has nowhere to go. The hundred goes to the gunner, stamped hypothetical.",
   "wall", kind="wagon", who="arq", vs="rider", attack="charge", ov={"stamp":"HYPOTHETICAL","illustrative":True}),
 B("Supply. A hundred riders with 3 or 4 spare horses each means 300 to 400 extra horses to feed. A hundred gunners need none. Our arithmetic, and the gunner's round.",
   "meter", kind="stack", title="SPARE HORSES FOR A HUNDRED FIGHTERS", rows=[{"label":"100 HORSE ARCHERS","value":400,"unit":"spare horses (300–400)","col":"#2f6db5"},{"label":"100 ARQUEBUSIERS","value":0,"unit":"spare horses","col":"#d4a72c"}],
   note="Our arithmetic from 3–4 remounts each", source="Wikipedia, Military of the Mongol Empire", ov=S("Remounts: Wikipedia, Military of the Mongol Empire", illustrative=True, caption="SUPPLY")),
 B("You may have heard a gunner trains in weeks and an archer in years. Historians argue about that, so it stays off the scoreboard.",
   "caption", text="TRAINING: CONTESTED", small="Not scored"),
 B("He loses the duel and takes the belt, two rounds to one. The lever is cost. After centuries on our ladder, the horse archer steps down.",
   "belt", **{"from":"rider","to":"arq","lever":"COST","rounds":["L","W","W"]}, lad=[7,6], ov={"stamp":"HYPOTHETICAL"}),
 B("The loser's corner. Out in the open, with no cart to stand behind, the old champion still wins. The first gun needed a wall.",
   "corner", who="rider", text="In the open he still wins the duel. One shot a minute is not enough.", ov={"illustrative":True}),
]})
# ---------------- ch09 rifleman
ch.append({"id":"ch09","title":"The rifleman","lad":[8,6],"beats":[
 B("Challenger eight arrives four centuries later. A rifleman of 1914, with a bolt-action magazine rifle. These two never met, so the fight is stamped hypothetical.",
   "intro", who="rifleman", title="RIFLEMAN · 1914", l1="Bolt-action magazine rifle", l2="15 aimed shots a minute", vs="arq", face="determined", ground="grass",
   ov={"chapter":"ROUND 8","sub":"THE RIFLEMAN","stamp":"HYPOTHETICAL","source":"Wikipedia, Mad minute"}),
 B("The duel starts 200 metres apart. The arquebus is accurate to about 100. The rifle gives aimed fire to roughly 400 or 500. One man is already in range.",
   "range", a="rifleman", b="arq", ra=[0,500], rb=[0,100], label="DUEL STARTS AT 200 m", small="Rifle roughly 400–500 m · arquebus about 100 m",
   source="Wikipedia, Lee-Enfield · The Field · Royal Armouries", ov=S("Wikipedia, Lee-Enfield · The Field · Royal Armouries", caption="DUEL")),
 B("Then the drill. The British standard of 1909: 15 aimed rounds in one minute, at 300 yards. It is remembered as the mad minute.",
   "meter", kind="bar", title="AIMED SHOTS IN ONE MINUTE", rows=[{"label":"ARQUEBUS","value":1,"unit":"about 1","col":"#d4a72c"},{"label":"RIFLE, 1909 STANDARD","value":15,"unit":"at 300 yards","col":"#8a7f4d"}],
   note="Musketry Regulations 1909, Practice 22", source="Wikipedia, Mad minute · Wikipedia, Arquebus", ov=S("Musketry Regulations 1909 · Wikipedia, Mad minute")),
 B("15 aimed shots against about one. The duel goes to the rifleman.",
   "duel", a="rifleman", b="arq", attacker="rifleman", loser="arq", counter={"label":"SHOTS THIS MINUTE","from":0,"to":15,"note":"Arquebus: about 1"}, ov=S("Wikipedia, Mad minute · Arquebus")),
 B("The hundred. Multiply it out. A hundred rifles: 1,500 aimed rounds a minute. A hundred arquebuses: about 100. Our arithmetic, and the same verdict.",
   "meter", kind="bar", title="A HUNDRED MEN, ONE MINUTE", rows=[{"label":"100 ARQUEBUSES","value":100,"unit":"shots, about","col":"#d4a72c"},{"label":"100 RIFLES","value":1500,"unit":"aimed rounds","col":"#8a7f4d"}],
   note="Our arithmetic", source="From the two rates above", ov=S("Our arithmetic from the two sourced rates", illustrative=True, caption="HUNDRED")),
 B("Supply. We found no solid figures for what either hundred cost to arm and feed. So there is no score. An empty box is better than an invented number.",
   "caption", text="SUPPLY: NOT SCORED", small="No sourced figures for either side"),
 B("Two rounds to none. The belt goes to the rifleman. He wins on rate too, but distance comes first. The lever is reach.",
   "belt", **{"from":"arq","to":"rifleman","lever":"REACH","rounds":["W","W","="]}, lad=[8,7], ov={"stamp":"HYPOTHETICAL"}),
 B("The loser's corner. Before the arquebusier, the hardest hit we could source was an arrow. He raised that more than ten times over. The rifleman is standing on his shoulders.",
   "corner", who="arq", text="First on this ladder to hit with more than a thousand joules.", ov=S("Alan Williams, Graz tests · Wikipedia, Arquebus")),
]})
# ---------------- ch10 machine gunner
ch.append({"id":"ch10","title":"The machine gunner","lad":[9,7],"beats":[
 B("Challenger nine. 1916. A machine gunner behind a water-cooled Vickers gun. He and the rifleman stood on the same fields, so this one is measured, not imagined.",
   "intro", who="mg", title="MACHINE GUNNER · 1916", l1="Water-cooled Vickers gun", l2="450–500 rounds a minute", vs="rifleman", face="neutral", ground="mud",
   ov={"chapter":"ROUND 9","sub":"THE MACHINE GUNNER","stamp":"MEASURED","source":"Wikipedia, Vickers machine gun · Western Front Association"}),
 B("The duel. The rifleman's best drill is 15 aimed rounds a minute. The Vickers fires 450 to 500. And its effective range is about 2 kilometres.",
   "meter", kind="bar", title="ROUNDS A MINUTE", rows=[{"label":"RIFLE","value":15,"unit":"aimed","col":"#8a7f4d"},{"label":"VICKERS","value":500,"unit":"450–500","col":"#6f7780"}],
   note="Vickers effective range about 2,000 m", source="Wikipedia, Vickers machine gun · Mad minute", ov=S("Wikipedia, Vickers machine gun · Mad minute", caption="DUEL")),
 B("There is no clever trick in this round. The duel goes to the gun.",
   "duel", a="mg", b="rifleman", attacker="mg", loser="rifleman", ground="mud"),
 B("The hundred. Divide 450 by 15. One gun does the shooting of about 30 riflemen. That division is ours, so it says illustrative. The round goes to the gun.",
   "meter", kind="stack", title="ONE GUN, IN RIFLEMEN", rows=[{"label":"1 VICKERS","value":1,"unit":"gun","col":"#6f7780"},{"label":"RIFLEMEN","value":30,"unit":"about 30","col":"#8a7f4d"}],
   note="Our arithmetic: 450 ÷ 15", source="Wikipedia, Vickers machine gun · Mad minute", ov=S("Our arithmetic: 450 ÷ 15", illustrative=True, caption="HUNDRED")),
 B("Now a famous story. High Wood, August 1916. Ten Vickers guns are said to have fired one million rounds in twelve hours.",
   "caption", text="HIGH WOOD · 24 AUGUST 1916", small="The story: ten guns, a million rounds, twelve hours", ov=S("Unit history, 1919, via the Vickers Museum", stamp="LEGEND")),
 B("Two researchers went back to the war diary. It records about 99,500 rounds, roughly a tenth. The Vickers museum now rates the million as false.",
   "meter", kind="bar", title="HIGH WOOD: THE LEGEND AND THE DIARY", rows=[{"label":"THE LEGEND","value":1000000,"unit":"rounds","col":"#b9b9b9"},{"label":"THE WAR DIARY","value":99500,"unit":"rounds, about","col":"#6f7780"}],
   note="Verdict: the million is false", source="Fisher & Willis, 2019 · Vickers Museum", ov=S("Fisher & Willis, First World War Studies, 2019 · Vickers Museum")),
 B("The gun does not need the legend. Nearly a hundred thousand rounds in one night is still an enormous barrage. And rate wins on the measured numbers: 450 against 15.",
   "duel", a="mg", b="rifleman", attacker="mg", loser=None, beltOn="rifleman", light="night", ground="mud", ov=S("Fisher & Willis, 2019 · Wikipedia, Vickers machine gun")),
 B("Supply. Here the gun pays. 3 men to fire it, 6 to 8 to move and supply it, and about 4 litres of cooling water. This round goes to the rifleman.",
   "meter", kind="stack", title="WHAT ONE WEAPON NEEDS", rows=[{"label":"RIFLE","value":1,"unit":"man","col":"#8a7f4d"},{"label":"VICKERS","value":8,"unit":"men to move and supply (6–8); 3 fire it","col":"#6f7780"}],
   note="Water jacket about 4.3 litres", source="Wikipedia, Vickers machine gun", ov=S("Wikipedia, Vickers machine gun · Western Front Association", caption="SUPPLY")),
 B("Two rounds to one. The belt goes to the machine gunner. The lever is rate.",
   "belt", **{"from":"rifleman","to":"mg","lever":"RATE","rounds":["W","W","L"]}, lad=[9,8]),
 B("The loser's corner. The rifleman is still one man who can stand up and walk away with his weapon. The new champion is a team, tied to one spot.",
   "corner", who="rifleman", text="One man, one rifle. The gun needs three to fire and six more to move.", ov=S("Wikipedia, Vickers machine gun")),
]})
# ---------------- ch11 drone
ch.append({"id":"ch11","title":"The fighter who is not there","lad":[10,8],"beats":[
 B("The last challenger. Look at the field. The champion is at his gun. The other corner is empty.",
   "intro", who="mg", title="MACHINE GUNNER", l1="Vickers gun and crew", l2="Reach about 2 km", face="think", belt=True, ground="mud",
   ov={"chapter":"ROUND 10","sub":"THE FIGHTER WHO IS NOT THERE","caption":"CHALLENGER: NOT PRESENT","source":"Wikipedia, Vickers machine gun"}),
 B("He is an operator in goggles, somewhere else, flying a small drone by camera. We name no war, no country, no unit. Only measurements, so this is hypothetical too.",
   "intro", who="op", title="FPV DRONE + OPERATOR", l1="Small quadcopter, flown by camera", l2="Flies 5–15 km", face="neutral",
   ov=S("CSIS · West Point CTC Sentinel, 2025", stamp="HYPOTHETICAL")),
 B("The duel. The Vickers reaches about 2 kilometres. A typical drone of this kind flies 5 to 15. The operator sits outside the gun's reach from start to finish.",
   "range", a="op", b="mg", ra=[5000,15000], rb=[0,2000], label="THE OPERATOR IS OUT OF REACH", small="Vickers about 2 km · FPV drone 5–15 km",
   source="Wikipedia, Vickers machine gun · CSIS", ov=S("Wikipedia, Vickers machine gun · CSIS", caption="DUEL")),
 B("The gun can only shoot at the machine. The fighter himself is not there to be hit. The duel goes to the challenger.",
   "duel", a="op", b="mg", attacker="op", loser="mg", ground="mud"),
 B("The hundred. Same two numbers. A hundred guns cover 2 kilometres. A hundred operators sit 5 to 15 away. Illustrative, and the challenger's round.",
   "map", **{"def":"mg","att":"op","ring":2000,"orbit":10000,"ringLabel":"VICKERS about 2 km","orbitLabel":"FPV DRONE 5–15 km","labels":["HUNDRED"]},
   ov=S("Wikipedia, Vickers machine gun · CSIS", illustrative=True)),
 B("Supply. A drone like this typically costs under 500 dollars. A Vickers is reported at about 175 pounds in 1914. Different money, a century apart, on thin sources. Not scored.",
   "caption", text="SUPPLY: NOT SCORED", small="Drone: typically under $500 · Vickers: reported £175 in 1914", ov=S("West Point CTC · CSIS · Vickers price: secondary sources")),
 B("Two rounds to none. The belt goes to a fighter who never walked onto the field. The lever, for the third time, is reach.",
   "belt", **{"from":"mg","to":"op","lever":"REACH","rounds":["W","W","="]}, lad=[10,9], ov={"stamp":"HYPOTHETICAL"}),
 B("The loser's corner. A drone needs a link to its operator, and radio can be jammed. Some drones now trail a fibre-optic cable instead. The gunner needs only his hands.",
   "corner", who="mg", text="Nothing links him to his gun but his own hands. There is no signal to cut.", ov=S("CSIS: fibre-optic links and jamming")),
]})
# ---------------- ch12 finale
REACH = [{"id":"hunter","m":20,"label":"about 20 m"},{"id":"archer","m":50,"label":"30–50 m"},{"id":"legion","m":20,"label":"15–20 m"},
         {"id":"rider","m":150,"label":"about 150 m · one source"},{"id":"arq","m":100,"label":"about 100 m"},{"id":"rifleman","m":500,"label":"400–500 m"},
         {"id":"mg","m":2000,"label":"about 2 km"},{"id":"op","m":15000,"label":"5–15 km"}]
RS = "Milks 2019 · South Tyrol Museum · Wikipedia · Royal Armouries · Saunders 2001 · CSIS"
ch.append({"id":"ch12","title":"The ladder","lad":[10,9],"beats":[
 B("Now the whole ladder on one line. Spear, about 20 metres. Bow, 30 to 50. Javelin, 15 to 20. Steppe bow, about 150. Arquebus, about 100.",
   "reach", items=REACH[:5], title="REACH, RUNG BY RUNG", source=RS, ov={"chapter":"THE LADDER","sub":"20 METRES TO 15 KILOMETRES","source":RS}),
 B("Rifle, 400 to 500. Vickers, 2 kilometres. Drone, 5 to 15. The knight and the samurai are missing: we found no sourced reach for them.",
   "reach", items=REACH, title="REACH, RUNG BY RUNG", source=RS, ov=S(RS)),
 B("But look closely. The line dips twice. Twice the belt went to the shorter reach: once to a shield, once to a gun behind a cart.",
   "reach", items=REACH, title="THE LINE DIPS TWICE", source=RS, flick=[2,6]),
 B("Seven belt changes. Reach won three of them. Protection, mobility, cost and rate won one each. And the two most famous fighters on the ladder never held the belt at all.",
   "lineup", ids=ALL, champ="op", ov={"caption":"REACH 3 · PROTECTION 1 · MOBILITY 1 · COST 1 · RATE 1"}),
 B("Nobody on this ladder lost because he was weaker or less clever. Each one lost to a tool, a horse, a workshop or a supply line that changed the question.",
   "lineup", ids=ALL, champ="op"),
 B("And be clear about what we showed. Some of these fights are real or measured. The rest are hypothetical, and stamped. If you know a real battle we missed, send the source.",
   "lineup", ids=ALL, champ="op", ov={"caption":"REAL OR MEASURED · HYPOTHETICAL · NO CONTEST"}),
 B("The drone holds the belt today. Every champion before it looked just as safe.",
   "lineup", ids=ALL, champ="op", light="golden"),
 B("So tell us in the comments. Which rung did we get wrong? And what takes the belt from the drone? Winner stays on.",
   "endcard", question="Which rung did we get wrong? And what beats the drone?", ov={"fadeOut":True}),
]})

for c in ch:
    flat=[]
    for b in c["beats"]:
        flat += b if isinstance(b, list) else [b]
    c["beats"]=flat
ep = {"title":"Stone Age to Drone: Winner Stays On","bpm":84,
      "imgs":{"arrow":"img/met_717707_arrowhead.jpg","shield":"img/yale_5959_scutum.jpg","bow":"img/met_32139_bow.jpg"},"chapters":ch}

# ---------------- validator
P = {"payoff":{"champ","down","stand","stampAt","stamp"},"intro":{"who","title","l1","l2","vs","face","belt"},
 "duel":{"a","b","attacker","loser","action","wpn","n","counter","shieldArrows","beltOn"},"range":{"a","b","ra","rb","label","small","source"},
 "meter":{"kind","title","rows","note","source"},"map":{"def","att","ring","orbit","ringLabel","orbitLabel","labels","resupply","resupplyAt","resupplyLabel"},
 "dossier":{"img","title","l1","credit"},"quote":{"text","who"},"caption":set(),"belt":{"from","to","lever","rounds","standing"},
 "stay":{"champ","challenger","result","rounds"},"corner":{"who"},"wall":{"kind","who","vs","attack"},"lineup":{"ids","champ"},
 "rules":{"items","step"},"reach":{"items","title","source"},"endcard":{"question"}}
EXTRA={"text","shot","ov","lad","light","ground","flick","hold"}
OV={"source","illustrative","stamp","chapter","sub","caption","small","fadeIn","fadeOut"}
CAST=set(ALL)|{"knightF","riderF","samuraiF"}
FACES=set("neutral smug happy laugh grin shock angry sad nervous sly think determined wow scared".split())
errs=[]; total=0; rep=[]
def wc(t): return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9',.\-]*", t))
for c in ch:
    cw=0
    for i,b in enumerate(c["beats"]):
        tag=f'{c["id"]}#{i+1}'
        sh=b["shot"]
        if sh not in P: errs.append(f"{tag} bad shot {sh}"); continue
        # 'text' param collision: caption/corner/quote text is in template param; narration separate -> handled below
        bad=set(b)-EXTRA-P[sh]
        if bad: errs.append(f"{tag} bad params {bad}")
        if "ov" in b and set(b["ov"])-OV: errs.append(f"{tag} bad ov {set(b['ov'])-OV}")
        n=wc(b["text"]); cw+=n
        if b["text"] and not (9<=n<=33): errs.append(f"{tag} words {n}")
        if re.search(r"[()/~£$]|\bc\.", b["text"]): errs.append(f"{tag} forbidden char")
        if re.search(r"\d", b["text"]) and not b.get("ov",{}).get("source"): errs.append(f"{tag} digits no source: {b['text'][:50]}")
        for k in ("who","vs","a","b","attacker","loser","champ","challenger","from","to","def","att","beltOn"):
            v=b.get(k)
            if v is not None and v not in CAST: errs.append(f"{tag} cast {k}={v}")
        for k in ("down","stand","ids"):
            for v in b.get(k,[]):
                if v not in CAST: errs.append(f"{tag} cast {k}={v}")
        if b.get("face") and b["face"] not in FACES: errs.append(f"{tag} face")
        if sh=="duel" and b.get("action") not in (None,"charge","walkin"): errs.append(f"{tag} action")
        if sh=="meter" and b["kind"] not in ("bar","stack"): errs.append(f"{tag} kind")
        if sh=="wall" and b["kind"] not in ("wagon","stonewall"): errs.append(f"{tag} wallkind")
        if sh=="stay" and b["result"] not in ("loss","draw"): errs.append(f"{tag} result")
        if sh in("belt","stay") and any(r not in ("W","L","=") for r in b["rounds"]): errs.append(f"{tag} rounds")
        if sh=="dossier" and b["img"] not in ep["imgs"]: errs.append(f"{tag} img")
        if sh=="rules" and any(len(x.split())>6 for x in b["items"]): errs.append(f"{tag} rules item len")
    total+=cw; rep.append((c["id"],c["title"],len(c["beats"]),cw,round(cw/2.3/60+len(c['beats'])*0.5/60,1)))
# corner/caption 'text' collide with narration key -> restructure check
print("ERRS",errs); 
for r in rep: print(r)
print("TOTAL",total, "min", round(sum(r[4] for r in rep),1))
json.dump(ep, open(OUT,"w"), ensure_ascii=False, indent=1)
json.load(open(OUT))
