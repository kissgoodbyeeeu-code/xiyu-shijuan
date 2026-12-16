import json, os, glob
OUT = '/home/claude/examen/www/papers'
L = 'ABCDEFG'
def _a(x): return L.index(x) if isinstance(x, str) else x
def mc(s, o, a, e): return {'s': s, 'o': o, 'a': _a(a), 'e': e}
def cq(o, a, e): return {'o': o, 'a': _a(a), 'e': e}
def rq(s, o, a, e, ev=''): d = {'s': s, 'o': o, 'a': _a(a), 'e': e}; d.update({'ev': ev} if ev else {}); return d

I = {'mc': '从每题所给的 A、B、C、D 四个选项中选出最佳选项。',
     'cloze': '阅读下面短文,掌握其大意,从每题所给的 A、B、C、D 四个选项中,选出最佳选项。',
     'reading': '阅读下面短文,从每题所给的 A、B、C、D 四个选项中,选出最佳选项。',
     'vocab': '根据短文意思和首字母提示,写出一个完整正确的单词。',
     'seven': '阅读下面短文,从短文后的选项中选出能填入空白处的最佳选项。选项中有两项为多余选项。',
     'wordbank': '从方框中选择恰当的词并用其正确形式填空,每个词只能用一次。',
     'qa': '阅读下面短文,根据短文内容用西班牙语回答问题,每题不超过 10 个单词。'}
def MC(items, pts): return {'type': 'mc', 'title': '单项选择', 'instr': I['mc'], 'pts': pts, 'items': items}
def CLOZE(text, items, pts): return {'type': 'cloze', 'title': '完形填空', 'instr': I['cloze'], 'pts': pts, 'text': text, 'items': items}
def PASS(label, pic, q, body, items): return {'label': label, 'pic': pic, 'imgQuery': q, 'body': body, 'items': items}
def READ(passages, pts): return {'type': 'reading', 'title': '阅读理解', 'instr': I['reading'], 'pts': pts, 'passages': passages}
def VOC(text, words, pts): return {'type': 'vocab', 'title': '词汇运用', 'instr': I['vocab'], 'pts': pts, 'text': text, 'words': words}
def SEVEN(text, options, items, pts): return {'type': 'seven', 'title': '阅读理解（七选五）', 'instr': I['seven'], 'pts': pts, 'text': text, 'options': options, 'items': [{'a': _a(a), 'e': e} for a, e in items]}
def WB(bank, items, pts): return {'type': 'wordbank', 'title': '选词填空', 'instr': I['wordbank'], 'pts': pts, 'bank': bank, 'items': [{'s': s, 'a': a if isinstance(a, list) else [a]} for s, a in items]}
def QA(body, items, pts): return {'type': 'qa', 'title': '阅读表达', 'instr': I['qa'], 'pts': pts, 'body': body, 'items': [{'s': s, 'a': a} for s, a in items]}
def ESSAY(prompt, opening, closing, pts, words=80): return {'type': 'essay', 'title': '书面表达', 'pts': pts, 'words': words, 'prompt': prompt, 'opening': opening, 'closing': closing}
def PT(t, q, r, l=()): return {'t': t, 'q': q, 'r': r, 'l': list(l)}

def total(p):
    t = 0
    for s in p['sections']:
        if s['type'] == 'essay': t += s['pts']
        elif s['type'] == 'reading': t += s['pts'] * sum(len(x['items']) for x in s['passages'])
        elif s['type'] == 'vocab': t += s['pts'] * len(s['words'])
        else: t += s['pts'] * len(s['items'])
    return t

def check(p):
    for s in p['sections']:
        if s['type'] in ('cloze', 'seven', 'vocab'):
            n = len(s['items']) if s['type'] != 'vocab' else len(s['words'])
            txt = ' '.join(s['text'])
            for i in range(n): assert '{%d}' % i in txt, (p['id'], s['type'], i)
        for it in s.get('items', []):
            if 'o' in it: assert 0 <= it['a'] < len(it['o']), (p['id'], it)
        for ps in s.get('passages', []):
            for it in ps['items']: assert 0 <= it['a'] < len(it['o']), (p['id'], it)
    assert total(p) == 100, (p['id'], total(p))

def save(id, level, no, title, theme, focus, units, sections, points, vocab, minutes=60):
    p = dict(id=id, level=level, no=no, title=title, theme=theme, focus=focus, minutes=minutes, units=units, sections=sections, points=points, vocab=[list(v) for v in vocab])
    check(p)
    old = os.path.join(OUT, id + '.json')
    if os.path.exists(old):
        o = json.load(open(old))
        if 'explain' in o: p['explain'] = o['explain']
    from shuf import shuffle_paper
    shuffle_paper(p, remap_explain=False)
    json.dump(p, open(old, 'w'), ensure_ascii=False, indent=1)

def course():
    try: return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'course.json')))
    except FileNotFoundError: return {}

def index():
    """Build papers/index.json. Papers in course.json get their place from it: no (order), les (unit), li (1-3), units (grammar)."""
    C = course(); pos = {}
    for lv, us in C.items():
        k = 0
        for u in us:
            for j, pid in enumerate(u['p']):
                k += 1; pos[pid] = dict(no=k, les=u['n'], li=j + 1, units=[g for uu in us[:us.index(u) + 1] for g in uu['g']][-4:])
    idx = {'A1': [], 'A2': [], 'B1': [], 'B2': []}
    for f in sorted(glob.glob(OUT + '/*.json')):
        if f.endswith('index.json'): continue
        p = json.load(open(f))
        if p['id'] in pos:
            c = pos[p['id']]; ch = False
            for key in ('no', 'les', 'li'):
                if p.get(key) != c[key]: p[key] = c[key]; ch = True
            u = c['units'][::-1]
            if p.get('units') != u: p['units'] = u; ch = True
            if ch: json.dump(p, open(f, 'w'), ensure_ascii=False, indent=1)
        e = {'id': p['id'], 'no': p['no'], 'title': p['title'], 'theme': p['theme'], 'focus': p['focus'], 'units': p.get('units', [])}
        if 'les' in p: e['les'] = p['les']; e['li'] = p['li']
        idx[p['level']].append(e)
    for k in idx: idx[k].sort(key=lambda x: x['no'])
    json.dump(idx, open(OUT + '/index.json', 'w'), ensure_ascii=False, indent=1)
    return {k: len(v) for k, v in idx.items()}
