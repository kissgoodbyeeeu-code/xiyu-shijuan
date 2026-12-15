import random
import re
def shuffle_paper(d, remap_explain=True):
    """Deterministically shuffle choice options so correct answers are spread over A-D (A-G for seven).
    Stores p (new index -> original index) so the app can migrate old answers. Idempotent via ver=2."""
    if d.get('ver') == 2: return d
    rng = random.Random(d['id'])
    qs = []
    for s in d['sections']:
        if s['type'] in ('mc', 'cloze'): qs += s['items']
        if s['type'] == 'reading':
            for p in s['passages']: qs += p['items']
    n4 = [q for q in qs if len(q['o']) == 4]
    targets = [i % 4 for i in range(len(n4))]; rng.shuffle(targets)
    tmap = {id(q): t for q, t in zip(n4, targets)}
    keyed = {}
    for si, s in enumerate(d['sections']):
        if s['type'] in ('mc', 'cloze'):
            for i, q in enumerate(s['items']): keyed[id(q)] = f'{si}-{i}'
        if s['type'] == 'reading':
            for pi, p in enumerate(s['passages']):
                for i, q in enumerate(p['items']): keyed[id(q)] = f'{si}-{pi}-{i}'
    L = 'ABCDEFG'; ex = d.get('explain') if remap_explain else None
    for q in qs:
        k = len(q['o']); a = q['a']
        t = tmap.get(id(q), rng.randrange(k))
        rest = [i for i in range(k) if i != a]; rng.shuffle(rest)
        perm = rest[:t] + [a] + rest[t:]
        q['o'] = [q['o'][i] for i in perm]; q['a'] = t; q['p'] = perm
        key = keyed.get(id(q))
        if ex and key in ex:
            f = lambda m: L[perm.index(L.index(m.group(1)))] if L.index(m.group(1)) < k else m.group(1)
            for fld in ('t', 'tip'):
                if isinstance(ex[key].get(fld), str): ex[key][fld] = re.sub(r'(?<![A-Za-z])([A-D])(?=\s*[错对项，,：:、])', f, ex[key][fld])
    for s in d['sections']:
        if s['type'] == 'seven':
            k = len(s['options']); perm = list(range(k)); rng.shuffle(perm)
            s['options'] = [s['options'][i] for i in perm]; s['p'] = perm
            for it in s['items']: it['a'] = perm.index(it['a'])
    d['ver'] = 2
    return d
