"""DRAFT, awaiting the user's approval. spk: q = asker (af_heart timbre), a = narrator (bm_fable timbre)"""
SEG=[
 dict(id='h1',spk='q',sc='W',ttl='',say="How did a twenty-one-year-old end the Roman Empire?",hook=True),
 dict(id='a1',spk='a',sc='R',when='1453',ttl='What was left of Rome',say="Fourteen fifty-three. The Eastern Roman Empire is down to one great city and a few scraps of land."),
 dict(id='a2',spk='a',sc='C',when='1453',ttl='The walls',say="But for a thousand years, no army has taken these land walls by storm."),
 dict(id='b1',spk='a',sc='C',when='April 1453',ttl='The sultan arrives',say="Now Sultan Mehmed the Second arrives, with tens of thousands of men. Inside, about eight thousand wait."),
 dict(id='c1',spk='a',sc='W',when='April 1453',ttl='The great cannon',say="He brings a cannon eight metres long. They say its maker had offered it to the emperor first."),
 dict(id='c2',spk='a',sc='W',when='April 1453',ttl='Smash, patch, repeat',say="It smashes the outer wall. But it fires only a few times a day, and the defenders keep patching the holes."),
 dict(id='q2',spk='q',sc='H',when='April 1453',ttl='Why not by sea?',say="So why not sail into the harbour?"),
 dict(id='d1',spk='a',sc='H',when='April 1453',ttl='The chain',say="Because of this. A giant chain across the water."),
 dict(id='d2',spk='a',sc='H',when='22 April 1453',ttl='Ships over the hill',say="So Mehmed goes around it, by land. His men drag about seventy ships up a hill, over greased logs."),
 dict(id='d3',spk='a',sc='H',when='22 April 1453',ttl='Behind the chain',say="Then down into the harbour, behind the chain. Now the harbour wall needs guards too, and the land wall grows thinner."),
 dict(id='e1',spk='a',sc='N',when='29 May 1453',ttl='The last assault',say="Twenty-ninth of May, long before dawn. The attack comes in waves. The first is thrown back. So is the second."),
 dict(id='e2',spk='a',sc='N',when='29 May 1453',ttl='The Janissaries',say="Then come the Janissaries, the sultan's best. The defenders' commander is badly wounded, and the line breaks."),
 dict(id='e3',spk='a',sc='N',when='29 May 1453',ttl='The city falls',say="By morning, it's over. The last emperor dies in the fighting. The city is sacked, and thousands are enslaved."),
 dict(id='q3',spk='q',sc='M',when='Why it matters',ttl='Why does it matter?',say="And why does it still matter?"),
 dict(id='f1',spk='a',sc='M',when='Why it matters',ttl='A new capital',say="Because the Roman Empire of the East was finished. And its city became the Ottoman capital, for centuries."),
 dict(id='f2',spk='a',sc='W',when='Why it matters',ttl='Walls were not enough',say="And in the age of gunpowder, even the best walls were no guarantee."),
 dict(id='z1',spk='q',sc='Z',say="Which battle should we fight next? Tell us below."),
 dict(id='z2',spk='a',sc='H',when='1453',ttl='The end of an empire',say="One cannon, seventy ships over a hill, and one very young sultan."),
]
if __name__=='__main__':
    n=sum(len(s['say'].replace('-',' ').split()) for s in SEG);print(n,'words, about',round(n/2.45+len(SEG)*.28),'s')
