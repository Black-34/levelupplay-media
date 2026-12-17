"""Reels aus Gameplay-Clips des Nutzers (beliebige 16:9-Auflösung -> 9:16).
Spielbild wird auf 1080 px Höhe skaliert und oben auf FGH px beschnitten (deutsche Untertitel/Prompts fallen weg).
Aufruf: python3 tools/make_user_clips2.py <upload-ordner> <outdir> granate|seil|hirsch"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UP, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
FI = "/usr/share/fonts/opentype/inter/"
def F(n, s): return ImageFont.truetype(FI + n, s)
RED = (255, 70, 90); YEL = (255, 220, 0); BLUE = (58, 160, 255); VIO = (155, 92, 255); ORA = (255, 120, 40); GRN = (60, 230, 120)
FG_Y = 400
def run(c): subprocess.run(c, check=True)
def png(name, draw):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); draw(d, im); p = f"{OUT}/{name}.png"; im.save(p); return p
def box_text(d, y, t, sz, col, outline=None):
    f = F("Inter-Black.otf", sz); tw = d.textlength(t, font=f)
    d.rounded_rectangle((W/2-tw/2-28, y-14, W/2+tw/2+28, y+sz+22), 22, fill=(0,0,0,215), outline=outline, width=6)
    d.text((W/2, y), t, font=f, fill=col, anchor="ma", stroke_width=3, stroke_fill=(0,0,0))
def hook(name, l1, l2, c2, sz=92):
    return png(name, lambda d, im: (box_text(d, 90, l1, sz, (255,255,255), c2), box_text(d, 250, l2, sz, c2)))
def wm_fn(fgh):
    def wm(d, im):
        w = Image.open(f"{REPO}/assets/brand/watermark.png").convert("RGBA"); w.thumbnail((130, 130)); im.alpha_composite(w, (W-w.width-24, FG_Y+16))
        d.text((W/2, H-60), "Fan content · not affiliated with Rockstar Games · own gameplay", font=F("Inter-Regular.otf", 26), fill=(255,255,255,170), anchor="mm")
    return wm
def endcard(name, q):
    def dr(d, im):
        d.rounded_rectangle((70, 1500, W-70, 1760), 28, fill=(0,0,0,225), outline=VIO, width=4)
        d.text((W/2, 1550), q, font=F("Inter-Black.otf", 58), fill=(255,255,255), anchor="ma")
        d.text((W/2, 1660), "@levelupplay2026 on YouTube, TikTok & Instagram", font=F("Inter-Bold.otf", 32), fill=BLUE, anchor="ma")
    return png(name, dr)
def label(name, t, col=(255,255,255), sz=56, y=1330):
    def dr(d, im):
        f = F("Inter-Black.otf", sz); lines = t.split("\n"); hh = len(lines)*(sz+16)
        mw = max(d.textlength(l, font=f) for l in lines)
        d.rounded_rectangle((W/2-mw/2-34, y-18, W/2+mw/2+34, y+hh+14), 22, fill=(0,0,0,230))
        for i, l in enumerate(lines): d.text((W/2, y+i*(sz+16)), l, font=f, fill=col, anchor="ma")
    return png(name, dr)
def render(src, segs, overlays, out, fgh=880):
    """segs: [(start,end,cx)], overlays: [(png, t0, t1)] auf der Ausgabezeitachse"""
    inputs = []; fc = ""
    for i, (a, b, cx) in enumerate(segs):
        inputs += ["-ss", str(a), "-t", str(b-a), "-i", src]
        fc += (f"[{i}:v]scale=-2:1080,split[a{i}][b{i}];[a{i}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.2[bg{i}];"
               f"[b{i}]crop=1080:{fgh}:{cx}:0[fg{i}];[bg{i}][fg{i}]overlay=0:{FG_Y},fps=30,setsar=1[v{i}];"
               f"[{i}:a]aresample=48000,afade=t=in:d=0.08,afade=t=out:st={b-a-0.1:.2f}:d=0.1[s{i}];")
    n = len(segs)
    fc += "".join(f"[v{i}][s{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca];"
    last = "cv"
    for j, (p, t0, t1) in enumerate(overlays):
        inputs += ["-i", p]; k = n + j
        fc += f"[{last}][{k}:v]overlay=enable='between(t,{t0},{t1})'[o{j}];"; last = f"o{j}"
    total = sum(b-a for a, b, _ in segs)
    fc += f"[{last}]null[v];[ca]volume=1.3,afade=t=out:st={total-0.6:.2f}:d=0.6[aout]"
    run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", "[v]", "-map", "[aout]", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out])
    return total

if "granate" in sys.argv:
    src = f"{UP}/4e8acc7c-160980.mp4"; fgh = 800
    segs = [(49.5, 52.0, 500), (12.5, 15.0, 380), (18.5, 20.5, 380), (46.0, 49.0, 420), (49.0, 59.5, 480)]
    # Ausgabe: 0-2.5 Hook, 2.5-5 Laden, 5-7 Gasse, 7-10 Kiste, 10-20.5 Werfer + Drohung
    T = 20.5
    ov = [(hook("g_hook", "FREE GRENADE", "LAUNCHER – CH. 2", RED), 0, 2.5), (png("g_wm", wm_fn(fgh)), 0, T),
          (label("g_s1", "1. Drive to this\nFERTILIZER shop", (255,255,255)), 2.5, 5.0),
          (label("g_s2", "2. Run into the alley\nbehind it", (255,255,255)), 5.0, 7.0),
          (label("g_s3", "3. Break open the\nwooden crate", YEL), 7.0, 10.0),
          (label("g_s4", "4. Grenade launcher\nis yours!", YEL), 10.0, 14.0),
          (label("g_s5", "“Whoa! You crazy?”", (255,255,255)), 14.0, 16.5),
          (label("g_s6", "“I'm outta here!”", YEL), 16.5, 18.6),
          (endcard("g_end", "Did you find it yet?"), 18.6, T)]
    print(render(src, segs, ov, f"{OUT}/granate.mp4", fgh))
if "seil" in sys.argv:
    src = f"{UP}/96e9e2f3-160981.mp4"
    segs = [(4.0, 9.0, 420), (22.0, 30.6, 420)]
    T = 13.6
    ov = [(hook("s_hook", "WHEN SOMEONE", "ANNOYS YOU...", ORA), 0, 3.0), (png("s_wm", wm_fn(880)), 0, T),
          (label("s_s1", "...and you have a\nTOW ROPE attached", YEL), 3.0, 6.5),
          (label("s_s2", "Off-road tour!", (255,255,255)), 6.5, 9.0),
          (label("s_s3", "BYE BYE!", RED, 80), 9.0, 11.6),
          (endcard("s_end", "Would you do this?"), 11.6, T)]
    print(render(src, segs, ov, f"{OUT}/seil.mp4"))
if "hirsch" in sys.argv:
    src = f"{UP}/659dfff1-160982.mp4"
    segs = [(4.0, 7.0, 560), (8.0, 12.0, 640), (19.5, 21.5, 520), (22.0, 27.0, 560)]
    T = 14.0
    ov = [(hook("h_hook", "THIS DEER =", "$11,500", GRN, 104), 0, 3.0), (png("h_wm", wm_fn(880)), 0, T),
          (label("h_s1", "Unique Buck\nbest weapon: Shrewsbury SM-69", (255,255,255), 50), 3.0, 7.0),
          (label("h_s2", "Go to the body", (255,255,255)), 7.0, 9.0),
          (label("h_s3", "Take a SNAPMATIC\nfor Bret & send it", YEL), 9.0, 12.0),
          (endcard("h_end", "Did you know this?"), 12.0, T)]
    print(render(src, segs, ov, f"{OUT}/hirsch.mp4"))
if "mist" in sys.argv:
    src = f"{UP}/a51d0529-162080.mp4"
    segs = [(50.0, 54.5, 300), (75.0, 81.5, 300), (87.5, 91.5, 300), (97.0, 101.0, 300)]
    T = 19.0
    ov = [(hook("m_hook", "SPECIAL DELIVERY", "FOR THE BOSS", ORA), 0, 2.6), (png("m_wm", wm_fn(880)), 0, T),
          (label("m_s1", "Side mission:\nMANURE SPREADER", YEL), 2.6, 4.5),
          (label("m_s2", "Front door too!", (255,255,255)), 4.5, 8.0),
          (label("m_s3", "“Knock knock...\nspecial delivery!”", YEL), 8.0, 11.0),
          (label("m_s4", "SHE'S HOME!", RED, 80), 11.0, 15.0),
          (endcard("m_end", "Would you do this?"), 15.0, T)]
    print(render(src, segs, ov, f"{OUT}/mist.mp4"))
