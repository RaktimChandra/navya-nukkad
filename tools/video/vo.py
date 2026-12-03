import json, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/tts/kokoro-v1.0.onnx','/home/claude/tts/voices-v1.0.bin')
voice=0.6*k.get_voice_style('am_michael')+0.4*k.get_voice_style('am_onyx')
S=[
("s01","HPCL wants HP Navya in one crore kitchens within five years. Selling the cylinder is the easy part. The real test is the second refill. And the ninth."),
("s02","The demand is already at the door. About three crore consumers now need a biometric check for subsidised refills. And seventeen lakh small cylinders sold in under four weeks, to people with only an ID."),
("s03","But the cylinder is no longer a moat. IndianOil's XtraLite NOW is a comparable ten-kilo composite at a comparable price, refilled at select outlets and kiranas. Count outlets, and IndianOil wins."),
("s04","Small cylinders have been allowed at fuel pumps since 2013, yet walk-in never took off. You can't see which outlet has a full one. Each can hold about ten without a licence. And the distributor earns on delivery, not on a walk-in swap."),
("s05","So we built Navya Nukkad. Khaalee doh, bhuh-raa loh. Hand over the empty, take a full one."),
("s06","Refill Radar predicts your empty day from your refill history, and holds a full Navya at the nearest HP outlet, with live stock, cylinder by cylinder. Order in HP Pay, or on Instamart. Collect at the corner."),
("s07","At the counter, four scans close the swap in about two minutes. Every swap is credited to the territory distributor, so walk-in stops eating his income. He becomes the restocker."),
("s08","The control tower sees every cylinder. When a rack drops to four, a milk-run tops it back to ten."),
("s09","Does it fit? At the pace distributors ran in April's five-kilo rush, two point six counter sales a day, HPCL's own outlets and distributors can serve forty-five percent of one crore kitchens' refills as walk-in."),
("s10","We'll prove it in ninety days on Chennai's OMR and GST corridor. HP Navya, a hundred times bigger. One swap at a time. Team vortexxx."),
]
import sys
ONLY=set(sys.argv[1:])
meta=json.load(open('vo/meta.json')) if ONLY else []
meta_by={m['id']:m for m in meta}
SUB=[('HP Navya','HP Nuv-yaa'),('Navya Nukkad','Nuv-yaa Nook-kud'),('a full Navya','a full Nuv-yaa'),('nukkads','Nook-kuds'),('Khaalee doh, bhuh-raa loh','Kaa-lee doh, buh-raa loh'),('lakh','laakh'),('kiranas','kee-raa-nas'),("Chennai's OMR and GST corridor","Chennai's O. M. R. and G. S. T. corridor"),('Team vortexxx','Team vortex')]
def speak(t):
    for a,b in SUB: t=t.replace(a,b)
    return t
out=[]
for sid,t in S:
    if ONLY and sid not in ONLY: out.append(meta_by[sid]); continue
    a,sr=k.create(speak(t),voice=voice,speed=1.04,lang='en-us')
    a=a/ max(1e-6,np.abs(a).max())*0.89
    sf.write(f'vo/{sid}.wav',a,sr); out.append({'id':sid,'text':t,'dur':round(len(a)/sr,2)})
meta=out
json.dump(meta,open('vo/meta.json','w'),indent=1)
print([(m['id'],m['dur']) for m in meta], 'total', round(sum(m['dur'] for m in meta),1))
