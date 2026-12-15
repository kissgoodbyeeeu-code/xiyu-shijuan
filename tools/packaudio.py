"""Pack loose clips into 256 shard files per voice (xx.bin) + index.json {k:[shard_offset,len]}.
python packaudio.py <audio-branch-dir> <www/audio>"""
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
for v in ('sharvard', 'davefx', 'carlfm'):
    vd = os.path.join(src, v); out = os.path.join(dst, v); os.makedirs(out, exist_ok=True)
    idx = {}; n = 0
    for sh in sorted(os.listdir(vd)):
        sd = os.path.join(vd, sh)
        if not os.path.isdir(sd): continue
        off = 0
        with open(os.path.join(out, sh + '.bin'), 'wb') as f:
            for fn in sorted(os.listdir(sd)):
                if not fn.endswith('.m4a'): continue
                b = open(os.path.join(sd, fn), 'rb').read(); f.write(b)
                idx[fn[:-4]] = [off, len(b)]; off += len(b); n += 1
    json.dump(idx, open(os.path.join(out, 'index.json'), 'w'), separators=(',', ':'))
    print(v, n, 'clips')
