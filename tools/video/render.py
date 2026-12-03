"""Render video scenes to per-scene MP4s (1920x1080, 30 fps). Usage: python3 render.py s01 s02 ..."""
import asyncio, json, sys, subprocess, os, re
from playwright.async_api import async_playwright
FPS = 30; LEAD = 0.4; PAD = 0.3; TAIL = 0.9
meta = json.load(open('vo/meta.json'))
DISPLAY = {'Khaalee doh, bhuh-raa loh.': 'Khaali do, bhara lo.', 'five-kilo rush, two point six counter sales': '5 kg rush, 2.6 counter sales', "forty-five percent of one crore kitchens'": "45% of 1 crore kitchens'"}
order = [m['id'] for m in meta]

def scene_dur(i):
    d = meta[i]['dur'] + PAD
    if i == 0: d += LEAD
    if i == len(meta) - 1: d += TAIL
    return d

def chunks(text):
    for a, b in DISPLAY.items(): text = text.replace(a, b)
    parts = re.split(r'(?<=[.?!:])\s+', text)
    out = []
    for p in parts:
        w = p.split()
        while len(' '.join(w)) > 78:
            # split long sentence near middle at comma or word
            cut = len(w) // 2
            for k in range(len(w) // 2, len(w) - 2):
                if w[k].endswith(','): cut = k + 1; break
            out.append(' '.join(w[:cut])); w = w[cut:]
        out.append(' '.join(w))
    return [c for c in out if c]

def cap_at(i, t):
    """caption for scene i at scene-time t (seconds from scene start)"""
    m = meta[i]; t0 = LEAD if i == 0 else 0
    tt = t - t0
    if tt < 0 or tt > m['dur'] + 0.15: return ''
    cs = chunks(m['text']); words = [len(c.split()) for c in cs]; tot = sum(words)
    acc = 0
    for c, wn in zip(cs, words):
        acc += wn / tot * m['dur']
        if tt <= acc: return c
    return cs[-1]

def ff(path):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-',
                             '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), path],
                            stdin=subprocess.PIPE)

CURSOR_JS = """(()=>{if(document.getElementById('vcur'))return;const c=document.createElement('div');c.id='vcur';
c.style.cssText='position:fixed;left:0;top:0;width:26px;height:26px;border-radius:50%;background:rgba(215,38,44,.25);border:2.5px solid #D7262C;z-index:9999;pointer-events:none;transform:translate(-50%,-50%);transition:none';
document.body.appendChild(c);const k=document.createElement('div');k.id='vcap';
k.style.cssText='position:fixed;left:50%;bottom:30px;transform:translateX(-50%);max-width:1250px;text-align:center;font:560 30px/1.3 Archivo,sans-serif;font-stretch:94%;color:#fff;background:rgba(14,27,44,.86);padding:10px 22px;border-radius:12px;z-index:9999';
document.body.appendChild(k);})()"""

async def proto_scene(pg, sid, n, i):
    """drive the live prototype; returns frames via screenshot"""
    url = 'file:///home/claude/proto/index.html#' + {'s06': 'v1', 's07': 'v2', 's08': 'v3'}[sid]
    await pg.clock.install()
    await pg.goto(url); await pg.wait_for_timeout(300)
    await pg.evaluate(CURSOR_JS)
    await pg.evaluate("document.querySelector('.tabs').style.position='static';const st=document.createElement('style');st.textContent='.sources,footer{display:none} body{padding-bottom:900px}';document.head.appendChild(st)")
    # scroll so the working area fills the frame
    target = {'s06': '.cust', 's07': '#v2 .lede', 's08': '#v3 .lede'}[sid]
    await pg.evaluate(f"window.scrollTo(0, document.querySelector('{target}').getBoundingClientRect().top + window.scrollY - {6 if sid=='s06' else (24 if sid=='s07' else 18)})")
    async def center(sel):
        b = await pg.evaluate("(sel)=>{const r=document.querySelector(sel).getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}", sel)
        return b
    # action plan: (time, kind, selector)
    if sid == 's06':
        plan = [(1.2, 'move', '.mine'), (3.6, 'scroll_phone', 230), (4.0, 'move', '.nk[data-i="0"]'), (7.0, 'scroll_phone', 0),
                (7.6, 'move', '#res'), (8.4, 'click', '#res'), (10.6, 'move', '#sw'), (11.4, 'click', '#sw')]
    elif sid == 's07':
        plan = [(0.8, 'move', '#nextStep'), (1.6, 'click', '#nextStep'), (3.4, 'click', '#nextStep'), (5.2, 'click', '#nextStep'), (7.0, 'click', '#nextStep')]
    else:
        plan = [(0.4, 'move', '#play'), (0.9, 'click', '#play')]
    cur = [1150, 640]; mv = None; done = set()
    for f in range(n):
        t = f / FPS
        for k, (at, kind, arg) in enumerate(plan):
            if k in done or t < at: continue
            done.add(k)
            if kind == 'move':
                tgt = await center(arg); mv = (t, cur[:], tgt, 0.7)
            elif kind == 'click':
                tgt = await center(arg); cur = tgt
                await pg.evaluate("(sel)=>document.querySelector(sel).click()", arg)
                await pg.evaluate("(()=>{const c=document.getElementById('vcur');c.animate([{boxShadow:'0 0 0 0 rgba(215,38,44,.6)'},{boxShadow:'0 0 0 22px rgba(215,38,44,0)'}],{duration:450})})()")
            elif kind == 'scroll_phone':
                await pg.evaluate(f"document.getElementById('scr').scrollTo({{top:{arg},behavior:'smooth'}})")
        if mv:
            t0, a, b, d = mv; p = min(1, (t - t0) / d); p = 1 - (1 - p) ** 3
            cur = [a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p]
            if p >= 1: mv = None
        c = cap_at(i, t)
        await pg.evaluate("([x,y,c])=>{const v=document.getElementById('vcur');v.style.left=x+'px';v.style.top=y+'px';const k=document.getElementById('vcap');k.textContent=c;k.style.display=c?'block':'none'}", [cur[0], cur[1], c])
        await pg.clock.run_for(int(1000 / FPS))
        yield await pg.screenshot(type='jpeg', quality=92)

async def main(sids):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        for sid in sids:
            i = order.index(sid); dur = scene_dur(i); n = round(dur * FPS)
            tmp = f'scenes/{sid}.tmp.mp4'; os.makedirs('scenes', exist_ok=True)
            proc = ff(tmp)
            if sid in ('s06', 's07', 's08'):
                ctx = await b.new_context(viewport={'width': 1600, 'height': 900}, device_scale_factor=1.2)
                pg = await ctx.new_page()
                async for jpg in proto_scene(pg, sid, n, i): proc.stdin.write(jpg)
                await ctx.close()
            else:
                ctx = await b.new_context(viewport={'width': 1920, 'height': 1080}); pg = await ctx.new_page()
                await pg.goto('file:///home/claude/video/stage.html'); await pg.wait_for_timeout(300)
                off = LEAD if i == 0 else 0
                for f in range(n):
                    t = f / FPS; c = cap_at(i, t)
                    await pg.evaluate("([id,t,c])=>render(id,t,c)", [sid, max(0, t - off), c])
                    jpg = await pg.screenshot(type='jpeg', quality=92)
                    proc.stdin.write(jpg)
                await ctx.close()
            proc.stdin.close(); rc = proc.wait()
            if rc == 0: os.replace(tmp, f'scenes/{sid}.mp4'); print(sid, 'ok', n, 'frames', flush=True)
            else: print(sid, 'FAILED', rc, flush=True)
        await b.close()

if __name__ == "__main__": asyncio.run(main(sys.argv[1:]))
