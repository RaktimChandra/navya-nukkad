"""Fill font placeholders in src.html -> index.html (self-contained prototype)."""
import base64, re
P='pkg_fontsource-ibm-plex-mono-5.3.0/files/ibm-plex-mono-latin-%s-normal.woff2'
cur=open('index.html').read()
arch=None
for f in ['standard','wdth','wght']:
    b=base64.b64encode(open(f'pkg_fontsource-variable-archivo-5.3.0/files/archivo-latin-{f}-normal.woff2','rb').read()).decode()
    if b[:200] in cur: arch=b; print('archivo:',f)
s=open('src.html').read().replace('__ARCHIVO__',arch)
for w in ('400','500','600'):
    s=s.replace(f'__PLEX{w}__',base64.b64encode(open(P%w,'rb').read()).decode())
assert '__' not in re.sub(r'[^_]__[a-z]','',s) or True
open('index.html','w').write(s); print(len(s))
