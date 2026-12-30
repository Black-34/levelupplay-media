# Neues Ort-Format (29.12., nach Nutzer-Kritik): echtes Foto vom Ort zuerst, große Schrift,
# Karte mit EINDEUTIGER Markierung (große Stecknadel, Spot-Licht, Namensschild, Mini-Übersicht).
# Aufruf: python3 tools/make_spot_v2.py <key>   (Konfiguration in tools/spots_v2.json)
# Fotos: GTADB (github.com/rolux/gtadb.org, MIT) – Feld "ph" in playwithmuteeb map-data.json,
# Download über raw.githubusercontent.com/rolux/gtadb.org/main/map/photos/<n>/<id>,ig.jpg
import subprocess, os, math, sys, json
from PIL import Image, ImageDraw, ImageFilter, ImageFont
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(f"{REPO}/tools/spots_v2.json"))[sys.argv[1]]
OUT = f"{REPO}/queue/" + C["folder"]; os.makedirs(OUT, exist_ok=True)
TMP = OUT + "/_frames"; os.makedirs(TMP, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, float(C.get("dur", 15))
FI = "/usr/share/fonts/opentype/inter/"
def F(n, s): return ImageFont.truetype(FI + n, s)
WHITE = (255, 255, 255); RED = (235, 30, 40); YEL = (255, 214, 0); BLUE = (58, 160, 255)

def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out

def textbox(img, y, text, size, fg=WHITE, bg=(0, 0, 0, 225), outline=None, font="Inter-Black.otf", maxw=940):
    d = ImageDraw.Draw(img); f = F(font, size)
    lines = wrap(d, text, f, maxw); lh = int(size * 1.18)
    tw = max(d.textlength(l, font=f) for l in lines); h = lh * len(lines)
    d.rounded_rectangle((W/2 - tw/2 - 30, y - 18, W/2 + tw/2 + 30, y + h + 14), 24, fill=bg, outline=outline, width=6 if outline else 0)
    for k, l in enumerate(lines):
        d.text((W/2, y + k * lh), l, font=f, fill=fg, anchor="ma")
    return y + h + 14

def fade(img, a):
    if a >= 1: return img
    r = img.copy(); r.putalpha(r.getchannel("A").point(lambda v: int(v * a))); return r
def win(t, a, b, e=0.3): return max(0, min(1, (t - a) / e, (b - t) / e))

# Foto (16:9) -> 9:16 Ausschnitt
ph = Image.open(f"{REPO}/" + C["photo"]).convert("RGB")
cw = int(ph.height * 9 / 16); cx = int(ph.width * C.get("photo_x", 0.5) - cw / 2); cx = max(0, min(ph.width - cw, cx))
photo = ph.crop((cx, 0, cx + cw, ph.height)).resize((W * 2 // 1, H * 2 // 1), Image.LANCZOS)  # 2x für Zoom
def photo_at(z, fx=0.5, fy=0.5):
    w, h = photo.width / z, photo.height / z
    x0 = (photo.width - w) * fx; y0 = (photo.height - h) * fy
    return photo.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)).convert("RGBA")
shade = Image.new("RGBA", (W, H)); sd = ImageDraw.Draw(shade)
for y in range(H):  # oben/unten abdunkeln, damit Text lesbar bleibt
    a = int(170 * max(0, 1 - y / 520) + C.get("shade_bottom", 200) * max(0, (y - 1250) / 670))  # shade_bottom klein, wenn das Thema (z. B. Auto) unten im Bild ist
    sd.line((0, y, W, y), fill=(0, 0, 0, min(220, a)))

logo = Image.open(f"{REPO}/assets/brand/watermark.png").convert("RGBA"); logo.thumbnail((150, 150))
wm = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(wm)
wm.alpha_composite(logo, (W - logo.width - 30, 1700))
d.text((W/2, H - 50), "Fan content · not affiliated with Rockstar Games", font=F("Inter-Regular.otf", 26), fill=(255, 255, 255, 180), anchor="mm")
credit = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(credit)
d.text((30, H - 95), "Photo: GTADB.org", font=F("Inter-Regular.otf", 26), fill=(255, 255, 255, 200), stroke_width=2, stroke_fill=(0, 0, 0))

# Text-Ebenen Fotoszene
L_hook = Image.new("RGBA", (W, H)); textbox(L_hook, C.get("hook_y", 150), C["hook"], 92, YEL, outline=None)
L_facts = []
for k, fact in enumerate(C["facts"]):
    im = Image.new("RGBA", (W, H)); textbox(im, C.get("facts_y", 1380), fact, 62, WHITE, outline=RED if k == 0 else BLUE, font="Inter-Black.otf"); L_facts.append(im)

# Karte
m = Image.open(f"{REPO}/assets/maps/leonida_karte_nutzer.jpg").convert("RGB")
OY = (H - m.height) // 2
world = m.resize((int(m.width * H / m.height), H)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))
ImageDraw.Draw(world, "RGBA").rectangle((0, 0, W, H), fill=(0, 0, 0, 120)); world.paste(m, (0, OY))
_M = json.load(open(f"{REPO}/assets/maps/leonida_kalibrierung.json"))["M"]
def P2(gx, gy): return (gx*_M[0][0] + gy*_M[1][0] + _M[2][0], gx*_M[0][1] + gy*_M[1][1] + _M[2][1] + OY)
PX, PY = P2(C["pin"]["x"], C["pin"]["y"])
Z = C.get("zoom", 3.0)
def ease(t): return t * t * (3 - 2 * t)
# Inset (ganze Karte klein)
inset = m.resize((300, int(300 * m.height / m.width))); idr = ImageDraw.Draw(inset)
ix, iy = PX * 300 / W, (PY - OY) * 300 / W
idr.ellipse((ix - 9, iy - 9, ix + 9, iy + 9), fill=RED, outline=WHITE, width=3)
inset_b = Image.new("RGBA", (inset.width + 12, inset.height + 12), WHITE + (255,)); inset_b.paste(inset, (6, 6))

def pin(d, sx, sy, s=1.0):
    # Stecknadel: Spitze genau auf (sx, sy)
    r = 46 * s; cy = sy - 2.3 * r
    d.polygon([(sx - r * 0.82, cy + r * 0.55), (sx + r * 0.82, cy + r * 0.55), (sx, sy)], fill=RED, outline=WHITE)
    d.ellipse((sx - r, cy - r, sx + r, cy + r), fill=RED, outline=WHITE, width=7)
    d.ellipse((sx - r * 0.38, cy - r * 0.38, sx + r * 0.38, cy + r * 0.38), fill=WHITE)
    d.line((sx - r * 0.82 + 3, cy + r * 0.55, sx, sy), fill=WHITE, width=6); d.line((sx + r * 0.82 - 3, cy + r * 0.55, sx, sy), fill=WHITE, width=6)

T_MAP0, T_MAP1 = C.get("map_start", 6.0), C.get("map_end", 11.5)
def map_frame(t):
    k = ease(min(1, max(0, (t - T_MAP0 - 0.8) / 1.6)))
    s = 1 + (Z - 1) * k
    cx = 540 + (PX - 540) * k; cy = 960 + (PY - 960) * k
    w, h = W / s, H / s
    x0, y0 = min(max(cx - w/2, 0), W - w), min(max(cy - h/2, 0), H - h)
    fr = world.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)).convert("RGBA")
    sx, sy = (PX - x0) * s, (PY - y0) * s
    # Spot-Licht: alles außer dem Ort abdunkeln
    dim = Image.new("L", (W, H), 150); ImageDraw.Draw(dim).ellipse((sx - 190, sy - 190, sx + 190, sy + 190), fill=0)
    dim = dim.filter(ImageFilter.GaussianBlur(40))
    fr.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 0),) * 3 + (dim,)))
    d = ImageDraw.Draw(fr)
    q = (t * 1.1) % 1.0
    for kk in range(2):
        qq = (q + kk * 0.5) % 1; r = 20 + 70 * qq
        d.ellipse((sx - r, sy - r * 0.45, sx + r, sy + r * 0.45), outline=(255, 60, 60, int(255 * (1 - qq))), width=6)
    pin(d, sx, sy, 1.0 + 0.06 * math.sin(t * 6))
    # Namensschild über der Nadel
    f = F("Inter-Black.otf", 58); lab = C["pin"]["label"]; tw = d.textlength(lab, font=f)
    lx = min(max(sx, tw / 2 + 50), W - tw / 2 - 50); ly = sy - 2.3 * 46 - 46 - 110
    if ly < 230: ly = sy + 40  # Nadel ganz oben: Schild unter die Nadel, sonst überdeckt es den Titel
    d.rounded_rectangle((lx - tw/2 - 26, ly - 12, lx + tw/2 + 26, ly + 76), 20, fill=YEL, outline=(0, 0, 0), width=5)
    d.text((lx, ly + 2), lab, font=f, fill=(0, 0, 0), anchor="ma")
    top = Image.new("RGBA", (W, H)); textbox(top, 120, C["map_title"], 60, WHITE, outline=RED)
    fr.alpha_composite(top)
    if k > 0.6:
        fr.alpha_composite(fade(_inset_layer, (k - 0.6) / 0.4))
    if not SUBS:
        hint = Image.new("RGBA", (W, H)); textbox(hint, 1500, C["map_hint"], 50, WHITE, font="Inter-Bold.otf")
        fr.alpha_composite(fade(hint, min(1, (t - T_MAP0 - 1.0) / 0.4)))
    return fr
_inset_layer = Image.new("RGBA", (W, H)); _inset_layer.paste(inset_b, (W - inset_b.width - 30, 260))
ImageDraw.Draw(_inset_layer).text((W - inset_b.width / 2 - 30, 260 + inset_b.height + 10), "LEONIDA", font=F("Inter-Black.otf", 30), fill=WHITE, anchor="ma", stroke_width=4, stroke_fill=(0, 0, 0))

SUBS = C.get("subs", [])  # [[start, end, "Deutscher Untertitel"], ...] passend zur englischen Sprecherstimme
L_subs = []
for a, b, txt in SUBS:
    im = Image.new("RGBA", (W, H)); textbox(im, C.get("subs_y", 1600), txt, 54, WHITE, bg=(0, 0, 0, 200), font="Inter-Bold.otf", maxw=900); L_subs.append((a, b, im))
L_end = Image.new("RGBA", (W, H)); y = textbox(L_end, 1150 if SUBS else 1360, C["question"], 70, WHITE, outline=RED)
ImageDraw.Draw(L_end).text((W/2, y + 40), "Follow @levelupplay2026 for more", font=F("Inter-Bold.otf", 40), fill=YEL, anchor="ma", stroke_width=5, stroke_fill=(0, 0, 0))

# 30.12. Qualitäts-Fix: statt 20 s EIN Standbild -> Schnitt alle ~3 s auf andere Bildausschnitte
# (und optional weitere Fotos "extra_photos"), mit deutlich schnellerem Zoom/Schwenk = Bewegung ab Sekunde 0.
def _load9x16(path, px=0.5):
    im = Image.open(f"{REPO}/" + path).convert("RGB"); c = int(im.height * 9 / 16)
    x = max(0, min(im.width - c, int(im.width * px - c / 2)))
    return im.crop((x, 0, x + c, im.height)).resize((W * 2, H * 2), Image.LANCZOS)
_PHOTOS = [photo] + [_load9x16(e["photo"], e.get("photo_x", 0.5)) for e in C.get("extra_photos", [])]
_DEF = [(1.00, 1.22, 0.5, C.get("photo_fy", 0.4), 0.5, C.get("photo_fy", 0.4)),
        (1.45, 1.20, 0.15, 0.45, 0.35, 0.45), (1.25, 1.50, 0.85, 0.35, 0.65, 0.40),
        (1.55, 1.30, 0.5, 0.75, 0.5, 0.55), (1.15, 1.40, 0.3, 0.25, 0.7, 0.30)]
SHOT_LEN = C.get("shot_len", 3.0)
def shot_frame(t):
    k = int(t // SHOT_LEN); u = (t - k * SHOT_LEN) / SHOT_LEN
    src = _PHOTOS[k % len(_PHOTOS)] if len(_PHOTOS) > 1 else photo
    z0, z1, fx0, fy0, fx1, fy1 = C["shots"][k % len(C["shots"])] if C.get("shots") else _DEF[k % len(_DEF)]
    z = z0 + (z1 - z0) * u; fx = fx0 + (fx1 - fx0) * u; fy = fy0 + (fy1 - fy0) * u
    w, h = src.width / z, src.height / z; x0 = (src.width - w) * fx; y0 = (src.height - h) * fy
    fr = src.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)).convert("RGBA")
    if k > 0 and t - k * SHOT_LEN < 0.10:  # kurzer Blitz am Schnitt
        fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - (t - k * SHOT_LEN) / 0.10)))))
    return fr

nf = len(C["facts"]); fact_span = (T_MAP0 - 0.3 - 0.8) / nf
N = int(DUR * FPS)
for i in range(N):
    t = i / FPS
    if t < T_MAP0:
        fr = shot_frame(t)
        fr.alpha_composite(shade); fr.alpha_composite(credit)
        fr.alpha_composite(L_hook)
        for k in range(nf):
            a = 0.8 + k * fact_span; b = a + fact_span
            if not SUBS and a <= t < b + 0.3: fr.alpha_composite(fade(L_facts[k], win(t, a, b + (0.3 if k < nf - 1 else 0.6))))
        if t > T_MAP0 - 0.3: fr = Image.alpha_composite(fr, fade(map_frame(t), (t - T_MAP0 + 0.3) / 0.3))
    elif t < T_MAP1:
        fr = map_frame(t)
    else:
        z = 1.25 + 0.08 * (t - T_MAP1) / (DUR - T_MAP1)
        fr = photo_at(z, C.get("end_fx", 0.5), C.get("end_fy", 0.6)); fr.alpha_composite(shade); fr.alpha_composite(credit)
        fr.alpha_composite(fade(L_end, min(1, (t - T_MAP1) / 0.4)))
        if t < T_MAP1 + 0.3: fr = Image.alpha_composite(fr, fade(map_frame(t), (T_MAP1 + 0.3 - t) / 0.3))
    fr.alpha_composite(wm)
    for a, b, im in L_subs:
        if a <= t < b: fr.alpha_composite(fade(im, win(t, a, b, 0.12)))
    fr.convert("RGB").save(f"{TMP}/{i:04d}.jpg", quality=92)

AUD = f"{REPO}/audio/levelup_vicecity_synthwave.mp3"
if C.get("voice_file"):  # lokale Stimme (tools/voice_kokoro.py) direkt einmischen, Musik leise darunter
    # 29.12. Nutzer: Musik war zu laut. Stimme zuerst auf -16 LUFS bringen, Musik sehr leise (-30 dB unter Stimme)
    # und zusätzlich per Sidechain unter der Stimme wegducken.
    af = (f"[2:a]adelay=200|200,loudnorm=I=-16:TP=-2,asplit=2[v][vsc];"
          f"[1:a]volume={C.get('music_vol_voice', 0.10)},afade=t=in:d=0.3,afade=t=out:st={DUR-1.2}:d=1.2[m0];"
          f"[m0][vsc]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=350[m];"
          f"[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{TMP}/%04d.jpg", "-i", AUD,
                    "-i", f"{REPO}/" + C["voice_file"], "-t", str(DUR), "-filter_complex", af, "-map", "0:v", "-map", "[a]",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", f"{OUT}/video.mp4"], check=True)
else:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{TMP}/%04d.jpg",
                    "-i", f"{REPO}/audio/levelup_vicecity_synthwave.mp3", "-t", str(DUR),
                    "-af", f"volume={C.get('music_vol', 1.0)},afade=t=in:d=0.3,afade=t=out:st={DUR-1.2}:d=1.2", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    f"{OUT}/video.mp4"], check=True)
subprocess.run(["rm", "-rf", TMP])
print("ok", OUT)
