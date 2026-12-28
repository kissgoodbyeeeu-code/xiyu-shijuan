"""Build www/chunk/chunk.json from chunksrc/*.txt (see the header of a1_1.txt for the line format).
b: 句块 {k,t,w,s,z,x:[[es with [gap], zh],..],tip,l,u}   p: 句型替换 {k,n,z,tip,b:[es,zh],s:[[cue,[answers],zh],..],q,h,l,u}
c: 组合 {k,z,p:[pieces],a:[answers],l,u}   nm: proper nouns (keep their capital in word tiles)
python build_chunks.py <chunksrc> <www>"""
import json, re, os, sys, glob, collections
SRC, WWW = sys.argv[1], sys.argv[2]
CJK = re.compile(r'[　-鿿＀-￯]')
def expand(s):
    """'cansad{a/o}' -> ['cansada', 'cansado']; every {} in a sentence switches together"""
    ops = re.findall(r'\{([^}]*)\}', s)
    if not ops: return [s]
    n = max(len(o.split('/')) for o in ops)
    return [re.sub(r'\{([^}]*)\}', lambda m: m.group(1).split('/')[min(i, len(m.group(1).split('/')) - 1)], s) for i in range(n)]
def answers(main, alt=''):
    out = []
    for x in [main] + [a for a in alt.split(';;')]:
        for y in expand(x.strip()):
            if y and y not in out: out.append(y)
    return out
def say(w):
    """what the voice reads for a chunk title"""
    w = re.sub(r'\s*\+.*$', '', w); w = re.sub(r'（[^）]*）', '', w)
    if CJK.search(w): w = CJK.sub('', w)
    w = w.replace(' … ', ', ').replace('…', '').replace(' / ', ', ')
    return re.sub(r'\s+([?!])', r'\1', re.sub(r'(,\s*)+', ', ', re.sub(r'\s+', ' ', w))).strip(' ,')
B, P, C = [], [], []; cur = None
for f in sorted(glob.glob(os.path.join(SRC, 'a?_?.txt')) + glob.glob(os.path.join(SRC, 'b?_?.txt'))):
    lv, u = os.path.basename(f)[:2].upper(), int(os.path.basename(f)[3])
    for ln, line in enumerate(open(f, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'): continue
        c = line.split('|'); at = f'{os.path.basename(f)}:{ln}: {line[:70]}'
        if c[0] in 'fpcs' and len(c[0]) == 1:
            assert len(c) in (7, 8), at
            for x in (c[3], c[5]): assert x.count('[') == x.count(']') >= 1, at
            for x in (c[4], c[6]): assert CJK.search(x), at
            B.append({'k': f'{lv}-{u}|{c[1]}', 't': c[0], 'w': c[1], 's': say(c[1]), 'z': c[2], 'x': [[c[3], c[4]], [c[5], c[6]]], 'tip': c[7] if len(c) > 7 else '', 'l': lv, 'u': u})
        elif c[0] == 'P':
            assert len(c) == 4, at
            cur = {'k': f'{lv}-{u}|P|{c[1]}', 'n': c[1], 'z': c[2], 'tip': c[3], 'b': None, 's': [], 'q': '', 'h': '', 'l': lv, 'u': u}; P.append(cur)
        elif c[0] == '=': assert len(c) == 3, at; cur['b'] = [answers(*(c[1].split(';;', 1)))[0], c[2]]
        elif c[0] == '-': assert len(c) == 4, at; m, *r = c[2].split(';;'); cur['s'].append([c[1], answers(m, ';;'.join(r)), c[3]])
        elif c[0] == '?': assert len(c) == 3, at; cur['q'], cur['h'] = c[1], c[2]
        elif c[0] == 'C':
            assert len(c) == 4, at
            ps = [x.strip() for x in c[2].split(' / ')]; C.append({'k': f'{lv}-{u}|C|{c[1]}', 'z': c[1], 'p': ps, 'a': answers(' '.join(ps), c[3]), 'l': lv, 'u': u})
        else: raise SystemExit('bad line ' + at)
for p in P: assert p['b'] and len(p['s']) >= 3 and p['q'], p['k']
ks = [x['k'] for x in B + P + C]; dup = [k for k, n in collections.Counter(ks).items() if n > 1]; assert not dup, dup
es = [x[0].replace('[', '').replace(']', '') for b in B for x in b['x']] + [p['b'][0] for p in P] + [a for p in P for s in p['s'] for a in s[1]] + [a for c in C for a in c['a']]
nm = set()
for t in es:
    for m in re.finditer(r'(?<![.!?¡¿«—] )(?<![¡¿«])(?<!^)\b([A-ZÁÉÍÓÚÑ][\wáéíóúñü-]*)', t): nm.add(m.group(1))
nm |= {'Mei', 'Tao', 'Leo', 'Lucía', 'Madrid', 'Shanghái', 'China'}
nm -= {x for x in nm if x in ('Sigue', 'Se', 'Sí')}
os.makedirs(os.path.join(WWW, 'chunk'), exist_ok=True)
json.dump({'b': B, 'p': P, 'c': C, 'nm': sorted(nm)}, open(os.path.join(WWW, 'chunk', 'chunk.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('blocks', len(B), 'patterns', len(P), 'swaps', sum(len(p['s']) for p in P), 'combos', len(C)); print('names', sorted(nm))
if '--words' in sys.argv: print('\n'.join(sorted({w.lower() for t in es for w in re.findall(r'[A-Za-zÁÉÍÓÚÑáéíóúñü]+', t)})))
