"""Generate missing clips for one Piper voice.  python tts_gen.py <clips.tsv> <audio-dir> <voice-id> <model.onnx>"""
import sys, os, wave, subprocess, tempfile, time
clips, root, vid, model = sys.argv[1:5]
out = os.path.join(root, vid)
todo = []
for line in open(clips, encoding='utf-8'):
    k, t = line.rstrip('\n').split('\t', 1)
    if not os.path.exists(os.path.join(out, k[:2], k + '.m4a')): todo.append((k, t))
print(vid, 'missing', len(todo), flush=True)
if todo:
    from piper import PiperVoice
    voice = PiperVoice.load(model)
    tmp = tempfile.mkdtemp(); t0 = time.time()
    for i, (k, t) in enumerate(todo):
        wav = os.path.join(tmp, 'x.wav')
        with wave.open(wav, 'wb') as wf:
            if hasattr(voice, 'synthesize_wav'): voice.synthesize_wav(t, wf)
            else: voice.synthesize(t, wf)
        d = os.path.join(out, k[:2]); os.makedirs(d, exist_ok=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,adelay=40',
                        '-ac', '1', '-c:a', 'aac', '-b:a', '24k', '-movflags', '+faststart', os.path.join(d, k + '.m4a')], check=True)
        if i % 250 == 0: print(vid, i, '/', len(todo), round(time.time() - t0), 's', flush=True)
keys = sorted(f[:-4] for d in os.listdir(out) if os.path.isdir(os.path.join(out, d)) for f in os.listdir(os.path.join(out, d)) if f.endswith('.m4a')) if os.path.isdir(out) else []
import json
os.makedirs(out, exist_ok=True)
json.dump({'voice': vid, 'keys': keys}, open(os.path.join(out, 'manifest.json'), 'w'))
print(vid, 'total', len(keys))
