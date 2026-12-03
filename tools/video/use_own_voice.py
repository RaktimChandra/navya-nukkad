"""Swap the synthetic narration for the team's own recordings and re-time the video.

Usage: python3 use_own_voice.py <folder with s01.* ... s10.*> [out.mp4]

Each take is trimmed of leading/trailing silence, high-passed, levelled, and written to vo/sXX.wav.
The original synthetic takes are kept in vo_tts/. Scene lengths follow the new takes, so every
scene is re-rendered; captions keep the scripted text. The finished video must stay under 2:00.
"""
import glob, json, os, shutil, subprocess, sys
import soundfile as sf

SRC = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else 'vortexxx_HP-NAVYA_video_ownvoice.mp4'
FIXED = 0.4 + 0.3 * 10 + 0.9          # LEAD + PAD per scene + TAIL, from render.py
LIMIT = 119.5                         # seconds, hard ceiling for a "two-minute" video
meta = json.load(open('vo/meta.json'))
if not os.path.isdir('vo_tts'): shutil.copytree('vo', 'vo_tts')

TRIM = ('highpass=f=80,'
        'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,'
        'areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse,'
        'loudnorm=I=-18:TP=-2:LRA=9')

def take(sid):
    hits = [p for p in glob.glob(os.path.join(SRC, sid + '.*')) if not p.endswith('.txt')]
    if not hits: sys.exit(f'missing take for {sid} in {SRC}')
    return hits[0]

def process(tempo):
    for m in meta:
        af = TRIM + (f',atempo={tempo:.3f}' if abs(tempo - 1) > 1e-3 else '')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', take(m['id']), '-af', af, '-ac', '1', '-ar', '24000', f'vo/{m["id"]}.wav'], check=True)
        a, sr = sf.read(f'vo/{m["id"]}.wav'); m['dur'] = round(len(a) / sr, 2)
    return sum(m['dur'] for m in meta) + FIXED

total = process(1.0)
print('takes:', [(m['id'], m['dur']) for m in meta], f'video ≈ {total:.1f} s')
if total > LIMIT:
    tempo = total / LIMIT * 1.005
    if tempo > 1.08:
        sys.exit(f'Takes are {total - LIMIT:.1f} s too long to fix by speeding up. Re-record the longest scenes a little faster.')
    print(f'speeding all takes by {tempo:.3f}x to fit under 2:00')
    total = process(tempo)
json.dump(meta, open('vo/meta.json', 'w'), indent=1)
subprocess.run([sys.executable, 'render.py'] + [m['id'] for m in meta], check=True)
subprocess.run([sys.executable, 'finish.py', OUT], check=True)
print(f'done: {OUT} (≈{total:.1f} s). To go back to the synthetic voice: copy vo_tts/* to vo/ and re-run render.py + finish.py.')
