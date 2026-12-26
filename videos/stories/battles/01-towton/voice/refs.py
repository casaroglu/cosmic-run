import sys,os,soundfile as sf
sys.path.insert(0,os.path.expanduser("~/cosmic-run/.claude/skills/story-video/scripts"))
import build_audio as B
sf.write('ref_q.wav',B.tts("Wait, so two kings wanted the same crown? And they fought for it in the middle of a snowstorm? How did anyone even survive that day?","af_heart",.95),B.SR)
sf.write('ref_a.wav',B.tts("The army stood on the ridge before dawn, and nobody spoke. They had marched for weeks through the cold. By nightfall, the kingdom would belong to one man, and the river below would run red.","bm_fable",.95),B.SR)
