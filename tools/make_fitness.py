# Reel "Alle Fitnessstudios" aus der vom Nutzer gelieferten Leonida-Karte (assets/maps/leonida_karte_fitness_rot.jpg)
import subprocess, os, math, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else f"{REPO}/queue/42-guide-fitness"
TMP = OUT + "/_frames"; os.makedirs(TMP, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 14.5
FI = "/usr/share/fonts/opentype/inter/"
def F(n, s): return ImageFont.truetype(FI + n, s)
RED = (230, 25, 35); WHITE = (255, 255, 255)

m = Image.open(f"{REPO}/assets/maps/leonida_karte_fitness_rot.jpg").convert("RGB")   # 1080x1213
OY = (H - m.height) // 2
world = m.resize((int(m.width * H / m.height), H)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))
d = ImageDraw.Draw(world, "RGBA"); d.rectangle((0, 0, W, H), fill=(0, 0, 0, 110))
world.paste(m, (0, OY))
GYMS = [(880,476),(876,539),(910,550),(749,556),(889,638),(919,636),(717,704),(703,735),(701,754)]
GYMS = [(x, y + OY) for x, y in GYMS]

# Kamera-Keyframes: (Zeit, Mitte x, Mitte y in Welt-Koordinaten, Zoom)
KF = [(0.0, 810, 615+OY, 2.7), (3.0, 810, 615+OY, 2.7), (6.8, 810, 615+OY, 3.1), (8.8, 540, 960, 1.0), (DUR, 540, 960, 1.0)]
def ease(t): return t*t*(3-2*t)
def cam(t):
    for (t0,x0,y0,s0),(t1,x1,y1,s1) in zip(KF, KF[1:]):
        if t0 <= t <= t1:
            k = ease((t - t0) / (t1 - t0))
            # Zoom logarithmisch interpolieren, wirkt gleichmäßiger
            return x0+(x1-x0)*k, y0+(y1-y0)*k, math.exp(math.log(s0)+(math.log(s1)-math.log(s0))*k)
    return KF[-1][1:]

def box(d, y, t, sz, col, outline=None):
    f = F("Inter-Black.otf", sz); tw = d.textlength(t, font=f)
    d.rounded_rectangle((W/2-tw/2-28, y-14, W/2+tw/2+28, y+sz+22), 22, fill=(0,0,0,215), outline=outline, width=6)
    d.text((W/2, y), t, font=f, fill=col, anchor="ma", stroke_width=3, stroke_fill=(0,0,0))

hook = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(hook)
box(d, 140, "6x Vice City · 3x Vice Beach", 62, WHITE, RED)
end = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(end)
box(d, 120, "SPEICHERN FÜR SPÄTER!", 76, WHITE, RED)
box(d, 1640, "Welches ist dein Gym?", 64, WHITE)
d.text((W/2, 1785), "@levelupplay2026 auf YouTube, TikTok & Instagram", font=F("Inter-Bold.otf", 34), fill=WHITE, anchor="ma", stroke_width=4, stroke_fill=(0,0,0))
wm = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(wm)
logo = Image.open(f"{REPO}/assets/brand/watermark.png").convert("RGBA"); logo.thumbnail((170, 170)); wm.alpha_composite(logo, (W-logo.width-36, 1420))
d.text((W/2, H-60), "Fan content · not affiliated with Rockstar Games", font=F("Inter-Regular.otf", 26), fill=(255,255,255,170), anchor="mm")

# Trainings-Tafel (Liste vom Nutzer)
train = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(train)
d.rectangle((0, 0, W, H), fill=(0, 0, 0, 215))
box(d, 150, "WAS KANNST DU TRAINIEREN?", 56, WHITE, RED)
def col(x, title, items, y=330):
    d.rounded_rectangle((x, y, x+470, y+110+len(items)*82), 28, fill=(15,15,20,255), outline=RED, width=5)
    d.text((x+235, y+28), title, font=F("Inter-Black.otf", 60), fill=RED, anchor="ma")
    for k, it in enumerate(items):
        d.text((x+40, y+125+k*82), it, font=F("Inter-Bold.otf", 46), fill=WHITE)
col(50, "KRAFT", ["Krafttraining", "Klimmzüge", "Bankdrücken", "Kreuzheben", "Kniebeugen", "Kettlebell-Swings"])
col(560, "CARDIO", ["Laufband", "Fahrradergometer", "Boxsack", "Laufen", "Schwimmen", "Radfahren", "Kajakfahren"])
d.text((W/2, 1130), "Laufen, Schwimmen, Rad & Kajak", font=F("Inter-Bold.otf", 44), fill=WHITE, anchor="ma", stroke_width=4, stroke_fill=(0,0,0))
d.text((W/2, 1190), "auch draußen in Leonida", font=F("Inter-Bold.otf", 44), fill=WHITE, anchor="ma", stroke_width=4, stroke_fill=(0,0,0))

# Einstieg: Körperbild vom Nutzer (normal / Muskeln / viel Essen), Text nur darunter
bi = Image.open(f"{REPO}/assets/fotos_nutzer/koerper_jason_lucia.jpg").convert("RGB")
BW = 1040; BH = int(bi.height * BW / bi.width); BY = 150
bodybg = Image.new("RGBA", (W, H), (10, 10, 14, 255)); d = ImageDraw.Draw(bodybg)
ly = BY + BH + 24
for k, (lab, c) in enumerate([("NORMAL", WHITE), ("MUSKELN", RED), ("VIEL ESSEN", (255, 200, 60))]):
    d.text((20 + BW*(k+0.5)/3, ly), lab, font=F("Inter-Black.otf", 50), fill=c, anchor="ma", stroke_width=4, stroke_fill=(0,0,0))
box(d, 1330, "ALLE 9 FITNESSSTUDIOS", 80, WHITE, RED)
box(d, 1480, "IN GTA 6", 80, WHITE)
d.text((W/2, H-60), "Fan content · not affiliated with Rockstar Games", font=F("Inter-Regular.otf", 26), fill=(255,255,255,170), anchor="mm")
bodybg.alpha_composite(logo, (W-logo.width-36, H-logo.height-100))
def body_at(t):            # langsamer Zoom ins Bild, Bild bleibt ungestört
    z = 1.0 + 0.06 * min(t / 3.3, 1)
    cw, ch = bi.width / z, bi.height / z
    x0, y0 = (bi.width - cw) / 2, (bi.height - ch) * 0.35
    fr = bodybg.copy(); fr.paste(bi.resize((BW, BH), Image.BICUBIC, box=(x0, y0, x0+cw, y0+ch)), (20, BY)); return fr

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
    p = (t * 1.6) % 1.0            # Pulsringe um jedes Studio
    for gx, gy in GYMS:
        sx, sy = (gx - x0) * s, (gy - y0) * s
        r = (9 + 13 * p) * max(s, 1.2)
        d.ellipse((sx-r, sy-r, sx+r, sy+r), outline=RED + (int(255*(1-p)),), width=max(3, int(2.2*s)))
    if 3.0 < t < 6.0: fr.alpha_composite(fade(hook, min(1, (t - 3.0) / 0.3, (6.0 - t) / 0.3)))
    fr.alpha_composite(wm)
    if t < 3.3: fr.alpha_composite(fade(body_at(t), min(1, (3.3 - t) / 0.3)))
    if 8.8 < t < 12.0: fr.alpha_composite(fade(train, min(1, (t - 8.8) / 0.3, (12.0 - t) / 0.3)))
    if t > 11.8: fr.alpha_composite(fade(end, min(1, (t - 11.8) / 0.4)))
    fr.convert("RGB").save(f"{TMP}/{i:04d}.jpg", quality=92)

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{TMP}/%04d.jpg",
                "-i", f"{REPO}/audio/levelup_vicecity_synthwave.mp3", "-t", str(DUR),
                "-af", f"afade=t=in:d=0.3,afade=t=out:st={DUR-1.2}:d=1.2", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                f"{OUT}/video.mp4"], check=True)
subprocess.run(["rm", "-rf", TMP])
print("ok", OUT)
