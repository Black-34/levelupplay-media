# Reel "Alle Kleidungsläden auf der Karte" – Figur vorn (Lucia), dann Leonida-Karte des Nutzers mit allen Kleidungs-/Schuhläden als Punkten (Farbe = Kategorie), Zoom auf Vice City
# Pins: assets/maps/kleidung_pins.json (Quelle playwithmuteeb.com/map-data.json, Kategorien nach MapGenie)
import subprocess, os, math, sys, json
from PIL import Image, ImageDraw, ImageFilter, ImageFont
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else f"{REPO}/queue/99zr-ort-kleidung-karte-reel"
os.makedirs(OUT, exist_ok=True)
TMP = OUT + "/_frames"; os.makedirs(TMP, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 15.0
FI = "/usr/share/fonts/opentype/inter/"
def F(n, s): return ImageFont.truetype(FI + n, s)
BLUE = (58, 160, 255); VIOLET = (155, 92, 255); WHITE = (255, 255, 255); RED = (230, 25, 35)
COL = {"casual": (255, 214, 0), "sport": (0, 220, 120), "formal": (155, 92, 255), "souvenir": (0, 200, 255), "thrift": (255, 120, 0), "shoes": (255, 60, 150)}
LAB = [("casual", "STREET 18"), ("sport", "SPORT 11"), ("formal", "SUITS 10"), ("souvenir", "BEACH 24"), ("thrift", "THRIFT 5"), ("shoes", "SHOES 17")]

m = Image.open(f"{REPO}/assets/maps/leonida_karte_nutzer.jpg").convert("RGB")
OY = (H - m.height) // 2
world = m.resize((int(m.width * H / m.height), H)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))
d = ImageDraw.Draw(world, "RGBA"); d.rectangle((0, 0, W, H), fill=(0, 0, 0, 110))
world.paste(m, (0, OY))
pins = json.load(open(f"{REPO}/assets/maps/kleidung_pins.json"))["stores"]
for p in pins: p["my"] += OY
HL = {"Eris": ("ERIS (SNEAKERS)", 30, 34, "lm"), "Ferruccio Tucci - Ocean Beach 1": ("FERRUCCIO TUCCI (SUITS)", -30, -40, "rm"), "Dr Froogal": ("DR FROOGAL (VINTAGE)", 30, 0, "lm")}

KF = [(0.0, 540, 960, 1.0), (3.0, 540, 960, 1.0), (5.6, 540, 960, 1.0), (7.4, 800, 640 + OY, 2.5), (DUR, 800, 640 + OY, 2.6)]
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

top = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(top)
box(d, 130, "ALL CLOTHING STORES · LEONIDA", 54, WHITE, BLUE)
legend = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(legend)
d.rounded_rectangle((40, 1560, W-40, 1700), 26, fill=(8, 8, 14, 230), outline=BLUE, width=4)
for k, (c, t) in enumerate(LAB):
    x = 80 + (k % 3) * 330; y = 1585 + (k // 3) * 60
    d.ellipse((x, y+4, x+32, y+36), fill=COL[c], outline=WHITE, width=3)
    d.text((x+46, y), t, font=F("Inter-Black.otf", 36), fill=WHITE)
tip = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(tip)
box(d, 1330, "Most shops: Ocean Beach + Downtown", 46, WHITE, None, "Inter-Bold.otf")
end = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(end)
box(d, 300, "SAVE THIS FOR LATER!", 76, WHITE, RED)
box(d, 1300, "Where do you shop first?", 60, WHITE)
d.text((W/2, 1450), "@levelupplay2026 auf YouTube, TikTok & Instagram", font=F("Inter-Bold.otf", 34), fill=WHITE, anchor="ma", stroke_width=4, stroke_fill=(0,0,0))
wm = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(wm)
logo = Image.open(f"{REPO}/assets/brand/watermark.png").convert("RGBA"); logo.thumbnail((170, 170)); wm.alpha_composite(logo, (W-logo.width-36, 1380))
d.text((W/2, H-60), "Fan content · not affiliated with Rockstar Games · pins approx.", font=F("Inter-Regular.otf", 26), fill=(255,255,255,170), anchor="mm")

# Einstieg: Lucia (Figur vorn), Text nur darunter
fi = Image.open(f"{REPO}/assets/rockstar/shots/gta6_07_Lucia_Caminos_05.jpg").convert("RGB")
s0 = min(fi.size); fi = fi.crop(((fi.width - s0)//2, 0, (fi.width + s0)//2, s0))
FS, FY = 1080, 120
intro = Image.new("RGBA", (W, H), (8, 8, 12, 255)); d = ImageDraw.Draw(intro)
box(d, 1290, "85 CLOTHING STORES", 70, WHITE, BLUE)
box(d, 1430, "...here's where they ALL are", 52, WHITE, None, "Inter-Bold.otf")
d.text((W/2, H-60), "Fan content · not affiliated with Rockstar Games", font=F("Inter-Regular.otf", 26), fill=(255,255,255,170), anchor="mm")
intro.alpha_composite(logo, (W-logo.width-36, 1680))
def intro_at(t):
    z = 1.0 + 0.08 * min(t / 3.3, 1)
    cw = fi.width / z; x0 = (fi.width - cw) * 0.5; y0 = (fi.height - cw) * 0.3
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
    # Punkte erscheinen nacheinander (3.2-5.0 s)
    for k, p in enumerate(pins):
        if t < 3.2 + 1.8 * k / len(pins): continue
        sx, sy = (p["mx"] - x0) * s, (p["my"] - y0) * s
        r = 7 + 2.2 * s
        d.ellipse((sx-r, sy-r, sx+r, sy+r), fill=COL[p["cat"]], outline=(0, 0, 0), width=3)
    if t > 8.0:
        for p in pins:
            if p["name"] in HL:
                sx, sy = (p["mx"] - x0) * s, (p["my"] - y0) * s
                q = (t * 1.2) % 1.0; r = (12 + 26 * q) * s / 2
                d.ellipse((sx-r, sy-r, sx+r, sy+r), outline=WHITE + (int(255*(1-q)),), width=5)
                txt, dx, dy, an = HL[p["name"]]
                d.text((sx + dx, sy + dy), txt, font=F("Inter-Black.otf", 38), fill=WHITE, anchor=an, stroke_width=5, stroke_fill=(0,0,0))
    fr.alpha_composite(wm)
    if 3.0 < t < 12.4:
        fr.alpha_composite(fade(top, min(1, (t - 3.0) / 0.3, (12.4 - t) / 0.3)))
        fr.alpha_composite(fade(legend, min(1, (t - 3.0) / 0.3, (12.4 - t) / 0.3)))
    if 8.0 < t < 12.4: fr.alpha_composite(fade(tip, min(1, (t - 8.0) / 0.3, (12.4 - t) / 0.3)))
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
