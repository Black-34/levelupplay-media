# Kostenlose lokale Sprecherstimme (Kokoro, Apache-2.0) – Ersatz, wenn vidIQ-Credits < 20.
# Einrichtung je Lauf: pip install --break-system-packages kokoro-onnx soundfile
#   mkdir -p /root/kokoro && cd /root/kokoro && curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
#   curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
# Aufruf: python3 tools/voice_kokoro.py "<englischer Text>" audio/voice/<name>.wav [stimme=af_nicole] [tempo=1.3]
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/root/kokoro/kokoro-v1.0.onnx', '/root/kokoro/voices-v1.0.bin')
a, sr = k.create(sys.argv[1], voice=sys.argv[3] if len(sys.argv) > 3 else 'af_nicole', speed=float(sys.argv[4]) if len(sys.argv) > 4 else 1.3, lang='en-us')
sf.write(sys.argv[2], a, sr); print(round(len(a) / sr, 2), "s")
