import subprocess, os, sys
TEXT = "Hola, me llamo Mei y vivo en Madrid. ¿Sabes que el concierto de NMIXX empieza a las ocho? Si hubiera comprado las entradas ayer, ahora estaríamos en primera fila."
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
def enc(wav, name):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '24000', '-c:a', 'aac', '-b:a', '40k', f'{out}/{name}.m4a'], check=True)
# Kokoro
from kokoro import KPipeline
import soundfile as sf, numpy as np
pipe = KPipeline(lang_code='e')
for v in ['ef_dora', 'em_alex']:
    audio = np.concatenate([a for _, _, a in pipe(TEXT, voice=v, speed=1.0)])
    sf.write('/tmp/k.wav', audio, 24000); enc('/tmp/k.wav', 'kokoro_' + v)
# Piper
for v in ['es_ES-sharvard-medium', 'es_ES-davefx-medium', 'es_ES-carlfm-x_low']:
    try:
        subprocess.run(f'echo "{TEXT}" | piper -m voices/{v}.onnx -f /tmp/p.wav', shell=True, check=True)
        enc('/tmp/p.wav', 'piper_' + v)
    except Exception as e: print('piper fail', v, e)
print(os.listdir(out))
