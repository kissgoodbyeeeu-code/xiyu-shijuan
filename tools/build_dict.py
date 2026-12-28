"""Build www/dict/dict.json from dictsrc/*.txt.
Entry: {i, w, p, z, e:[es, zh], t:'c'|'e', l:'A1', u:1, v?:irregular note, o:[places]}
forms: every word form found in papers / lesson texts / grammar -> entry index (for tap-to-look-up)
pw:    paper id -> entry indexes that occur in it (for 本卷生词)
python build_dict.py <dictsrc> <www>"""
import json, re, os, sys, glob, collections
try:
    import simplemma
except ImportError:
    simplemma = None
SRC, WWW = sys.argv[1], sys.argv[2]
LV = ['A1', 'A2', 'B1', 'B2']
W = re.compile(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]+")
ART = re.compile(r'^(el|la|los|las|un|una)\s+', re.I)

irr = {}
for line in open(os.path.join(SRC, 'irr.txt'), encoding='utf-8'):
    if line.strip() and not line.startswith('#'):
        k, v = line.rstrip('\n').split('|', 1); irr[k.strip()] = v.strip()

def heads(w):
    """'el actor / la actriz' -> {actor, actriz}; 'chino, -a' -> {chino, china}; 'el, la' -> {el, la}"""
    out = set()
    if '(se)' in w: return heads(w.replace('(se)', '')) | heads(w.replace('(se)', 'se'))
    w = re.sub(r'\s*\([^)]*\)', '', w).strip('¡!¿? ')
    for part in re.split(r'\s*/\s*', w):
        part = part.strip()
        m = re.match(r'^(.+?),\s*-(\w+)$', part)
        if m:
            base, suf = ART.sub('', m.group(1)).strip(), m.group(2)
            out.add(base.lower())
            if base.endswith('o'): out.add((base[:-1] + suf).lower())
            elif base.endswith(('or', 'ón', 'án', 'és', 'ín')):
                b2 = base.translate(str.maketrans('óáéí', 'oaei')); out.add((b2 + suf).lower())
            else: out.add((base + suf).lower())
            continue
        for x in part.split(','):
            x = ART.sub('', x.strip()).strip()
            if x: out.add(x.lower())
    return out

E = []
for lv in LV:
    for f in sorted(glob.glob(os.path.join(SRC, f'{lv.lower()}_*.txt'))):
        u = int(re.search(r'_(\d+)\.txt$', f).group(1))
        for line in open(f, encoding='utf-8'):
            line = line.strip()
            if not line or line.startswith('#'): continue
            p = line.split('|')
            assert len(p) == 6, (f, line)
            w, pos, zh, ex, exz, t = [x.strip() for x in p]
            e = {'w': w, 'p': pos, 'z': zh, 'e': [ex, exz], 't': t, 'l': lv, 'u': u}
            h = heads(w)
            for k in h:
                if k in irr: e['v'] = irr[k]
            e['_h'] = h
            E.append(e)

# head word -> entry (first definition wins, i.e. the lowest level)
head = {}
for i, e in enumerate(E):
    e['i'] = i
    for h in e['_h']: head.setdefault(h, i)
    # multi-word heads ("darse prisa") are looked up by their first word only when nothing else matches
dups = [k for k, v in collections.Counter(h for e in E for h in e['_h']).items() if v > 1]

def find(form):
    f = form.lower()
    if f in head: return head[f]
    cands = []
    if simplemma: cands.append(simplemma.lemmatize(f, lang='es'))
    if f.endswith('es'): cands += [f[:-2], f[:-1]]
    if f.endswith('s'): cands.append(f[:-1])
    if f.endswith('a'): cands.append(f[:-1] + 'o')
    if f.endswith('as'): cands.append(f[:-2] + 'o')
    for c in list(cands):
        if c.endswith(('ar', 'er', 'ir')): cands.append(c + 'se')
    for c in cands:
        if c in head: return head[c]
    return None

def texts_of(o, acc):
    if isinstance(o, str):
        if not re.search(r'[\u3000-\u9fff]', o): acc.append(re.sub(r'<[^>]+>', ' ', o))
    elif isinstance(o, list):
        for x in o: texts_of(x, acc)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k in ('e', 'id', 'img', 'zh', 'theme', 'title', 'focus', 'explain', 'units', 'type', 'p', 'les', 'li', 'no', 'level', 'a', 'pts'): continue
            texts_of(v, acc)

forms, occ, pw, miss = {}, collections.defaultdict(list), {}, collections.Counter()
def scan(texts, place):
    seen = set()
    for t in texts:
        for x in W.findall(t):
            if x[0].isupper() and x.lower() not in head and not any(c.islower() for c in x[1:2]): continue
            i = find(x)
            if i is None:
                if x[0].islower(): miss[x.lower()] += 1
                continue
            forms[x.lower()] = i
            if i not in seen:
                seen.add(i)
                if place and len(occ[i]) < 8: occ[i].append(place)
    return seen

idx = json.load(open(os.path.join(WWW, 'papers', 'index.json')))
for lv in LV:
    for p in idx.get(lv, []):
        d = json.load(open(os.path.join(WWW, 'papers', p['id'] + '.json')))
        acc = []; texts_of(d['sections'], acc)
        s = scan(acc, ['p', p['id']])
        pw[p['id']] = sorted(s)
    wj = os.path.join(WWW, 'words', lv.lower() + '.json')
    if os.path.exists(wj):
        for u in json.load(open(wj))['units']:
            acc = [pp[0] for t in u['texts'] for pp in t['p']]
            scan(acc, ['w', f"{lv}-{u['n']}"])
    lj = os.path.join(WWW, 'learn', lv.lower() + '.json')
    if os.path.exists(lj):
        acc = []; texts_of(json.load(open(lj))['units'], acc); scan(acc, None)
for e in E:
    scan([e['e'][0]], None)
    if occ.get(e['i']): e['o'] = occ[e['i']]
    del e['_h']
for e in E: e.pop('i', None)
os.makedirs(os.path.join(WWW, 'dict'), exist_ok=True)
json.dump({'v': 1, 'entries': E, 'forms': forms, 'pw': pw}, open(os.path.join(WWW, 'dict', 'dict.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
c = collections.Counter((e['l'], e['t']) for e in E)
print('entries', len(E), dict(c), 'forms', len(forms))
print('duplicate heads', len(dups), dups[:20])
print('top missing', [w for w, n in miss.most_common(60)])
