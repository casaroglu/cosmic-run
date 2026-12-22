from people import *
LOOK=dict(
 grandma=dict(skin='#e3a98a',red=[1.0,.55,.50],lip='#b0514d',ear=.74,earx=.84,earz=-.02,earout=30,spots=1,iriscol='#4f7f9c',iris=.52,browN=230,browW=.075,browL=.13,browCol='#d9d2c8',browMess=.9,teeth='#e6d9bd',lash='#5a4a42',nlash=26,lashL=.06,lidtint=[.92,.60,.52]),
 tommy=dict(skin='#e2a27c',red=[.95,.52,.40],lip='#b4605a',ear=.80,earx=.80,earz=0,earout=52,freckles=1,iriscol='#5a3a1c',iris=.56,browN=420,browW=.085,browL=.115,browCol='#4a2412',browR=.0075,teeth='#f3ead8',toothw=.090,gap=.022,nlash=34,lashL=.06,rough=.42,lidtint=[.90,.60,.50]))
EXPR=dict(
 neutral=dict(lidU=.50,lidL=.46),
 joy=dict(smile=1.0,jaw=.38,lipUp=.7,lidU=.60,squint=.8,browOut=.7,browIn=.35),
 fear=dict(browIn=1.35,browOut=.5,furrow=.35,lidU=1.02,lidL=.68,stretch=.55,jaw=.42,sad=.35,lipDn=.4,tear=.6),
 grief=dict(browIn=1.5,furrow=.6,lidU=.42,tilt=.30,sad=1.1,chin=1,press=.3,tear=1,squint=.5,gy=-.1),
 shock=dict(browIn=1.1,browOut=1.3,lidU=1.12,lidL=.74,jaw=1.0,pucker=.35),
 smirk=dict(smileR=.9,smileL=.2,browOut=.8,lidU=.55))
def make(who): return Person(who,grandma() if who=='grandma' else tommy(),LOOK[who])
