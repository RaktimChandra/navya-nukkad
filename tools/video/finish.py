"""Build narration track aligned to rendered scene lengths, then join scenes and mux. Usage: python3 finish.py [out.mp4]"""
import json, subprocess, sys, numpy as np, soundfile as sf
from render import meta, scene_dur, FPS, LEAD
OUT = sys.argv[1] if len(sys.argv) > 1 else 'vortexxx_HP-NAVYA_video.mp4'
SR = 24000; parts = []
for i, m in enumerate(meta):
    a, sr = sf.read(f'vo/{m["id"]}.wav'); assert sr == SR, sr
    if a.ndim > 1: a = a.mean(1)
    n = round(scene_dur(i) * FPS); L = int(round(n / FPS * SR))
    lead = int(LEAD * SR) if i == 0 else 0
    seg = np.zeros(L); seg[lead:lead + len(a)] = a[:L - lead]; parts.append(seg)
sf.write('vo_full.wav', np.concatenate(parts), SR)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'joined.mp4'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'joined.mp4', '-i', 'vo_full.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-ac', '1', '-movflags', '+faststart', '-shortest', OUT], check=True)
print('done', OUT)
