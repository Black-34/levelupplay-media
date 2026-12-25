# Allgemeines "Geheimer Ort"-Reel (Vorlage make_tower_egg.py): Bild vorn, dann Leonida-Karte des Nutzers mit Pins.
# Aufruf: python3 tools/make_secret_spot.py <key>   (Konfigurationen in tools/secret_spots.json)
# Pins: playwithmuteeb.com/map-data.json ueber assets/maps/leonida_kalibrierung.json
import subprocess, os, math, sys, json
from PIL import Image, ImageDraw, ImageFilter, ImageFont
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(f"{REPO}/tools/secret_spots.json"))[sys.argv[1]]
OUT = f"{REPO}/queue/" + C["folder"]
os.makedirs(OUT, exist_ok=True)
TMP = OUT + "/_frames"; os.makedirs(TMP, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 15.0
FI = "/usr/share/fonts/opentype/inter/"
def F(n, s): return ImageFont.truetype(FI + n, s)
BLUE = (58, 160, 255); VIOLET = (155, 92, 255); WHITE = (255, 255, 255); RED = (230, 25, 35)

m = Image.open(f"{REPO}/assets/maps/leonida_karte_nutzer.jpg").convert("RGB")
OY = (H - m.height) // 2
world = m.resize((int(m.width * H / m.height), H)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))
d = ImageDraw.Draw(world, "RGBA"); d.rectangle((0, 0, W, H), fill=(0, 0, 0, 110))
world.paste(m, (0, OY))
import json
_M = json.load(open(f"{REPO}/assets/maps/leonida_kalibrierung.json"))["M"]
def P2(gx, gy): return (gx*_M[0][0] + gy*_M[1][0] + _M[2][0], gx*_M[0][1] + gy*_M[1][1] + _M[2][1] + OY)
COLS = {"red": (230, 25, 35), "blue": (58, 160, 255), "violet": (155, 92, 255), "yellow": (255, 210, 40)}
PINS = [(P2(p["x"], p["y"]), COLS[p.get("color", "red")], p["label"], p.get("side", "left")) for p in C["pins"]]
KL = (sum(p[0][0] for p in PINS) / len(PINS), sum(p[0][1] for p in PINS) / len(PINS))
if "center" in C: KL = (C["center"][0], C["center"][1])  # optional: Kamera-Mitte in Kartenpixeln (inkl. OY), damit Pins nicht unter den Karten liegen

KF = [(0.0, 540, 960, 1.0), (3.0, 540, 960, 1.0), (5.0, KL[0], KL[1], C.get('zoom', 2.6)), (DUR, KL[0], KL[1], C.get('zoom', 2.6) + 0.1)]
def ease(t): return t*t*(3-2*t)
def cam(t):
    for (t0,x0,y0,s0),(t1,x1,y1,s1) in zip(KF, KF[1:]):
        if t0 <= t <= t1:
            k = ease((t - t0) / (t1 - t0))
            return x0+(x1-x0)*k, y0+(y1-y0)*k, math.exp(math.log(s0)+(math.log(s1)-math.log(s0))*k)
    return KF[-1][1:]

def box(d, y, t, sz, col, outline=None, font="Inter-Black.otf"):
    f = F(font, sz); tw = d.textlength(t, font=f)
    d.rounded_rectangle((W/2-tw/2-28, y-14, W/2+tw/2+28, y+sz+22), 22, fill=(0,0,0,215), outline=outline, width=6)
    d.text((W/2, y), t, font=f, fill=col, anchor="ma", stroke_width=3, stroke_fill=(0,0,0))

def card(num, title, lines, accent):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im)
    y0 = C.get("card_y", 1120); h = 150 + len(lines) * 66
    d.rounded_rectangle((50, y0, W-50, y0+h), 30, fill=(8, 8, 14, 235), outline=accent, width=6)
    d.text((90, y0+28), num, font=F("Inter-Black.otf", 64), fill=accent)
    d.text((90 + d.textlength(num, font=F("Inter-Black.otf", 64)) + 24, y0+28), title, font=F("Inter-Black.otf", 64), fill=WHITE)
    for k, ln in enumerate(lines):
        d.text((90, y0+130+k*66), ln, font=F("Inter-Bold.otf", 44), fill=WHITE)
    return im

top = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(top)
box(d, 130, C["top"], 60, WHITE, BLUE)
c1, c2, c3 = [card("#%d" % (k + 1), cc[0], cc[1], col) for k, (cc, col) in enumerate(zip(C["cards"], (BLUE, VIOLET, RED)))]
end = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(end)
box(d, C.get("save_y", 300), "SAVE THIS FOR LATER!", 76, WHITE, RED)
box(d, C.get("question_y", 1300), C["question"], 60, WHITE)
d.text((W/2, C.get("question_y", 1300) + 150), "@levelupplay2026 auf YouTube, TikTok & Instagram", font=F("Inter-Bold.otf", 34), fill=WHITE, anchor="ma", stroke_width=4, stroke_fill=(0,0,0))
wm = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(wm)
logo = Image.open(f"{REPO}/assets/brand/watermark.png").convert("RGBA"); logo.thumbnail((170, 170)); wm.alpha_composite(logo, (W-logo.width-36, 1680))
d.text((W/2, H-60), "Fan content · not affiliated with Rockstar Games", font=F("Inter-Regular.otf", 26), fill=(255,255,255,170), anchor="mm")

# Einstieg: Ambrosia (Ort vorn), Text nur darunter
_a = Image.open(f"{REPO}/" + C["intro"]).convert("RGB")
_cx = int((_a.width - _a.height) * C.get("crop_x", 0.5))
fi = _a.crop((_cx, 0, _cx + _a.height, _a.height)).resize((1400, 1400), Image.LANCZOS)
_g = Image.linear_gradient("L").resize((1400, 1400)).point(lambda v: 0 if v < 175 else min(255, (v - 175) * 9))  # untere Kante (Webseiten-Knopf) nach Schwarz ausblenden
fi = Image.composite(Image.new("RGB", (1400, 1400), (8, 8, 12)), fi, _g)
FS, FY = 1080, 120
intro = Image.new("RGBA", (W, H), (8, 8, 12, 255)); d = ImageDraw.Draw(intro)
box(d, 1290, C["hook"], 66, WHITE, RED)
box(d, 1430, C["hook2"], 50, WHITE, None, "Inter-Bold.otf")
d.text((W/2, H-60), "Fan content · not affiliated with Rockstar Games", font=F("Inter-Regular.otf", 26), fill=(255,255,255,170), anchor="mm")
intro.alpha_composite(logo, (W-logo.width-36, 1680))
intro = Image.alpha_composite(Image.new("RGBA", (W, H), (8, 8, 12, 255)), intro)  # Kasten deckend, keine Karte durchscheinen
def intro_at(t):
    z = 1.0 + 0.08 * min(t / 3.3, 1)
    cw = fi.width / z; x0 = (fi.width - cw) * 0.3; y0 = (fi.height - cw) * 0.3
    fr = intro.copy(); fr.paste(fi.resize((FS, FS), Image.BICUBIC, box=(x0, y0, x0+cw, y0+cw)), (0, FY)); return fr

def fade(img, a):
    if a >= 1: return img
    r = img.copy(); r.putalpha(r.getchannel("A").point(lambda v: int(v*a))); return r

N = int(DUR * FPS)
for i in range(N):
    t = i / FPS
    cx, cy, s = cam(t)
    cw, ch = W / s, H / s
    x0, y0 = min(max(cx - cw/2, 0), W - cw), min(max(cy - ch/2, 0), H - ch)
    fr = world.resize((W, H), Image.BICUBIC, box=(x0, y0, x0+cw, y0+ch)).convert("RGBA")
    d = ImageDraw.Draw(fr)
    p = (t * 1.2) % 1.0
    for P, col, lab, side in PINS:
        sx, sy = (P[0] - x0) * s, (P[1] - y0) * s
        for k in range(2):
            q = (p + k * 0.5) % 1.0; r = (14 + 30 * q) * s
            d.ellipse((sx-r, sy-r, sx+r, sy+r), outline=col + (int(255*(1-q)),), width=max(4, int(2.0*s)))
        d.ellipse((sx-14, sy-14, sx+14, sy+14), fill=col, outline=WHITE, width=4)
        if t > 4.5:
            left = side == "left"
            d.text((sx - 34 if left else sx + 34, sy), lab, font=F("Inter-Black.otf", 46), fill=WHITE, anchor="rm" if left else "lm", stroke_width=5, stroke_fill=(0,0,0))
    fr.alpha_composite(wm)
    if 3.0 < t < 12.4: fr.alpha_composite(fade(top, min(1, (t - 3.0) / 0.3, (12.4 - t) / 0.3)))
    if 5.0 < t < 7.5: fr.alpha_composite(fade(c1, min(1, (t - 5.0) / 0.3, (7.5 - t) / 0.3)))
    if 7.5 < t < 10.0: fr.alpha_composite(fade(c2, min(1, (t - 7.5) / 0.3, (10.0 - t) / 0.3)))
    if 10.0 < t < 12.4: fr.alpha_composite(fade(c3, min(1, (t - 10.0) / 0.3, (12.4 - t) / 0.3)))
    if t < 3.3: fr.alpha_composite(fade(intro_at(t), min(1, (3.3 - t) / 0.3)))
    if t > 12.3: fr.alpha_composite(fade(end, min(1, (t - 12.3) / 0.4)))
    fr.convert("RGB").save(f"{TMP}/{i:04d}.jpg", quality=92)

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{TMP}/%04d.jpg",
                "-i", f"{REPO}/audio/levelup_vicecity_synthwave.mp3", "-t", str(DUR),
                "-af", f"afade=t=in:d=0.3,afade=t=out:st={DUR-1.2}:d=1.2", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                f"{OUT}/video.mp4"], check=True)
subprocess.run(["rm", "-rf", TMP])
print("ok", OUT)
