"""Collect every Spanish clip the app can play. The rules here MUST match SAY.* in www/app.js:
clean() -> sentences() -> key().  Usage: python tts_texts.py <www-dir> > clips.tsv  (key<TAB>text)"""
import json, glob, re, html, sys, os

def clean(s):
    s = re.sub(r'<span[^>]*float[^>]*>.*?</span>', '', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()

END = re.compile(r'[.!?…]+[»”"\')]*\s+')
def sentences(t):
    t = clean(t); out = []; st = 0
    for m in END.finditer(t):
        nx = t[m.end():m.end() + 1]
        if nx and not nx.islower():
            out.append(t[st:m.end()].strip()); st = m.end()
    out.append(t[st:].strip())
    return [x for x in out if re.search(r'[A-Za-zÁÉÍÓÚÑáéíóúñü]', x)]

def word_say(w):
    w = re.sub(r',\s*-\w+', '', w)
    w = re.sub(r'\([^)]*\)', '', w)
    w = w.replace(' / ', ', ').replace('/', ', ')
    return clean(w)

def fnv(b, h):
    for c in b: h = ((h ^ c) * 16777619) & 0xffffffff
    return h
def key(t):
    b = t.encode('utf-8')
    return '%08x%08x' % (fnv(b, 2166136261), fnv(b, 3735928559))

CJK = re.compile(r'[　-鿿＀-￯]')
def collect(www):
    S = []
    add_s = lambda t: S.extend(sentences(t))
    def add_w(w):
        x = word_say(w)
        if x and not CJK.search(x): S.append(x)
    fill = lambda text, f: [re.sub(r'\{(\d+)\}', lambda m: f(int(m.group(1))), p) for p in text]
    for f in sorted(glob.glob(os.path.join(www, 'papers', '*-*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        for s in d['sections']:
            t = s['type']
            if t == 'reading':
                for p in s['passages']:
                    for x in p['body']: add_s(x)
            elif t == 'qa':
                for x in s['body']: add_s(x)
            elif t == 'cloze':
                for x in fill(s['text'], lambda n: s['items'][n]['o'][s['items'][n]['a']]): add_s(x)
            elif t == 'seven':
                for x in fill(s['text'], lambda n: s['options'][s['items'][n]['a']]): add_s(x)
            elif t == 'vocab':
                for x in fill(s['text'], lambda n: s['words'][n]): add_s(x)
            elif t == 'seven':
                pass
            # question stems & options (tap-to-hear); blank -> '…' before submit, answer after
            if t in ('mc', 'reading', 'wordbank', 'qa'):
                qs = s['items'] if t != 'reading' else [q for p in s['passages'] for q in p['items']]
                for q in qs:
                    st = q.get('s') or ''
                    if not st: continue
                    add_s(re.sub(r'_{3,}', '…', st))
                    ans = (q['o'][q['a']] if 'o' in q else (q['a'][0] if isinstance(q['a'], list) else None)) if t != 'qa' else None
                    if ans and re.search(r'_{3,}', st): add_s(re.sub(r'_{3,}', ans, st))
                    for o in q.get('o', []) if t != 'qa' else []: add_s(re.sub(r'<[^>]+>', '', str(o)))
            if t == 'seven':
                for o in s['options']: add_s(o)
        for v in d.get('vocab', []): add_w(v[0])
    for f in sorted(glob.glob(os.path.join(www, 'words', '*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        for u in d['units']:
            for tx in u['texts']:
                for p in tx['p']:
                    m = re.match(r'^([A-ZÁÉÍÓÚÑ][A-Za-z0-9_áéíóúñ]*(?: [A-ZÁÉÍÓÚÑ][A-Za-z0-9_áéíóúñ]*)?): (.*)$', p[0])
                    add_s(m.group(2) if m else p[0])
                for w in tx['w']: add_w(w[0])
    for f in sorted(glob.glob(os.path.join(www, 'learn', '*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        for u in d['units']:
            for b in u['body']:
                for e in b.get('ex', []): add_s(e[0])
        for th in d.get('vocab', []):
            for w in th['w']:
                add_w(w[0])
                if len(w) > 3 and w[3]: add_s(w[3])
    seen = {}
    for x in S:
        if not CJK.search(x) and x not in seen: seen[x] = key(x)
    return seen

def collect_dict(www):
    """Dictionary words and example sentences (built into the default voice only)."""
    f = os.path.join(www, 'dict', 'dict.json')
    if not os.path.exists(f): return {}
    S = []
    for e in json.load(open(f, encoding='utf-8'))['entries']:
        x = word_say(e['w'])
        if x and not CJK.search(x): S.append(x)
        S.extend(sentences(e['e'][0]))
    f = os.path.join(www, 'chunk', 'chunk.json')
    if os.path.exists(f):   # 句块、替换、组合（表达训练）
        d = json.load(open(f, encoding='utf-8'))
        for b in d['b']:
            S.append(clean(b['s']))
            for x in b['x']: S.extend(sentences(re.sub(r'[\[\]]', '', x[0])))
        for p in d['p']:
            S.extend(sentences(p['b'][0]))
            for x in p['s']: S.extend(sentences(x[1][0]))
        for c in d['c']: S.extend(sentences(c['a'][0]))
    seen = {}
    for x in S:
        if not CJK.search(x) and x not in seen: seen[x] = key(x)
    return seen

if __name__ == '__main__':
    clips = collect_dict(sys.argv[1]) if '--dict' in sys.argv else collect(sys.argv[1])
    for t, k in clips.items(): print(f'{k}\t{t}')
