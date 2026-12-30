# Stimme mit festen Startzeiten (für Fehlersuche: Pausen während des Countdowns).
# Aufruf: python3 tools/voice_timed.py lines.json out.wav  ; lines.json = [[start_s, "english", "deutsch"], ...]
# Gibt subs (Startzeiten +0,2 s wegen adelay in make_fehlersuche) als JSON aus.
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/root/kokoro/kokoro-v1.0.onnx', '/root/kokoro/voices-v1.0.bin')
L = json.load(open(sys.argv[1])); parts = []; subs = []; sr = 24000; end = 0
for st, en, de in L:
    a, sr = k.create(en, voice='af_nicole', speed=1.3, lang='en-us')
    st = max(st, end + 0.1); parts.append((st, a)); end = st + len(a) / sr
    subs.append([round(st + 0.2, 2), round(end + 0.2, 2), de])
buf = np.zeros(int((end + 0.5) * sr), dtype=np.float32)
for st, a in parts: buf[int(st * sr):int(st * sr) + len(a)] += a
sf.write(sys.argv[2], buf, sr); print(json.dumps({"end": round(end + 0.2, 2), "subs": subs}, ensure_ascii=False))
