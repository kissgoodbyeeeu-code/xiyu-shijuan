"""Build www/learn/<lv>.json from <lv>.py, ordered by the course map (gen/course.json)."""
import json, sys, os
C = json.load(open('/home/claude/gen/course.json'))
for lv in sys.argv[1:] or ['a1', 'a2', 'b1', 'b2']:
    g = {}; exec(open(f'/home/claude/learnsrc/{lv}.py').read(), g)
    U = g['U']; course = C.get(lv.upper())
    out = {'level': lv.upper(), 'units': U, 'vocab': g.get('V', [])}
    if course:
        order = [x for u in course for x in u['g']]
        byid = {u['id']: u for u in U}
        missing = [x for x in order if x not in byid]
        assert not missing, missing
        out['units'] = [byid[x] for x in order] + [u for u in U if u['id'] not in order]
        out['course'] = course
    json.dump(out, open(f'/home/claude/examen/www/learn/{lv}.json', 'w'), ensure_ascii=False)
    print(lv, len(out['units']), 'units', 'course' if course else '')
