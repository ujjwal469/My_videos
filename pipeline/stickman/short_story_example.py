"""Short: Minimum Due ka jaal. 9:16, 30 fps, stickman cast, actions keyed to spoken words."""
import json, math, wave
from PIL import Image, ImageDraw
from folk2d.draw import *
from folk2d.money import mtext, rupees, count, IVORYM, INKM
from stick import draw_stick, INK

NAVY, NAVY2 = (28, 52, 88), (12, 24, 44)
CREAM = (250, 244, 230); GOLD = (237, 185, 72); TEAL = (40, 160, 130); RED = (226, 86, 70); GREY = (150, 162, 182)
CAPS = [l.rstrip("\n") for l in open("work/captions.txt", encoding="utf-8") if l.strip()]
LT = json.load(open("work/lines.json")); EV = json.load(open("work/events.json"))
_w = wave.open("work/vo.wav"); N = int(_w.getnframes() / _w.getframerate() * 30); _w.close()
def L(i): return int(round(LT[i][0] * 30))
def E(k): return int(round(EV[k] * 30))
def pop(f, f0, d=9): return back(prog(f, f0, f0 + d))
def fin(f, f0, d=12): return ease_out(prog(f, f0, f0 + d))
def T(c, s, x, y, size, col=CREAM, f=None, f0=None, ol=(10, 16, 30), olw=6, runs=None):
    k = 1.0 if f0 is None else pop(f, f0)
    if k > 0.01: mtext(c, s, x, y, size, col, ol, olw, scale=k, par=0, runs=runs)
def panel(c, x0, y0, x1, y1, f, f0, fill=(24, 44, 76), ol=GOLD):
    k = pop(f, f0)
    if k <= 0.01: return 0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; hw, hh = (x1 - x0) / 2 * k, (y1 - y0) / 2 * k
    c.rrect(cx - hw, cy - hh, cx + hw, cy + hh, 26, fill, ol, 4, 0); return k
def coin(c, x, y, r):
    c.ell(x, y, r, r, (226, 170, 60), INKM, 3, 0); c.ell(x, y, r * 0.72, r * 0.72, GOLD, None, 0, 0)
    mtext(c, "₹", x, y + 1, r, (120, 80, 20), None, 0, par=0, shadow=False)
def tick(c, x, y, s, col=TEAL):
    c.ell(x, y, 34 * s, 34 * s, col, INKM, 4, 0); c.line([(x - 15 * s, y), (x - 4 * s, y + 12 * s), (x + 16 * s, y - 14 * s)], (255, 255, 255), 7 * s, 0)
def cross(c, x, y, s, col=RED):
    c.ell(x, y, 34 * s, 34 * s, col, INKM, 4, 0)
    for a in (1, -1): c.line([(x - 13 * s, y - 13 * s * a), (x + 13 * s, y + 13 * s * a)], (255, 255, 255), 7 * s, 0)
def card_icon(c, x, y, s):
    c.rrect(x - 90 * s, y - 56 * s, x + 90 * s, y + 56 * s, 12 * s, (70, 110, 170), INKM, 4, 0)
    c.rrect(x - 90 * s, y - 30 * s, x + 90 * s, y - 12 * s, 0, (20, 30, 50), None, 0, 0)
    c.rrect(x - 70 * s, y + 6 * s, x - 30 * s, y + 30 * s, 5 * s, GOLD, None, 0, 0)
def phone_icon(c, x, y, s):
    c.rrect(x - 55 * s, y - 100 * s, x + 55 * s, y + 100 * s, 16 * s, (40, 40, 48), INKM, 4, 0)
    c.rrect(x - 45 * s, y - 86 * s, x + 45 * s, y + 86 * s, 8 * s, (90, 160, 220), None, 0, 0)
def bg(c, f, diwali=False):
    c.vgrad(NAVY, NAVY2)
    # always-moving backdrop: drifting rupee dots
    for i in range(14):
        x = (i * 137 + f * (0.6 + (i % 3) * 0.3)) % (W + 80) - 40
        y = 160 + (i * 211) % 1150 + 10 * math.sin(f * 0.05 + i)
        c.ell(x, y, 5 + (i % 3) * 2, 5 + (i % 3) * 2, (60, 90, 130), None, 0, 0)
    if diwali:
        for i in range(9):
            x = 60 + i * 120; y = 180 + 30 * math.sin(i * 1.3)
            fl = 0.6 + 0.4 * math.sin(f * 0.3 + i * 1.7)
            c.glow(x, y, 50, (255, 190, 90), 0.5 * fl, 0)
            c.ell(x, y + 16, 22, 10, (180, 90, 50), None, 0, 0); c.ell(x, y, 7, 12 * fl, (255, 220, 120), None, 0, 0)
    c.rrect(-20, 1270, W + 20, 1290, 0, (40, 66, 104), None, 0, 0)       # floor line

# ---------------------------------------------------------------- scenes (each fills its own frame range)
def s_hook(c, f):
    bg(c, f, diwali=f < L(1))
    if f < L(1):
        wk = f < E("phone") - 6
        x = lerp(-80, 360, fin(f, 0, E("phone") - 6)) if wk else 360
        draw_stick(c, x, 1270, 1.5, "rahul", "hold" if f >= E("phone") else "stand", "smile", f, walkf=f if wk else None)
        if f >= E("phone"):
            k = pop(f, E("phone")); phone_icon(c, 700, 860, 1.2 * k)
            T(c, "₹50,000", 700, 640, 84, GOLD, f, E("phone") + 3)
        if f >= E("card"):
            t = fin(f, E("card"), 14); card_icon(c, lerp(380, 560, t), 980 - 60 * math.sin(t * math.pi), 0.9)
        T(c, "Diwali", 540, 330, 64, GOLD, f, 4)
        return
    if f < L(2):
        # 12 monthly payments: coin flies from Rahul to the bank each month
        draw_stick(c, 260, 1270, 1.4, "rahul", "pay", "smile", f)
        c.rrect(660, 820, 960, 1270, 10, (70, 90, 130), INKM, 4, 0); c.poly([(640, 820), (980, 820), (810, 700)], (90, 110, 150), INKM, 4, 0)
        mtext(c, "BANK", 810, 900, 50, CREAM, None, 0, par=0)
        span = L(2) - L(1); per = span / 12
        m = min(12, int((f - L(1)) / per) + 1)
        ph = ((f - L(1)) % per) / per
        coin(c, lerp(400, 800, ph), lerp(1010, 980, ph) - 120 * math.sin(ph * math.pi), 26)
        c.rrect(340, 330, 740, 560, 18, CREAM, INKM, 4, 0); c.rrect(340, 330, 740, 400, 18, RED, INKM, 4, 0)
        mtext(c, "Mahina", 540, 366, 40, CREAM, None, 0, par=0, shadow=False)
        mtext(c, str(m), 540, 480, 110, INKM, None, 0, par=0, shadow=False)
        return
    if f < L(3):
        draw_stick(c, 360, 1270, 1.5, "rahul", "headhold", "shock", f)
        k = pop(f, E("40k"))
        if k > 0.01:
            c.rrect(520, 560, 930, 860, 26, RED, INKM, 5, 0)
            mtext(c, "Udhaar", 725, 640, 54, CREAM, None, 0, par=0, scale=k)
            mtext(c, "₹40,000+", 725, 760, 80, CREAM, None, 0, par=0, scale=k)
        T(c, "1 saal baad…", 540, 360, 60, CREAM, f, L(2))
        return
    draw_stick(c, 540, 1270, 1.5, "rahul", "shrug", "worried", f)
    T(c, "?", 540, 560, 300 * (1 + 0.05 * math.sin(f * 0.3)), GOLD, f, L(3))

def s_intro(c, f):
    bg(c, f)
    # creative backdrop: ring of rupee coins orbiting behind the presenter
    cx, cy = 540, 820
    for i in range(10):
        a = f * 0.03 + i * 2 * math.pi / 10
        coin(c, cx + 330 * math.cos(a), cy + 200 * math.sin(a) - 40, 22)
    draw_stick(c, 540, 1270, 1.7, "rahul", "wave" if f < E("jaal") else "point", "smile", f, talk=True)
    T(c, "Main Rahul", 540, 300, 64, CREAM, f, L(4))
    if f >= E("jaal") - 8:
        k = fin(f, E("jaal") - 8, 16)
        for i in range(7):   # a net drawing itself across the title
            x = 160 + i * 127
            c.line([(x, 360), (x, 360 + 200 * k)], (110, 130, 170), 3, 0)
        for j in range(3): c.line([(150, 380 + j * 80), (150 + 780 * k, 380 + j * 80)], (110, 130, 170), 3, 0)
        T(c, "Minimum Due", 540, 430, 80, GOLD, f, E("jaal") - 8)
        T(c, "ka JAAL", 540, 530, 80, RED, f, E("jaal"))

def s_bill(c, f):
    bg(c, f)
    k = panel(c, 100, 260, 940, 800, f, L(5), CREAM, INKM)
    if k > 0.5:
        mtext(c, "Credit Card Bill", 540, 320, 50, INKM, None, 0, par=0, shadow=False)
        c.line([(170, 370), (910, 370)], (200, 190, 170), 3, 0)
        for yy in (470, 620):   # rows visible from the start, filled in as they are spoken
            c.rrect(160, yy - 60, 920, yy + 60, 14, None, (220, 210, 190), 3, 0)
        if f >= E("total"):
            hl = f < E("min")
            c.rrect(160, 410, 920, 530, 14, (250, 228, 170) if hl else CREAM, None, 0, 0)
            mtext(c, "Total Due", 360, 470, 50, INKM, None, 0, par=0, shadow=False, scale=pop(f, E("total")))
            mtext(c, "₹50,000", 760, 470, 56, INKM, None, 0, par=0, shadow=False, scale=pop(f, E("total")))
        if f >= E("min"):
            c.rrect(160, 560, 920, 680, 14, (250, 228, 170) if f >= E("min") else CREAM, None, 0, 0)
            mtext(c, "Minimum Due", 380, 620, 50, RED, None, 0, par=0, shadow=False, scale=pop(f, E("min")))
            mtext(c, "₹2,500", 760, 620, 56, RED, None, 0, par=0, shadow=False, scale=pop(f, E("min")))
    if f >= L(6):
        if f >= E("latefee"): tick(c, 140, 900, 1.2 * pop(f, E("latefee"))); T(c, "Late fee bachi", 420, 900, 50, TEAL, f, E("latefee"))
        if f >= E("byaaj"): cross(c, 140, 1040, 1.2 * pop(f, E("byaaj"))); T(c, "Byaaj nahi bacha", 440, 1040, 50, RED, f, E("byaaj"))
        draw_stick(c, 830, 1270, 1.0, "rahul", "think" if f < E("byaaj") else "shrug", "neutral" if f < E("byaaj") else "worried", f)
    else:
        draw_stick(c, 830, 1270, 1.0, "rahul", "point", "neutral", f, flip=True, look=-1)

def s_rate(c, f):
    bg(c, f)
    draw_stick(c, 200, 1270, 1.3, "rahul", "headhold" if f >= E("42") else "stand", "shock" if f >= E("42") else "worried", f)
    if f >= E("35"):
        k = panel(c, 360, 300, 940, 560, f, E("35"))
        if k > 0.5:
            mtext(c, "3.5%", 650, 400, 120, GOLD, None, 0, par=0)
            mtext(c, "har mahina", 650, 510, 44, CREAM, None, 0, par=0)
    if f >= E("42"):
        k = panel(c, 360, 600, 940, 860, f, E("42"), (120, 40, 34), (250, 200, 180))
        if k > 0.5:
            mtext(c, "≈ 42%", 650, 700, 120, CREAM, None, 0, par=0)
            mtext(c, "har saal", 650, 810, 44, (250, 220, 200), None, 0, par=0)
    if f >= E("ifp"):
        k = pop(f, E("ifp"))
        off = f >= E("khatam")
        c.rrect(360, 920, 940, 1040, 60, (90, 96, 110) if off else TEAL, INKM, 4, 0)
        mtext(c, "Interest-free period", 650, 980, 40, (200, 200, 205) if off else CREAM, None, 0, par=0, scale=k)
        if off:
            cross(c, 420, 1150, 1.0 * pop(f, E("khatam")))
            T(c, "KHATAM", 650, 1150, 64, RED, f, E("khatam"))

def s_paid(c, f):
    bg(c, f)
    base, top = 1150, 480; vmax = 28343
    if f >= L(10):
        h = (base - top) * fin(f, L(10), int((E("28k") - L(10)) + 14))
        c.rrect(160, base - h, 380, base, 14, GOLD, INKM, 4, 0)
        T(c, "Bhare", 270, base + 50, 44, CREAM)
        T(c, "~₹28,000", 270, base - h - 50, 56, GOLD, f, E("28k") + 14)
    if f >= E("9k"):
        h2 = (base - top) * 9174 / vmax * fin(f, E("9k"), 16)
        c.rrect(480, base - h2, 700, base, 14, TEAL, INKM, 4, 0)
        T(c, "Udhaar ghata", 590, base + 50, 44, CREAM)
        T(c, "sirf ₹9,000", 590, base - h2 - 50, 56, TEAL, f, E("9k") + 10)
    draw_stick(c, 840, 1270, 1.0, "rahul", "headhold" if f >= E("9k") else "stand", "sad" if f >= E("9k") else "neutral", f, flip=True)
    T(c, "1 saal ka hisaab", 540, 250, 58, CREAM, f, L(10))

def s_years(c, f):
    bg(c, f)
    if f < L(13):
        y = 2026 + int(round(15 * fin(f, E("15y") - 10, 22))) if f >= E("15y") - 10 else 2026
        c.rrect(300, 380, 780, 700, 20, CREAM, INKM, 4, 0); c.rrect(300, 380, 780, 470, 20, RED, INKM, 4, 0)
        mtext(c, "Saal", 540, 425, 46, CREAM, None, 0, par=0, shadow=False)
        mtext(c, str(y), 540, 590, 130, INKM, None, 0, par=0, shadow=False)
        if f >= E("15y"): T(c, "15 saal!", 540, 820, 90, GOLD, f, E("15y") + 12)
        draw_stick(c, 540, 1270, 1.2, "rahul", "shrug" if f < E("15y") else "headhold", "worried" if f < E("15y") else "shock", f)
        return
    phone_icon(c, 300, 720, 1.4)
    v = 50000 if f < E("15L") else count(f, E("15L"), E("15L") + 24, 50000, 149095)
    c.rrect(480, 560, 930, 760, 22, (250, 236, 196), INKM, 4, 0)
    mtext(c, rupees(round(v, -3)), 705, 660, 72, RED if f >= E("15L") else INKM, None, 0, par=0, shadow=False)
    if f >= E("15L") + 24: T(c, "≈ 3 guna!", 705, 860, 70, RED, f, E("15L") + 24)
    draw_stick(c, 760, 1270, 1.0, "rahul", "headhold" if f >= E("15L") else "stand", "shock" if f >= E("15L") else "neutral", f, flip=True)
    T(c, "Maan lo: 3.5%/mahina byaaj, minimum due 5%,", 540, 1335, 28, GREY, olw=3)
    T(c, "koi nayi kharidari nahi. GST alag.", 540, 1372, 28, GREY, olw=3)

def s_fix(c, f):
    bg(c, f)
    draw_stick(c, 260, 1270, 1.5, "rahul", "cheer" if f < E("more") else "thumb", "smile", f, talk=True)
    if f >= E("fullbill"):
        k = panel(c, 450, 420, 940, 600, f, E("fullbill"), (24, 70, 60), TEAL)
        if k > 0.5: tick(c, 520, 510, 1.0); mtext(c, "Poora bill", 730, 510, 54, CREAM, None, 0, par=0)
    if f >= E("more"):
        k = panel(c, 450, 660, 940, 840, f, E("more"))
        if k > 0.5: tick(c, 520, 750, 1.0, GOLD); mtext(c, "Minimum se", 735, 720, 42, CREAM, None, 0, par=0); mtext(c, "zyada", 735, 785, 42, CREAM, None, 0, par=0)
    T(c, "Hal simple hai", 540, 290, 64, GOLD, f, L(14))

def s_end(c, f):
    bg(c, f)
    draw_stick(c, 330, 1270, 1.5, "rahul", "pointdown", "smile", f, talk=True)
    k = panel(c, 500, 420, 940, 700, f, L(16))
    if k > 0.5:
        mtext(c, "Poora hisaab", 720, 510, 50, CREAM, None, 0, par=0)
        mtext(c, "FULL VIDEO", 720, 610, 60, GOLD, None, 0, par=0)
    if f >= E("link"):
        b = 20 * math.sin(f * 0.4)
        for i in range(3):
            y = 820 + i * 70 + b
            c.poly([(680, y), (760, y), (720, y + 50)], GOLD, INKM, 3, 0)
        T(c, "Link neeche", 720, 1080, 56, CREAM, f, E("link"))
    T(c, "Sirf jaankari, salaah nahi", 540, 1340, 30, GREY, olw=3)

SCENES = [(0, s_hook), (4, s_intro), (5, s_bill), (7, s_rate), (10, s_paid), (12, s_years), (14, s_fix), (16, s_end)]
def scene_at(f):
    cur = SCENES[0][1]
    for li, fn in SCENES:
        if f >= L(li): cur = fn
    return cur

# ---------------------------------------------------------------- captions: <= 4 words, centred
def chunks(i):
    w = CAPS[i].split(); n = len(w); k = max(1, math.ceil(n / 4)); per = math.ceil(n / k)
    cs = [" ".join(w[j:j + per]) for j in range(0, n, per)]
    t0, t1 = LT[i]; tot = sum(len(x) for x in cs); out = []; t = t0
    for x in cs:
        d = (t1 - t0) * len(x) / tot; out.append((t, t + d, x)); t += d
    return out
CH = [x for i in range(len(CAPS)) for x in chunks(i)]
def runs_for(s):
    return [(w + " ", GOLD if (any(ch.isdigit() for ch in w) or "₹" in w) else IVORYM) for w in s.split(" ")]
def caption(c, f):
    t = f / 30
    for a, b, s in CH:
        if a - 0.04 <= t < b + 0.1:
            mtext(c, "", 540, 1450, 62, IVORYM, (10, 8, 6), 6, par=0, runs=runs_for(s)); return
    # between chunks keep the last one so captions never blink off
    last = [x for x in CH if x[1] <= t]
    if last and t - last[-1][1] < 0.4: mtext(c, "", 540, 1450, 62, IVORYM, (10, 8, 6), 6, par=0, runs=runs_for(last[-1][2]))

def frame(f):
    c = Canvas()
    scene_at(f)(c, f)
    im = grade(c.final(), vign=0.18)
    c2 = Canvas(); c2.img = im.convert("RGBA").resize((W * SS, H * SS), Image.BILINEAR); c2.d = ImageDraw.Draw(c2.img, "RGBA")
    caption(c2, f)
    return c2.final()
