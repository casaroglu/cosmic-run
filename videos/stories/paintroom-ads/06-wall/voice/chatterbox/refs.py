import sys,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.path.expanduser("~/cosmic-run/.claude/skills/story-video/scripts"))
import build_audio as B
SR=B.SR
mom=B.tts("Oh, sweetheart. I only left the room for five minutes. It was so quiet in here, and now... well, look at this wall. It's really something, isn't it?","af_heart",.90); sf.write('ref_mom.wav',mom,SR)
s=B.tts("It wasn't me, I promise! I was just looking at the paint, and then she gave me the brush, and it was so much fun, Mommy!","af_sarah",.90); sf.write('ref_sarah.wav',s,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','ref_sarah.wav','-af','asetrate=24000*1.27,aresample=24000,atempo=0.84','-ac','1','ref_leo.wav'],check=True)
