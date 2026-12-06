"""SIP explainer - Money Simply Told. 16:9, 30 fps. Scene per line range; captions centred in the lower third."""
import json, math, os
from PIL import Image, ImageDraw
from folk2d.draw import *
from folk2d.human import look, draw_human, hpose, walk
from folk2d.money import *
from cast import RAHUL, RAHUL_OLD, AMAN, AMAN_OLD, PRIYA

NAVY, NAVY2 = (28, 52, 88), (16, 32, 58)
CREAM = (250, 244, 230); GOLD = (237, 185, 72); TEAL = (40, 150, 130); RED = (214, 84, 70); GREY = (150, 162, 182)

CAPS = [l.rstrip("\n") for l in open("work/captions.txt", encoding="utf-8") if l.strip()]
LT = json.load(open("work/lines.json"))                # [[t0, t1], ...] seconds, one per caption line
import wave as _wv
_w = _wv.open("work/vo.wav"); N = int(_w.getnframes() / _w.getframerate() * 30); _w.close()
def L(i): return int(round(LT[i][0] * 30))          # frame where line i starts
def LE(i): return int(round(LT[i][1] * 30))

# ---------------------------------------------------------------- helpers
def bg(c, top=NAVY, bot=NAVY2):
    c.vgrad(top, bot)
    c.rrect(-50, 905, W + 50, H + 60, 0, (14, 28, 50), None, 0, 0)        # floor band
def pop(f, f0, d=10): return back(prog(f, f0, f0 + d))
def fin(f, f0, d=12): return ease_out(prog(f, f0, f0 + d))
def T(c, s, x, y, size, col=CREAM, f=None, f0=None, ol=(12, 20, 36), olw=5, runs=None, sc=1.0):
    k = 1.0 if f0 is None else pop(f, f0)
    if k > 0.01: mtext(c, s, x, y, size, col, ol, olw, scale=k * sc, par=0, runs=runs)
def card(c, x0, y0, x1, y1, f, f0, fill=(250, 244, 230), ol=(12, 20, 36)):
    k = pop(f, f0)
    if k <= 0.01: return 0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; hw, hh = (x1 - x0) / 2 * k, (y1 - y0) / 2 * k
    c.rrect(cx - hw + 8, cy - hh + 12, cx + hw + 8, cy + hh + 12, 26, (0, 0, 0, 70), None, 0, 0)
    c.rrect(cx - hw, cy - hh, cx + hw, cy + hh, 26, fill, ol, 4, 0)
    return k
def lakh(v):
    if v >= 1e7: return f"₹{v/1e7:.2f} Cr".replace(".00", "")
    if v >= 1e5: return f"₹{v/1e5:.1f} L".replace(".0 ", " ")
    return rupees(v)
def person(c, L_, x, y, s, f, seed, **k):
    return draw_human(c, x, y, s, L_, hpose(f, seed, **k), view="front", par=0)
def coin(c, x, y, r, f=0, par=0):
    c.ell(x, y, r, r, (226, 170, 60), INKM, 3, par); c.ell(x, y, r * 0.72, r * 0.72, GOLD, None, 0, par)
    mtext(c, "₹", x, y + 1, r * 1.0, (120, 80, 20), None, 0, par=par, shadow=False)
def gullak(c, x, y, s, par=0):
    c.ell(x, y, 150 * s, 120 * s, (196, 104, 62), INKM, 5, par)
    c.ell(x - 40 * s, y - 40 * s, 50 * s, 30 * s, (220, 140, 96), None, 0, par)
    c.rrect(x - 60 * s, y - 135 * s, x + 60 * s, y - 105 * s, 10 * s, (170, 86, 50), INKM, 4, par)
    c.rrect(x - 40 * s, y - 128 * s, x + 40 * s, y - 116 * s, 4 * s, (40, 20, 14), None, 0, par)
    for dx in (-80, 80): c.ell(x + dx * s, y + 110 * s, 22 * s, 14 * s, (170, 86, 50), INKM, 4, par)
def pot(c, x, y, s, label=None, par=0):
    c.poly([(x - 230 * s, y - 170 * s), (x + 230 * s, y - 170 * s), (x + 190 * s, y + 150 * s), (x - 190 * s, y + 150 * s)], (70, 110, 160), INKM, 5, par)
    c.ell(x, y - 170 * s, 230 * s, 40 * s, (50, 84, 128), INKM, 5, par)
    c.ell(x, y - 172 * s, 200 * s, 28 * s, (226, 170, 60), None, 0, par)
    if label: mtext(c, label, x, y, 54 * s, CREAM, INKM, 4, par=par)
def building(c, x, y, w, h, col, par=0):
    c.rrect(x - w / 2, y - h, x + w / 2, y, 6, col, INKM, 4, par)
    for r in range(int(h // 50)):
        for q in (-1, 1): c.rrect(x + q * w / 4 - 12, y - h + 20 + r * 50, x + q * w / 4 + 12, y - h + 44 + r * 50, 3, (250, 230, 160), None, 0, par)
def arrow(c, x0, y0, x1, y1, col, w=8, t=1.0):
    x1, y1 = lerp(x0, x1, t), lerp(y0, y1, t)
    if t < 0.05: return
    c.line([(x0, y0), (x1, y1)], col, w, 0)
    a = math.atan2(y1 - y0, x1 - x0); L_ = 28
    c.poly([(x1, y1), (x1 - L_ * math.cos(a - 0.5), y1 - L_ * math.sin(a - 0.5)), (x1 - L_ * math.cos(a + 0.5), y1 - L_ * math.sin(a + 0.5))], col, None, 0, 0)
def tick(c, x, y, s, col=TEAL):
    c.ell(x, y, 34 * s, 34 * s, col, INKM, 4, 0); c.line([(x - 15 * s, y), (x - 4 * s, y + 12 * s), (x + 16 * s, y - 14 * s)], (255, 255, 255), 7 * s, 0)
def cross(c, x, y, s, col=RED):
    c.ell(x, y, 34 * s, 34 * s, col, INKM, 4, 0)
    for a in (1, -1): c.line([(x - 13 * s, y - 13 * s * a), (x + 13 * s, y + 13 * s * a)], (255, 255, 255), 7 * s, 0)
def clock(c, x, y, r, f):
    c.ell(x, y, r, r, CREAM, INKM, 6, 0)
    for k in range(12):
        a = k * math.pi / 6; c.line([(x + 0.82 * r * math.cos(a), y + 0.82 * r * math.sin(a)), (x + 0.92 * r * math.cos(a), y + 0.92 * r * math.sin(a))], INKM, 5, 0)
    a1 = f * 0.25; a2 = f * 0.02
    c.line([(x, y), (x + 0.75 * r * math.sin(a1), y - 0.75 * r * math.cos(a1))], INKM, 6, 0)
    c.line([(x, y), (x + 0.5 * r * math.sin(a2), y - 0.5 * r * math.cos(a2))], GOLD, 10, 0)
    c.ell(x, y, 10, 10, INKM, None, 0, 0)
def section(c, f, f0, title):
    """small section label top-left"""
    k = fin(f, f0, 14)
    if k > 0.01:
        c.rrect(60, 50, 60 + 30 + len(title) * 21, 110, 30, GOLD, INKM, 3, 0)
        mtext(c, title, 75 + len(title) * 10.5, 80, 34, (30, 24, 20), None, 0, par=0, shadow=False, alpha=k)

# ---------------------------------------------------------------- scenes
def s_hook(c, f):
    bg(c)
    old = f >= L(2)
    if old and f < L(2) + 6: c.fill((255, 250, 230), 0.6 * (1 - (f - L(2)) / 6))
    person(c, RAHUL_OLD if old else RAHUL, 560, 900, 0.95, f, 1, expr="smile" if f >= L(3) else "neutral")
    person(c, AMAN_OLD if old else AMAN, 1360, 900, 0.95, f, 2, expr="sad" if f >= L(5) else "neutral")
    if f < L(2):
        T(c, "Same salary", 960, 170, 64, CREAM, f, L(0) + 20)
        T(c, "₹2,000 / mahina", 960, 260, 60, GOLD, f, L(1))
    else:
        T(c, "60 saal ki umar", 960, 90, 54, CREAM, f, L(2))
        if f >= L(3):
            n = count(f, L(3), L(3) + 30, 0, 38); coin_jar(c, 560, 420, 0.8, n, 40, f, par=0)
            T(c, "₹1.1 Cr", 800, 300, 84, GOLD, f, L(3) + 8)
        if f >= L(5):
            n = count(f, L(5), L(5) + 20, 0, 12); coin_jar(c, 1360, 420, 0.8, n, 40, f, par=0)
            T(c, "₹34 L", 1600, 300, 84, GOLD, f, L(5) + 4)
        if f >= L(6):
            k = pop(f, L(6)); T(c, "?", 960, 520, 220 * (1 + 0.04 * math.sin(f * 0.2)), GOLD, f, L(6))
        if f >= L(7): T(c, "Paisa nahi…", 960, 720, 54, CREAM, f, L(7))

def s_intro(c, f):
    bg(c)
    items = [("SIP kya hai?", 8, TEAL), ("Compounding ka jaadu", 9, GOLD), ("Woh ek galti", 10, RED)]
    shrink = fin(f, L(11), 20)
    for i, (t, li, col) in enumerate(items):
        x = 380 + i * 580
        y = 420 - 60 * shrink
        k = card(c, x - 250, y - 160, x + 250, y + 160, f, L(li), (24, 44, 76), col)
        if k > 0.5:
            c.ell(x, y - 60, 46, 46, col, INKM, 4, 0); mtext(c, str(i + 1), x, y - 58, 52, (20, 20, 30), None, 0, par=0, shadow=False)
            mtext(c, t, x, y + 60, 44, CREAM, INKM, 3, par=0)

def s_gullak(c, f):
    bg(c, (60, 48, 70), (30, 24, 40))
    s = 1.0 + 0.25 * fin(f, L(15), 30)
    gullak(c, 960, 640, 1.5 * s)
    period = 9; n = max(0, (f - L(13)) // period) if f >= L(13) else 0
    if f >= L(13):
        ph = ((f - L(13)) % period) / period
        coin(c, 960, 240 + ph * 230, 26)
    day = min(365, int(n * 2.2) + (1 if f >= L(13) else 0))
    if f >= L(13): T(c, f"Din {day}", 1500, 300, 60, GOLD)
    if f >= L(14): T(c, "1 sikka = chhota", 420, 300, 50, CREAM, f, L(14))
    if f >= L(15): T(c, "Saal ke end: bhaari!", 960, 170, 64, GOLD, f, L(15))

def s_sipdef(c, f):
    bg(c)
    section(c, f, L(16), "SIP kya hai?")
    if f < L(17):
        T(c, "SIP = gullak jaisa", 960, 420, 80, GOLD, f, L(16)); return
    if f < L(18):
        for i, (a, b) in enumerate((("S", "ystematic"), ("I", "nvestment"), ("P", "lan"))):
            x = 960; y = 260 + i * 150
            T(c, "", x, y, 10)
            mtext(c, a + b, x, y, 100, CREAM, INKM, 5, par=0, runs=[(a, GOLD), (b, CREAM)], reveal=fin(f, L(17) + i * 10, 18))
        return
    if f < L(19):
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        for i, m in enumerate(months):
            x = 330 + (i % 6) * 252; y = 260 + (i // 6) * 300
            k = pop(f, L(18) + i * 4)
            if k < 0.01: continue
            c.rrect(x - 105 * k, y - 110 * k, x + 105 * k, y + 110 * k, 14, CREAM, INKM, 4, 0)
            c.rrect(x - 105 * k, y - 110 * k, x + 105 * k, y - 60 * k, 14, RED, INKM, 4, 0)
            mtext(c, m, x, y - 85 * k, 34 * k, CREAM, None, 0, par=0, shadow=False)
            mtext(c, "5", x, y - 5 * k, 70 * k, INKM, None, 0, par=0, shadow=False)
            if f > L(18) + i * 4 + 12: c.arc(x, y - 5, 52, 46, 0, 360, TEAL, 6, 0); coin(c, x + 60, y + 70, 24)
        T(c, "Fixed date · Fixed amount", 960, 860, 52, GOLD, f, L(18) + 30)
        return
    k = fin(f, L(19), 20)
    gullak(c, 960 - 420 * k, 560, 1.2 * (1 - 0.4 * k))
    if k > 0.3: arrow(c, 760, 560, 1000, 560, GOLD, 10, fin(f, L(19) + 6, 14))
    if k > 0.5: pot(c, 1300, 600, 0.9 * pop(f, L(19) + 12), "Mutual Fund")

def s_pot(c, f):
    bg(c)
    section(c, f, L(20), "Mutual fund")
    x0 = 960 if f < L(22) else 700
    pot(c, x0, 600, 1.0, None)
    if f < L(22):
        looks = [RAHUL, PRIYA, AMAN, AMAN_OLD, RAHUL_OLD]
        for i, Lk in enumerate(looks):
            x = 220 + i * 370 if i < 2 else 220 + (i + 1) * 370 if i < 4 else 1700
            if i == 2: x = 1340
            if i == 3: x = 1700
            if i == 4: x = 590
            xs = [180, 1740, 1460, 460, 1180]; x = xs[i]
            person(c, Lk, x, 980, 0.75, f, i + 3, armR=(60, 30))
            if f >= L(21):
                ph = ((f - L(21) + i * 7) % 28) / 28
                cx = lerp(x + 40, x0, ph); cy = lerp(650, 420, ph) - 160 * math.sin(ph * math.pi)
                coin(c, cx, cy, 18)
        T(c, "Hazaaron log · thoda thoda", 960, 160, 54, GOLD, f, L(21))
        return
    if f < L(23):
        names = ["Company A", "Company B", "Company C", "Company D"]
        for i, nm in enumerate(names):
            x = 1150 + i * 200; h = 220 + (i % 2) * 90
            k = pop(f, L(22) + 6 + i * 5)
            if k > 0.01:
                building(c, x, 880, 150 * k, h * k, [(90, 130, 180), (120, 100, 160), (80, 150, 130), (170, 120, 90)][i])
                arrow(c, x0 + 220, 520, x, 880 - h - 20, GOLD, 6, fin(f, L(22) + i * 5, 10))
        T(c, "Expert team paisa lagati hai", 1300, 180, 50, CREAM, f, L(22))
        return
    k = fin(f, L(23), 14)
    c.poly([(x0, 430), (x0 + 200 * k + 1, 430), (x0 + 170 * k + 1, 740), (x0, 740)], GOLD, INKM, 4, 0)
    if f >= L(24):
        c.rrect(1150, 360, 1650, 520, 30, CREAM, INKM, 4, 0); mtext(c, "1 hissa = 1 Unit", 1400, 440, 56, INKM, None, 0, par=0, shadow=False, scale=pop(f, L(24)))
    if f >= L(25):
        k2 = card(c, 1220, 600, 1580, 720, f, L(25), (250, 236, 196))
        if k2 > 0.5: mtext(c, "NAV ₹50", 1400, 660, 60, INKM, None, 0, par=0, shadow=False)
        T(c, "1 unit ki keemat", 1400, 790, 44, CREAM, f, L(25) + 8)
    if f >= L(26): T(c, "Bas. Itna hi!", 700, 180, 64, GOLD, f, L(26))

def s_pizza(c, f):
    bg(c)
    T(c, "Shuru karne ke liye bahut paisa nahi", 960, 160, 54, CREAM, f, L(27))
    if f >= L(28):
        for i, v in enumerate(("₹100", "₹500")):
            x = 520 + i * 330; k = pop(f, L(28) + i * 10)
            if k > 0.01:
                coin(c, x, 470, 120 * k); T(c, v, x, 650, 64, GOLD)
        T(c, "/ mahina se bhi", 690, 760, 46, CREAM, f, L(28) + 20)
    if f >= L(29):
        k = pop(f, L(29)); x, y, r = 1420, 470, 170 * k
        if r > 2:
            c.ell(x, y, r, r, (226, 160, 70), INKM, 5, 0); c.ell(x, y, r * 0.86, r * 0.86, (236, 100, 60), None, 0, 0)
            for a in range(6): c.line([(x, y), (x + r * math.cos(a * 1.047), y + r * math.sin(a * 1.047))], (200, 130, 60), 4, 0)
            for (dx, dy) in ((-60, -40), (50, -70), (30, 50), (-50, 60), (90, 10)): c.ell(x + dx * k, y + dy * k, 18 * k, 18 * k, (150, 30, 30), None, 0, 0)
        T(c, "Ek pizza se bhi kam", 1420, 700, 56, GOLD, f, L(29) + 6)

def s_snow(c, f):
    bg(c, (120, 160, 210), (70, 110, 170))
    c.poly([(0, 220), (1920, 980), (1920, 1080), (0, 1080)], (236, 242, 250), INKM, 4, 0)
    c.poly([(0, 120), (260, 60), (520, 230), (0, 300)], (250, 252, 255), INKM, 3, 0)
    t = prog(f, L(32), L(36)); x = lerp(120, 1650, ease_io(t)); y = 220 + (x / 1920) * 760
    r = lerp(22, 170, t ** 1.6)
    c.ell(x, y - r, r, r, (252, 252, 255), INKM, 5, 0)
    a = x / max(r, 1)
    c.line([(x, y - r), (x + r * 0.8 * math.cos(a), y - r + r * 0.8 * math.sin(a))], (200, 210, 230), 4, 0)
    if f < L(32): T(c, "Compounding = barf ka gola", 960, 170, 60, NAVY2, f, L(30), ol=(255, 255, 255), olw=4)
    if f >= L(36):
        k = fin(f, L(36), 14)
        c.rrect(560, 120, 1360, 420, 30, (250, 244, 230, int(240 * k)), INKM, 4, 0)
        if f >= L(37): T(c, "Paise par kamaai", 960, 190, 52, INKM, f, L(37), ol=None)
        if f >= L(38): T(c, "Kamaai par bhi kamaai", 960, 270, 52, INKM, f, L(38), ol=None)
        if f >= L(39): T(c, "= Byaaj pe byaaj", 960, 360, 62, (190, 120, 20), f, L(39), ol=None)

GROW = [(5, 120000, 162207), (10, 240000, 448072), (20, 480000, 1839715), (30, 720000, 6161946)]
def s_growth(c, f):
    bg(c)
    section(c, f, L(40), "Compounding ka hisaab")
    T(c, "₹2,000 / mahina  ·  12% saalana (sirf andaaza)", 960, 170, 46, CREAM, f, L(41))
    if f >= L(43): T(c, "Guarantee nahi", 1640, 80, 34, RED, f, L(43))
    base, top = 800, 260; vmax = 6161946
    starts = [(44, 45), (47, 48), (50, 51), (53, 54)]
    for i, ((yr, inv, val), (li, lv)) in enumerate(zip(GROW, starts)):
        if f < L(li): continue
        x = 360 + i * 400
        hi = (base - top) * inv / vmax * fin(f, L(li), 16); hv = (base - top) * val / vmax * fin(f, L(lv), 22)
        c.rrect(x - 110, base - max(hi, 6), x - 10, base, 8, GREY, INKM, 3, 0)
        if f >= L(lv): c.rrect(x + 10, base - max(hv, 6), x + 110, base, 8, GOLD, INKM, 3, 0)
        T(c, f"{yr} saal", x, base + 50, 42, CREAM)
        T(c, lakh(inv), x - 60, base - hi - 40, 32, CREAM, f, L(li) + 10)
        if f >= L(lv): T(c, lakh(val), x + 60, base - hv - 45, 40, GOLD, f, L(lv) + 16)
    c.rrect(200, 240, 230, 270, 6, GREY, INKM, 2, 0); mtext(c, "Daale", 300, 255, 32, CREAM, None, 0, par=0)
    c.rrect(200, 290, 230, 320, 6, GOLD, INKM, 2, 0); mtext(c, "Bane", 295, 305, 32, CREAM, None, 0, par=0)
    if f >= L(55):
        k = fin(f, L(55), 20)
        pts = [(360 + i * 400 + 60, base - (base - top) * v / vmax - 70) for i, (_, _, v) in enumerate(GROW)]
        c.line(pts[: max(2, int(1 + 3 * k + 0.999))], TEAL, 6, 0)
    if f >= L(56): T(c, "Aakhir mein tez!", 1300, 420, 60, TEAL, f, L(56))

def s_time(c, f):
    bg(c)
    T(c, "Compounding ko kya chahiye?", 960, 170, 60, CREAM, f, L(57))
    clock(c, 960, 520, 200, f)
    if f >= L(58):
        cross(c, 520, 520, 1.6 * pop(f, L(58))); T(c, "Paisa", 520, 640, 56, CREAM, f, L(58))
        tick(c, 1400, 520, 1.6 * pop(f, L(58) + 14)); T(c, "Waqt", 1400, 640, 64, GOLD, f, L(58) + 14)

def s_race(c, f):
    bg(c)
    section(c, f, L(59), "Rahul vs Aman")
    ax0, ax1 = 520, 1780
    def AX(age): return ax0 + (ax1 - ax0) * (age - 25) / 35
    rows = [(380, RAHUL, RAHUL_OLD, "Rahul", 25), (720, AMAN, AMAN_OLD, "Aman", 35)]
    old = f >= L(68)
    for (y, yl, ol_, nm, start) in rows:
        person(c, ol_ if old else yl, 230, y + 150, 0.62, f, start, expr="smile" if (nm == "Rahul" and f >= L(69)) else ("sad" if nm == "Aman" and f >= L(70) and f < L(72) else "neutral"))
        T(c, nm, 380, y + 120, 42, CREAM)
        c.line([(ax0, y + 120), (ax1, y + 120)], (80, 100, 130), 4, 0)
        for age in (25, 35, 45, 60):
            c.line([(AX(age), y + 110), (AX(age), y + 130)], (120, 140, 170), 3, 0); mtext(c, str(age), AX(age), y + 155, 28, GREY, None, 0, par=0, shadow=False)
        li = 61 if nm == "Rahul" else 63
        if f >= L(li):
            g = fin(f, L(li), 40) if f < L(64) else fin(f, L(64), 40) * 0 + 1
            xend = lerp(AX(start), AX(60), fin(f, L(64), 45)) if f >= L(64) else AX(start) + 10
            thick = 34 if (nm == "Aman" and f >= L(73)) else 20
            c.rrect(AX(start), y + 120 - thick, max(xend, AX(start) + 10), y + 120, 6, TEAL if nm == "Rahul" else (200, 150, 70), INKM, 3, 0)
            T(c, f"Shuru: {start}", AX(start) + 70, y + 40, 34, CREAM, f, L(li))
    if L(62) <= f < L(63): T(c, "“Baad mein karunga…”", 1150, 640, 46, GOLD, f, L(62))
    if f >= L(65): T(c, "Daale ₹8.4 L", 1650, 420, 36, GREY, f, L(65))
    if f >= L(66) and f < L(74): T(c, "Daale ₹6 L", 1650, 760, 36, GREY, f, L(66))
    if f >= L(74): T(c, "Daale ₹12 L", 1650, 760, 36, GREY, f, L(74))
    if f >= L(69):
        r = count(f, L(69), L(69) + 30, 0, 1.10); T(c, f"₹{r:.2f} Cr", 1250, 300, 80, GOLD, f, L(69))
    if f >= L(70):
        v = 34 if f < L(75) else count(f, L(75), L(75) + 30, 34, 68)
        T(c, f"₹{v:.0f} L", 1250, 640, 80, GOLD if f < L(75) else (230, 160, 90), f, L(70))
    if L(72) <= f < L(75): T(c, "Double: ₹4,000 / mahina", 1250, 560, 44, CREAM, f, L(73))
    if f >= L(77):
        k = fin(f, L(77), 16); y0, y1 = 300, 860
        xx = AX(25) + (AX(35) - AX(25)) * k
        c.poly([(AX(25), y0), (xx, y0), (xx, y1), (AX(25), y1)], None, GOLD, 6, 0)
        if f >= L(78): T(c, "10 saal ka waqt", (AX(25) + AX(35)) / 2, 230, 50, GOLD, f, L(78))

def market_curve(t):
    """stylised market path: falls ~15% then flattens (illustration)"""
    return 1.0 - 0.15 * ease_io(clamp(t * 1.3)) + 0.02 * math.sin(t * 18)
def s_market(c, f):
    bg(c)
    section(c, f, L(81), "Market gire to?")
    x0, x1, y0, y1 = 360, 1600, 280, 760
    c.line([(x0, y1), (x1, y1)], (90, 110, 140), 4, 0); c.line([(x0, y0 - 20), (x0, y1)], (90, 110, 140), 4, 0)
    if f >= L(83):
        k = prog(f, L(83), L(85) + 20); n = max(2, int(80 * k))
        pts = []
        for i in range(n):
            t = i / 79; v = market_curve(t) if f >= L(84) else 1 + 0.04 * math.sin(t * 20)
            pts.append((x0 + (x1 - x0) * t, y0 + (1.05 - v) / 0.25 * (y1 - y0)))
        c.line(pts, RED if f >= L(84) else TEAL, 7, 0)
    if f >= L(84):
        T(c, "Sep 2024", x0 + 60, y1 + 50, 36, CREAM, f, L(84)); T(c, "Mar 2025", x1 - 60, y1 + 50, 36, CREAM, f, L(84) + 10)
    if f >= L(85): T(c, "Nifty 50: lagbhag −15%", 1250, 220, 56, RED, f, L(85))
    if f >= L(86):
        person(c, AMAN, 1750, 1000, 0.6, f, 4, expr="shock"); person(c, PRIYA, 200, 1000, 0.6, f, 5, expr="sad")
    if f >= L(87): T(c, "Lekin SIP ka chhupa fayda…", 960, 160, 54, GOLD, f, L(87))
    T(c, "(chart: sirf samjhaane ke liye)", 1450, 820, 26, GREY)

RCA = [(50, 20, 91), (40, 25, 92), (25, 40, 93), (40, 25, 95), (50, 20, 95)]
def s_rca(c, f):
    bg(c)
    section(c, f, L(88), "Rupee cost averaging")
    person(c, PRIYA, 200, 960, 0.75, f, 6, expr="smile" if f >= L(101) else "neutral")
    if f >= L(90): T(c, "₹1,000 / mahina", 200, 560, 40, GOLD, f, L(90))
    for i, (nav, units, li) in enumerate(RCA):
        f0 = L(li) + (12 if i == 4 else 0)
        if f < f0: continue
        x = 600 + i * 270
        k = pop(f, f0)
        T(c, f"Mahina {i + 1}", x, 230, 36, CREAM)
        c.rrect(x - 90, 270, x + 90, 340, 14, (250, 236, 196), INKM, 3, 0)
        mtext(c, f"₹{nav}", x, 305, 44, RED if nav < 50 else INKM, None, 0, par=0, shadow=False, scale=k)
        for b in range(units // 5):
            if f >= f0 + 4 + b * 2: c.rrect(x - 60, 740 - b * 52, x + 60, 800 - b * 52 + 44, 8, TEAL, INKM, 3, 0)
        T(c, f"{units} units", x, 820, 38, GOLD, f, f0 + 10)
    if f >= L(96):
        k = card(c, 560, 850, 1860, 910, f, L(96), (24, 44, 76), GOLD)
        txt = [("Daale ₹5,000", CREAM)]
        if f >= L(97): txt += [("  ·  130 units", CREAM)]
        if f >= L(99): txt += [("  ·  Value ₹6,500", GOLD)]
        if k > 0.5: mtext(c, "", 1210, 880, 38, CREAM, INKM, 3, par=0, runs=txt)
    if f >= L(103):
        k = card(c, 1180, 120, 1840, 200, f, L(103), (120, 40, 34), (250, 200, 180))
        if k > 0.5: mtext(c, "Har baar guarantee nahi", 1510, 160, 38, CREAM, None, 0, par=0)
    if f >= L(105):
        c.fill((10, 16, 30), 0.55 * fin(f, L(105), 12))
        T(c, "Girte market mein SIP band = mehngi galti", 960, 480, 64, RED, f, L(105))

def s_amfi(c, f):
    bg(c)
    section(c, f, L(106), "Woh ek galti")
    T(c, "October 2026 · AMFI data", 960, 170, 50, CREAM, f, L(107))
    base, hmax = 800, 480
    for i, (lab, v, col, li) in enumerate((("Nayi SIPs", 50.68, TEAL, 108), ("Band / poori", 59.12, RED, 109))):
        if f < L(li): continue
        x = 700 + i * 520; h = hmax * v / 60 * fin(f, L(li), 20)
        c.rrect(x - 120, base - h, x + 120, base, 12, col, INKM, 4, 0)
        T(c, f"~{v:.0f} lakh", x, base - h - 50, 56, CREAM, f, L(li) + 14)
        T(c, lab, x, base + 50, 42, CREAM)
    if f >= L(110): T(c, "Shuru < Ruki", 1500, 330, 56, GOLD, f, L(110))
    if f >= L(112):
        k = card(c, 560, 880, 1360, 960, f, L(112), (24, 44, 76), GOLD)
        if k > 0.5: mtext(c, "Girta market = saste units", 960, 920, 42, GOLD, None, 0, par=0)

def s_step(c, f):
    bg(c)
    section(c, f, L(113), "Bonus: Step-up SIP")
    if f < L(121):
        T(c, "Salary badhe → SIP bhi badhe", 960, 170, 54, CREAM, f, L(115))
        if f >= L(117):
            base = 820; n = int(clamp(prog(f, L(118), L(120) + 30)) * 30) + 1
            for y in range(n):
                v = 2000 * 1.1 ** y; h = 560 * v / 31730
                x = 260 + y * 47
                c.rrect(x, base - max(h, 4), x + 38, base, 4, GOLD if y < 3 else TEAL, INKM, 2, 0)
            if f >= L(119):
                for y, lab in enumerate(("₹2,000", "₹2,200", "₹2,420")):
                    T(c, lab, 280 + y * 47 + 60 * y, 760 - y * 60, 34, GOLD, f, L(119) + y * 12)
            if f >= L(118): T(c, "+10% har saal", 600, 320, 50, GOLD, f, L(118))
            if f >= L(120): T(c, "30 saal", 1640, 920, 40, CREAM, f, L(120))
        return
    base, hmax = 820, 500
    bars_ = [("Bina badhaye", 6161946, GREY, 123), ("Step-up", 15971553, GOLD, 122)]
    for i, (lab, v, col, li) in enumerate(bars_):
        if f < L(li): continue
        x = 760 + i * 440; h = hmax * v / 16e6 * fin(f, L(li), 20)
        c.rrect(x - 120, base - h, x + 120, base, 12, col, INKM, 4, 0)
        T(c, lakh(v), x, base - h - 50, 54, CREAM, f, L(li) + 14); T(c, lab, x, base + 50, 40, CREAM)
    T(c, "Daale lagbhag ₹39 L", 1200, 180, 44, CREAM, f, L(121))
    if f >= L(124): T(c, "2.5x se zyada!", 1600, 380, 64, GOLD, f, L(124))

CHECK = [("Emergency fund", "3-6 mahine ka kharcha", 127), ("Apna goal", "Ghar · padhai · retirement", 130), ("Aaraam wali amount", "Marathon, sprint nahi", 133), ("Fund ka risk samjho", "Return pakka nahi", 135)]
def s_check(c, f):
    bg(c)
    section(c, f, L(126), "Shuru karne se pehle")
    for i, (a, b, li) in enumerate(CHECK):
        y = 230 + i * 165
        k = card(c, 380, y - 65, 1540, y + 65, f, L(li), (24, 44, 76), GOLD)
        if k > 0.5:
            nxt = L(CHECK[i + 1][2]) if i < 3 else L(141)
            active = L(li) <= f < nxt
            c.ell(460, y, 40, 40, GOLD if active else (60, 80, 110), INKM, 3, 0); mtext(c, str(i + 1), 460, y + 2, 44, (20, 20, 30), None, 0, par=0, shadow=False)
            mtext(c, a, 820, y, 46, CREAM if active else GREY, None, 0, par=0)
            mtext(c, b, 1270, y, 34, GOLD if active else GREY, None, 0, par=0)
    if f >= L(137):
        k = fin(f, L(137), 12)
        c.line([(1600 + i * 18, 380 + 60 * math.sin(i * 0.9 + f * 0.05)) for i in range(16)], TEAL, 5, 0)

def s_three(c, f):
    bg(c)
    section(c, f, L(141), "Aaj ki 3 baatein")
    items = [("Jaldi shuru karo", "Chhoti amount bhi chalegi", 142), ("Lagaatar raho", "Market gire, tab bhi", 143), ("Lamba socho", "Compounding ko waqt chahiye", 144)]
    for i, (a, b, li) in enumerate(items):
        x = 380 + i * 580
        k = card(c, x - 250, 260, x + 250, 640, f, L(li), (24, 44, 76), GOLD)
        if k > 0.5:
            c.ell(x, 350, 50, 50, GOLD, INKM, 4, 0); mtext(c, str(i + 1), x, 352, 58, (20, 20, 30), None, 0, par=0, shadow=False)
            mtext(c, a, x, 470, 48, CREAM, None, 0, par=0); mtext(c, b, x, 550, 32, GOLD, None, 0, par=0)
    if f >= L(145): T(c, "SIP = jaadu nahi, aadat", 960, 780, 64, GOLD, f, L(146))

def s_outro(c, f):
    t = fin(f, L(150), 60)
    bg(c, mix(NAVY, (240, 150, 80), t * 0.6), mix(NAVY2, (120, 60, 50), t * 0.5))
    if f < L(150):
        k = card(c, 360, 380, 1560, 620, f, L(148), (24, 44, 76), GOLD)
        if k > 0.5:
            mtext(c, "Sirf samjhaane ke liye, salaah nahi", 960, 450, 50, CREAM, None, 0, par=0)
            mtext(c, "Invest se pehle apni zaroorat aur risk samjhein", 960, 540, 38, GOLD, None, 0, par=0)
        return
    r = 220 * t
    c.glow(960, 860, 520 * t + 10, (255, 200, 120), 0.8, 0)
    c.ell(960, 900, r, r, (255, 200, 110), None, 0, 0)
    c.rrect(-50, 900, W + 50, H + 60, 0, (30, 24, 40), None, 0, 0)
    if f >= L(151): T(c, "10 saal pehle", 960, 300, 56, (200, 200, 210), f, L(151))
    if f >= L(152): T(c, "AAJ", 960, 470, 180, GOLD, f, L(152))

SCENES = [(0, s_hook), (8, s_intro), (12, s_gullak), (16, s_sipdef), (20, s_pot), (27, s_pizza), (30, s_snow), (40, s_growth),
          (57, s_time), (59, s_race), (81, s_market), (88, s_rca), (106, s_amfi), (113, s_step), (126, s_check), (141, s_three), (148, s_outro)]
def scene_at(f):
    cur = SCENES[0]
    for li, fn in SCENES:
        if f >= L(li) - 3: cur = (li, fn)
    return cur

# ---------------------------------------------------------------- captions
def cap_chunks(i):
    """split a caption line into chunks of <= 6 words, timed by length"""
    words = CAPS[i].split(); n = len(words); k = max(1, math.ceil(n / 6)); per = math.ceil(n / k)
    chunks = [" ".join(words[j:j + per]) for j in range(0, n, per)]
    t0, t1 = LT[i]; tot = sum(len(ch) for ch in chunks); out = []; t = t0
    for ch in chunks:
        d = (t1 - t0) * len(ch) / tot; out.append((t, t + d, ch)); t += d
    return out
CHUNKS = [ch for i in range(len(CAPS)) for ch in cap_chunks(i)]
def runs_for(s):
    """numbers and ₹ amounts in gold"""
    out = []
    for w in s.split(" "):
        col = GOLD if any(ch.isdigit() for ch in w) or "₹" in w else IVORYM
        out.append((w + " ", col))
    return out
def caption(c, f):
    t = f / 30
    for a, b, s in CHUNKS:
        if a - 0.05 <= t < b + 0.12:
            mtext(c, "", W / 2, 955, 50, IVORYM, (10, 8, 6), 5, par=0, runs=runs_for(s))
            return

def frame(f):
    c = Canvas()
    li, fn = scene_at(f)
    fn(c, f)
    # 4-frame dip between scenes
    for l2, _ in SCENES[1:]:
        d = f - (L(l2) - 3)
        if 0 <= d < 6: c.fill((8, 14, 26), 0.5 * (1 - abs(d - 3) / 3))
    im = grade(c.final(), vign=0.22)
    c2 = Canvas(); c2.img = im.convert("RGBA").resize((W * SS, H * SS), Image.BILINEAR); c2.d = ImageDraw.Draw(c2.img, "RGBA")
    caption(c2, f)
    return c2.final()
