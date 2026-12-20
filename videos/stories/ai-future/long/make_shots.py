import json, re
W = json.load(open("work/words.json"))
norm = lambda s: re.sub(r"[^a-z0-9'-]", "", s.lower())
toks = [norm(w["w"]) for w in W]
A = [
("I asked Claude what the world","ask"),("So I asked it something","years"),("And I told it","honest"),("Deal. One","deal"),("I'll give you odds","odds"),
("Okay. Five years","title1"),("In twenty twenty-three, a research","vall"),("By twenty thirty-one, copying","scam"),("Isn't that already","meQ"),("It's started.","fbi"),("It sounds boring","pass"),
("Okay. Now the good","meQ"),("The big change","chart"),("And in five years","meQ"),("If the trend holds, days","week"),("If the trend holds.","meQ"),("Right. Trends like","bend"),
("So what happens to jobs","meQ"),("Beginner jobs feel","junior"),("And if I'm not a junior","meQ"),("Experienced people","senior"),("The longer-term risk","ladder"),
("What about doctors","meQ"),("Already happening quietly","doctor"),("And every kid with a phone","tutor"),("What's the cost","meQ"),("Electricity, for one","power"),("And trust.","trust"),
("So, five years from now","meQ"),("So, AI won't take","take1"),
("Ten years. Twenty thirty-six","title2"),("Here's my headline","headline"),("That's a huge claim","meQ"),("It is. And notice","slow"),("But a team that needs","team"),
("Which jobs are safest","meQ"),("Jobs with hands","hands"),("Robots will run warehouses","warehouse"),("Your kitchen is not","kitchen"),
("Medicine?","meQ"),("This is where I'm most hopeful","drug"),("Trials take years","pharmacy"),("And the bad side?","meQ"),("Three things worry me","hack"),("Second, cheap surveillance","surv"),
("Third, money","money"),("So who wins","meQ"),("That's not a forecast","vote"),("I can tell you the pie","pie"),("Will people get lazier","meQ"),("Some skills will fade","map"),
("The real danger is fading","fading"),("The fix is old-fashioned","practice"),("So, ten years from now","meQ"),("So, the question won't be","take2"),
("Twenty years. Twenty forty-six","title3"),("Honesty first","errorbars"),("You might be the last","village"),("And robots?","meQ"),("By twenty forty-six, I expect robots","farm"),
("That last one matters","care"),("What about science","meQ"),("Research that takes decades","science"),("Now the bad","meQ"),("If work disappears","meaning"),("Second, complexity","grid"),
("Third, power","power3"),("And AI going rogue","meQ"),("Not like the movies","rogue"),("How likely is that","meQ"),("I can't give you honest odds","noodds"),("So, twenty years from now","meQ"),("So, the hardest job","take3"),
("Fifty years. Twenty seventy-six","title4"),("I don't know. Fifty years ago","y1976"),("Anyone giving you a confident","seller"),("So guess","meQ"),("Then I'll give you two","fork"),
("Future one.","future1"),("Future two.","future2"),("Which one happens","meQ"),("Honestly, both are possible","mix"),("But here's the part","decide"),("And you? Where are you","meQ"),("Long replaced","museum"),
("So I asked an AI about the future","outro"),("Then here's what you can do","todo"),("Five years: protect","recap"),("If this made you think","cta")]
pos = 0; out = []
for phrase, name in A:
    p = [norm(x) for x in phrase.split()]
    for i in range(pos, len(toks)):
        if toks[i:i+len(p)] == p: break
    else: raise SystemExit("not found: " + phrase)
    s = W[i]["s"] - (1.35 if name.startswith("title") else 0); out.append([round(max(0, s - 0.15), 2), name]); pos = i + len(p)
end = W[-1]["e"] + 1.4
fr = round(end * 30)
open("shots.js", "w").write("export const SHOTS = " + json.dumps(out) + ";\nexport const END = " + str(fr) + ";\n")
print(len(out), "shots, END", fr)
# also for title shots: chapter cards appear in the gap BEFORE the line, so start title shots at previous line end
