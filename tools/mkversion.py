"""Stamp a build: www/version.json (file hashes for hot update) + <meta name=xv> in index.html.  python mkversion.py <www> <v>"""
import sys, os, hashlib, json, re
www, v = sys.argv[1], int(sys.argv[2])
files = {}
for dp, dn, fn in os.walk(www):
    for f in fn:
        p = os.path.relpath(os.path.join(dp, f), www).replace(os.sep, '/')
        if p in ('version.json', 'index.html') or p.endswith('.m4a'): continue
        files[p] = hashlib.sha1(open(os.path.join(dp, f), 'rb').read()).hexdigest()[:12]
json.dump({'v': v, 'files': files}, open(os.path.join(www, 'version.json'), 'w'), separators=(',', ':'))
ix = os.path.join(www, 'index.html'); s = open(ix, encoding='utf-8').read()
open(ix, 'w', encoding='utf-8').write(re.sub(r'<meta name="xv" content="\d*">', f'<meta name="xv" content="{v}">', s))
print('version', v, len(files), 'files')
