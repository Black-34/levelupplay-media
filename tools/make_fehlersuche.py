# "Finde die 10 Fehler" – Reel (Idee Nutzer 30.12.): oben echtes GTA-6-Foto (GTADB), unten Kopie mit 10 Änderungen.
# Ablauf: Hook (0-1,5 s) -> Countdown -> Auflösung (Kreise nacheinander) -> Frage + Folgen.
# Aufruf: python3 tools/make_fehlersuche.py <key>   (Konfig tools/fehlersuche.json)
# Änderungen ("diffs", Koordinaten im Originalfoto 3840x2160):
#   {"op":"clone","box":[x0,y0,x1,y1],"dx":..,"dy":..}   Gegenstand entfernen (Fläche daneben drüberkopieren)
#   {"op":"hue","box":[..],"shift":0.6,"sat_min":0.25}    Farbe ändern (nur farbige Pixel; "only_red":true = nur Rottöne)
#   {"op":"tint","box":[..],"rgb":[r,g,b],"a":0.6}        einfärben (auch graue Flächen)
#   tint-Optionen: only_gray (+sat_max/val_min), not_blue (Himmel ausnehmen)
#   {"op":"mirror","box":[..]}                            spiegeln
#   {"op":"copy","box":[..],"to":[x,y]}                   Gegenstand verdoppeln
#   --preview: nur Vergleichsbild + Lösung als JPG (zum Prüfen)
import sys, os, json, subprocess, colorsys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(f"{REPO}/tools/fehlersuche.json"))[sys.argv[1]]
PREVIEW = "--preview" in sys.argv
W, H, FPS = 1080, 1920, 30
FI = "/usr/share/fonts/opentype/inter/"
def F(n, s): return ImageFont.truetype(FI + n, s)
YEL = (255, 214, 0); RED = (235, 30, 40); WHITE = (255, 255, 255)

orig = Image.open(f"{REPO}/" + C["photo"]).convert("RGB")
mod = orig.copy()

def feather_mask(w, h, r=8):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rectangle((r, r, w - r, h - r), fill=255)
    return m.filter(ImageFilter.GaussianBlur(r / 2))

for d in C["diffs"]:
    x0, y0, x1, y1 = d["box"]; w, h = x1 - x0, y1 - y0
    if d["op"] == "clone":
        src = mod.crop((x0 + d.get("dx", 0), y0 + d.get("dy", 0), x1 + d.get("dx", 0), y1 + d.get("dy", 0)))
        mod.paste(src, (x0, y0), feather_mask(w, h, d.get("feather", 10)))
    elif d["op"] == "hue":
        a = np.asarray(mod.crop((x0, y0, x1, y1))).astype(np.float32) / 255
        import matplotlib.colors as mc
        hsv = mc.rgb_to_hsv(a); sel = hsv[..., 1] > d.get("sat_min", 0.25)
        if d.get("only_red"): sel &= (hsv[..., 0] < 0.06) | (hsv[..., 0] > 0.93)  # nur Rottöne (z. B. Auto, nicht gelbes Graffiti)
        hsv[..., 0] = np.where(sel, (hsv[..., 0] + d["shift"]) % 1.0, hsv[..., 0])
        out = Image.fromarray((mc.hsv_to_rgb(hsv) * 255).astype(np.uint8))
        mod.paste(out, (x0, y0), feather_mask(w, h, 4))
    elif d["op"] == "tint":
        reg = mod.crop((x0, y0, x1, y1)); g = reg.convert("L").convert("RGB")
        col = Image.new("RGB", (w, h), tuple(d["rgb"]))
        t = Image.fromarray(np.clip(np.asarray(g).astype(np.float32) / 255 * np.array(d["rgb"]) * 1.3, 0, 255).astype(np.uint8))
        m = feather_mask(w, h, 4)
        if d.get("only_gray"):  # nur graue/silberne, helle Pixel (z. B. Autolack), nicht Gras/Boden
            import matplotlib.colors as mc
            hsv = mc.rgb_to_hsv(np.asarray(reg).astype(np.float32) / 255)
            sel = ((hsv[..., 1] < d.get("sat_max", 0.18)) & (hsv[..., 2] > d.get("val_min", 0.35)))
            if d.get("not_blue"):  # Himmel ausschließen (blaue Pixel), z. B. bei Türmen vor Himmel
                ra = np.asarray(reg).astype(np.int16); sel &= ra[..., 0] >= ra[..., 2] - 3
            sel = sel.astype(np.uint8) * 255
            m = Image.fromarray(np.minimum(np.asarray(m), np.asarray(Image.fromarray(sel).filter(ImageFilter.GaussianBlur(1.5)))))
        mod.paste(Image.blend(reg, t, d.get("a", 0.7)), (x0, y0), m)
    elif d["op"] == "mirror":
        mod.paste(mod.crop((x0, y0, x1, y1)).transpose(Image.FLIP_LEFT_RIGHT), (x0, y0), feather_mask(w, h, 3))
    elif d["op"] == "copy":
        mod.paste(mod.crop((x0, y0, x1, y1)), tuple(d["to"]), feather_mask(w, h, 6))

cx0, cy0, cx1, cy1 = C["crop"]  # 2:1 Ausschnitt
PW, PH = 1040, 520
def panel(im): return im.crop((cx0, cy0, cx1, cy1)).resize((PW, PH), Image.LANCZOS)
P1, P2 = panel(orig), panel(mod)
def to_panel(x, y): return ((x - cx0) / (cx1 - cx0) * PW, (y - cy0) / (cy1 - cy0) * PH)
Y1, Y2 = 420, 420 + PH + 40  # Positionen der beiden Bilder
X = (W - PW) // 2

def textbox(img, y, text, size, fg=WHITE, bg=(0, 0, 0, 225), outline=None, font="Inter-Black.otf", maxw=960):
    d = ImageDraw.Draw(img); f = F(font, size)
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = wd
    lines.append(cur); lh = int(size * 1.18)
    tw = max(d.textlength(l, font=f) for l in lines)
    d.rounded_rectangle((W/2 - tw/2 - 28, y - 16, W/2 + tw/2 + 28, y + lh * len(lines) + 12), 22, fill=bg, outline=outline, width=6 if outline else 0)
    for k, l in enumerate(lines): d.text((W/2, y + k * lh), l, font=f, fill=fg, anchor="ma")

# Grundbild
bg = orig.resize((W, int(orig.height * W / orig.width))).filter(ImageFilter.GaussianBlur(30))
base = Image.new("RGB", (W, H), (10, 10, 18)); bgc = orig.crop((cx0, 0, cx0 + int(orig.height * 9 / 16), orig.height)).resize((W, H)).filter(ImageFilter.GaussianBlur(40))
base.paste(Image.blend(bgc, Image.new("RGB", (W, H), (0, 0, 0)), 0.6))
base = base.convert("RGBA")
for y, im in ((Y1, P1), (Y2, P2)):
    ImageDraw.Draw(base).rounded_rectangle((X - 6, y - 6, X + PW + 6, y + PH + 6), 14, fill=(255, 255, 255))
    base.paste(im, (X, y))
lab = ImageDraw.Draw(base)
lab.text((X + 18, Y1 + 14), "ORIGINAL", font=F("Inter-Black.otf", 34), fill=WHITE, stroke_width=5, stroke_fill=(0, 0, 0))
lab.text((X + 18, Y2 + 14), "FAKE", font=F("Inter-Black.otf", 34), fill=YEL, stroke_width=5, stroke_fill=(0, 0, 0))
lab.text((30, H - 95), "Photo: GTADB.org (GTA 6)", font=F("Inter-Regular.otf", 26), fill=(255, 255, 255, 200), stroke_width=2, stroke_fill=(0, 0, 0))
lab.text((W/2, H - 50), "Fan content · not affiliated with Rockstar Games", font=F("Inter-Regular.otf", 26), fill=(255, 255, 255, 180), anchor="mm")
logo = Image.open(f"{REPO}/assets/brand/watermark.png").convert("RGBA"); logo.thumbnail((130, 130))
base.alpha_composite(logo, (W - logo.width - 24, H - logo.height - 110))
title = Image.new("RGBA", (W, H)); textbox(title, 110, C["hook"], 78, YEL)

def circles(n, t_in=None):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im)
    for k, df in enumerate(C["diffs"][:n]):
        x0, y0, x1, y1 = df["box"]; (a, b), (c, e) = to_panel(x0, y0), to_panel(x1, y1)
        r = max(c - a, e - b) / 2 + 14; mx, my = (a + c) / 2 + X, (b + e) / 2
        for yy in (Y1, Y2):
            d.ellipse((mx - r, my + yy - r, mx + r, my + yy + r), outline=RED, width=7)
        d.text((mx + r - 6, my + Y2 - r - 6), str(k + 1), font=F("Inter-Black.otf", 34), fill=WHITE, stroke_width=5, stroke_fill=RED, anchor="mm")
    return im

if PREVIEW:
    out = base.copy(); out.alpha_composite(title); out.alpha_composite(circles(len(C["diffs"])))
    out.convert("RGB").save(sys.argv[3] if len(sys.argv) > 3 else "/tmp/fehlersuche_preview.jpg", quality=90)
    mod.save((sys.argv[3] if len(sys.argv) > 3 else "/tmp/x.jpg").replace(".jpg", "_mod.jpg"), quality=92)
    sys.exit()

OUT = f"{REPO}/queue/" + C["folder"]; os.makedirs(OUT, exist_ok=True)
TMP = OUT + "/_frames"; os.makedirs(TMP, exist_ok=True)
DUR = float(C["dur"]); T0, T1 = C["count_start"], C["count_end"]; TR = C["reveal_start"]; TE = C.get("end_start", DUR - 3)
SUBS = C["subs"]; L_subs = []
for a, b, txt in SUBS:
    im = Image.new("RGBA", (W, H)); textbox(im, C.get("subs_y", 1680), txt, 46, WHITE, bg=(0, 0, 0, 210), font="Inter-Bold.otf", maxw=940); L_subs.append((a, b, im))
end = Image.new("RGBA", (W, H)); textbox(end, 300, C["question"], 58, WHITE, outline=RED)
N = int(DUR * FPS); nd = len(C["diffs"]); step = (TE - TR) / nd
for i in range(N):
    t = i / FPS; fr = base.copy()
    if t < TE: fr.alpha_composite(title)
    if T0 <= t < T1:  # Countdown-Balken + Zahl
        rem = T1 - t; d = ImageDraw.Draw(fr); fx = rem / (T1 - T0)
        d.rounded_rectangle((60, 290, W - 60, 320), 14, fill=(60, 60, 60))
        d.rounded_rectangle((60, 290, 60 + (W - 120) * fx, 320), 14, fill=YEL if rem > 3 else RED)
        pulse = 1 + 0.15 * max(0, 1 - (t % 1) / 0.25)
        d.text((W / 2, Y2 + PH + 110), f"{max(1, -int(-rem))}", font=F("Inter-Black.otf", int(120 * pulse)), fill=YEL if rem > 3 else RED, anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
    if t >= TR: fr.alpha_composite(circles(min(nd, int((t - TR) / step) + 1)))
    if t >= TE: fr.alpha_composite(end)
    for a, b, im in L_subs:
        if a <= t < b: fr.alpha_composite(im)
    fr.convert("RGB").save(f"{TMP}/{i:04d}.jpg", quality=92)

# Ton: Stimme vorn, Musik leise + Sidechain, Tick jede Sekunde im Countdown, "Pling" bei jedem Kreis
AUD = f"{REPO}/audio/levelup_vicecity_synthwave.mp3"
ticks = "+".join([f"between(t,{T0 + k},{T0 + k}+0.04)" for k in range(int(T1 - T0))])
plings = "+".join([f"between(t,{TR + k * step:.2f},{TR + k * step:.2f}+0.12)" for k in range(nd)])
af = (f"[2:a]adelay=200|200,loudnorm=I=-16:TP=-2,asplit=2[v][vsc];"
      f"[1:a]volume=0.10,afade=t=in:d=0.3,afade=t=out:st={DUR-1.2}:d=1.2[m0];"
      f"[m0][vsc]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=350[m];"
      f"aevalsrc='0.25*sin(2*PI*1200*t)*({ticks})+0.22*sin(2*PI*1760*t)*({plings})':s=44100:d={DUR}[fx];"
      f"[v][m][fx]amix=inputs=3:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5[a]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{TMP}/%04d.jpg", "-i", AUD,
                "-i", f"{REPO}/" + C["voice_file"], "-t", str(DUR), "-filter_complex", af, "-map", "0:v", "-map", "[a]",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high", "-crf", "19", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", f"{OUT}/video.mp4"], check=True)
P2.save(f"{OUT}/fake.jpg", quality=92)
subprocess.run(["rm", "-rf", TMP]); print("ok", OUT)
