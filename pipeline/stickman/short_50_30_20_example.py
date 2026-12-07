"""Short: 50-30-20 rule. 9:16, 30 fps. New visual every 2-3 s, each element enters a different way, actions on spoken words."""
import json, math, wave
from PIL import Image, ImageDraw
from folk2d.draw import *
from folk2d.money import mtext, rupees, count, IVORYM, INKM
from stick import draw_stick, INK

NAVY, NAVY2 = (28, 52, 88), (12, 24, 44)
CREAM = (250, 244, 230); GOLD = (237, 185, 72); TEAL = (40, 160, 130); RED = (226, 86, 70); GREY = (150, 162, 182)
PINK = (200, 80, 130); BLUE = (70, 140, 210)
NEED, WANT, SAVE = (70, 140, 210), (200, 80, 130), (40, 160, 130)
CAPS = [l.rstrip("\n") for l in open("work/captions.txt", encoding="utf-8") if l.strip()]
LT = json.load(open("work/lines.json")); EV = json.load(open("work/events.json"))
_w = wave.open("work/vo.wav"); N = int(_w.getnframes() / _w.getframerate() * 30); _w.close()
def L(i): return int(round(LT[i][0] * 30))
def E(k): return int(round(EV[k] * 30))
def pop(f, f0, d=9): return back(prog(f, f0, f0 + d))
def fin(f, f0, d=12): return ease_out(prog(f, f0, f0 + d))

# ---- entrances: each returns (dx, dy, scale, alpha) for an element that appears at f0
def ent(kind, f, f0, d=12):
    t = prog(f, f0, f0 + d); e = ease_out(t)
    if t <= 0: return None
    if kind == "pop": return (0, 0, back(t), 1)
    if kind == "left": return (-700 * (1 - e), 0, 1, 1)
    if kind == "right": return (700 * (1 - e), 0, 1, 1)
    if kind == "drop": return (0, -900 * (1 - ease_in(1 - (1 - t) ** 0.5) if t < 1 else 0) * (1 - t), 1, 1)
    if kind == "up": return (0, 500 * (1 - e), 1, 1)
    if kind == "zoom": return (0, 0, 2.2 - 1.2 * e, e)
    if kind == "stamp": return (0, 0, 1 + 1.5 * (1 - e) ** 2, 1)
    return (0, 0, 1, 1)

def T(c, s, x, y, size, col=CREAM, f=None, f0=None, kind="pop", ol=(10, 16, 30), olw=6, runs=None):
    if f0 is None: mtext(c, s, x, y, size, col, ol, olw, par=0, runs=runs); return
    r = ent(kind, f, f0)
    if r: mtext(c, s, x + r[0], y + r[1], size, col, ol, olw, scale=r[2], alpha=r[3], par=0, runs=runs)
def box(c, x0, y0, x1, y1, fill, ol=INKM, rad=24, f=None, f0=None, kind="pop"):
    dx = dy = 0; k = 1
    if f0 is not None:
        r = ent(kind, f, f0)
        if not r: return False
        dx, dy, k = r[0], r[1], r[2]
    cx, cy = (x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy; hw, hh = (x1 - x0) / 2 * k, (y1 - y0) / 2 * k
    c.rrect(cx - hw, cy - hh, cx + hw, cy + hh, rad, fill, ol, 4, 0); return k > 0.6
def coin(c, x, y, r):
    if r < 2: return
    c.ell(x, y, r, r, (226, 170, 60), INKM, 3, 0); c.ell(x, y, r * 0.72, r * 0.72, GOLD, None, 0, 0)
    mtext(c, "₹", x, y + 1, r, (120, 80, 20), None, 0, par=0, shadow=False)
def note(c, x, y, s=1.0, a=0):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    c.poly([R(-60, -30), R(60, -30), R(60, 30), R(-60, 30)], (150, 200, 150), INKM, 3, 0)
    c.ell(*R(0, 0), 14 * s, 14 * s, (110, 170, 120), None, 0, 0)
def calendar(c, x, y, s, day, top=RED):
    c.rrect(x - 150 * s, y - 150 * s, x + 150 * s, y + 150 * s, 18 * s, CREAM, INKM, 4, 0)
    c.rrect(x - 150 * s, y - 150 * s, x + 150 * s, y - 70 * s, 18 * s, top, INKM, 4, 0)
    mtext(c, "Tareekh", x, y - 110 * s, 40 * s, CREAM, None, 0, par=0, shadow=False)
    mtext(c, str(day), x, y + 30 * s, 150 * s, INKM, None, 0, par=0, shadow=False)
def phone(c, x, y, s, bal, col=TEAL):
    c.rrect(x - 140 * s, y - 250 * s, x + 140 * s, y + 250 * s, 30 * s, (40, 40, 48), INKM, 4, 0)
    c.rrect(x - 122 * s, y - 226 * s, x + 122 * s, y + 226 * s, 16 * s, (236, 242, 248), None, 0, 0)
    mtext(c, "Balance", x, y - 120 * s, 40 * s, (90, 100, 110), None, 0, par=0, shadow=False)
    mtext(c, bal, x, y - 30 * s, 50 * s, col, None, 0, par=0, shadow=False)
def gullak(c, x, y, s):
    c.ell(x, y, 150 * s, 120 * s, (196, 104, 62), INKM, 5, 0)
    c.ell(x - 40 * s, y - 40 * s, 50 * s, 30 * s, (220, 140, 96), None, 0, 0)
    c.rrect(x - 60 * s, y - 135 * s, x + 60 * s, y - 105 * s, 10 * s, (170, 86, 50), INKM, 4, 0)
    c.rrect(x - 40 * s, y - 128 * s, x + 40 * s, y - 116 * s, 4 * s, (40, 20, 14), None, 0, 0)
def icon_house(c, x, y, s):
    c.rrect(x - 50 * s, y - 20 * s, x + 50 * s, y + 50 * s, 6, CREAM, INKM, 3, 0); c.poly([(x - 66 * s, y - 16 * s), (x + 66 * s, y - 16 * s), (x, y - 70 * s)], RED, INKM, 3, 0)
    c.rrect(x - 14 * s, y + 10 * s, x + 14 * s, y + 50 * s, 3, (120, 80, 50), None, 0, 0)
def icon_bag(c, x, y, s, col=(220, 190, 130)):
    c.poly([(x - 50 * s, y - 30 * s), (x + 50 * s, y - 30 * s), (x + 60 * s, y + 55 * s), (x - 60 * s, y + 55 * s)], col, INKM, 3, 0)
    c.arc(x, y - 30 * s, 26 * s, 28 * s, 180, 360, INKM, 4, 0)
def icon_bulb(c, x, y, s):
    c.ell(x, y - 10 * s, 42 * s, 42 * s, (255, 220, 110), INKM, 3, 0); c.rrect(x - 20 * s, y + 28 * s, x + 20 * s, y + 55 * s, 4, GREY, INKM, 3, 0)
def icon_popcorn(c, x, y, s):
    c.poly([(x - 45 * s, y - 20 * s), (x + 45 * s, y - 20 * s), (x + 32 * s, y + 55 * s), (x - 32 * s, y + 55 * s)], RED, INKM, 3, 0)
    for dx in (-30, 0, 30, -15, 15): c.ell(x + dx * s, y - 30 * s - (abs(dx) < 20) * 15 * s, 20 * s, 18 * s, CREAM, INKM, 2, 0)
def icon_plate(c, x, y, s):
    c.ell(x, y, 60 * s, 30 * s, CREAM, INKM, 3, 0); c.ell(x, y - 6 * s, 36 * s, 14 * s, (230, 150, 60), None, 0, 0)
def bg(c, f, tint=(0, 0, 0)):
    c.vgrad(mix(NAVY, tint, 0.25) if tint != (0, 0, 0) else NAVY, NAVY2)
    for i in range(14):
        x = (i * 137 + f * (0.7 + (i % 3) * 0.35)) % (W + 80) - 40
        y = 160 + (i * 211) % 1150 + 10 * math.sin(f * 0.05 + i)
        c.ell(x, y, 5 + (i % 3) * 2, 5 + (i % 3) * 2, (60, 90, 130), None, 0, 0)
    c.rrect(-20, 1270, W + 20, 1290, 0, (40, 66, 104), None, 0, 0)

# ---------------------------------------------------------------- shots (one per beat, 2-3 s each)
def sh_salary(c, f):                     # L0: calendar flips in, notes drop into the phone
    bg(c, f, GOLD)
    r = ent("drop", f, 2, 14)
    if r: calendar(c, 300, 430 + r[1], 0.8, 1, TEAL)
    draw_stick(c, 820, 1270, 1.3, "priya", "cheer" if f >= E("aayi") else "stand", "happy" if f >= E("aayi") else "smile", f, flip=True)
    if f >= E("aayi"):
        phone(c, 450, 960, 0.75, "₹40,000")
        for i in range(4):
            t = prog(f, E("aayi") + i * 4, E("aayi") + i * 4 + 14)
            if 0 < t < 1: note(c, 450 + 60 * math.sin(i), lerp(600, 900, ease_in(t)), 0.8, i * 0.4)
    T(c, "Salary aayi!", 540, 250, 76, GOLD, f, E("aayi"), "zoom")

def sh_empty(c, f):                      # L1: days race to 20, money flies out, ₹0 stamp
    bg(c, f, RED)
    d = 1 + int(19 * fin(f, L(1), max(6, E("khaali") - L(1))))
    calendar(c, 300, 430, 0.8, d, RED)
    gone = f >= E("khaali")
    phone(c, 760, 760, 0.75, "₹0" if gone else rupees(max(0, 40000 - 2000 * (d - 1))), RED if gone else TEAL)
    for i in range(5):
        t = ((f - L(1)) * 0.06 + i * 0.2) % 1
        if not gone: note(c, 760 + 260 * t * (1 if i % 2 else -1), 560 - 400 * t, 0.6, t * 3)
    draw_stick(c, 300, 1270, 1.2, "priya", "headhold" if gone else "stand", "shock" if gone else "worried", f)
    if gone:
        k = ent("stamp", f, E("khaali"), 10)
        if k: mtext(c, "KHAALI!", 760 + k[0], 1080, 90, RED, (10, 16, 30), 8, scale=k[2], par=0)

def sh_you(c, f):                        # L2: viewer sees themself: split screen, two people, same problem
    bg(c, f)
    k = fin(f, L(2), 10)
    c.line([(540, 300), (540, 300 + 950 * k)], GOLD, 6, 0)
    r = ent("left", f, L(2), 12)
    if r: draw_stick(c, 270 + r[0], 1270, 1.2, "priya", "shrug", "confused", f)
    r = ent("right", f, L(2) + 6, 12)
    if r: draw_stick(c, 810 + r[0], 1270, 1.2, "aman", "headhold", "confused", f, flip=True)
    T(c, "Aapke saath bhi?", 540, 300, 80, GOLD, f, L(2) + 10, "up")

def sh_intro(c, f):                      # L3: Rahul introduces, 50-30-20 draws on behind him with orbiting coins
    bg(c, f, BLUE)
    for i in range(10):
        a = f * 0.035 + i * 2 * math.pi / 10
        coin(c, 540 + 360 * math.cos(a), 820 + 160 * math.sin(a), 22)
    draw_stick(c, 540, 1270, 1.6, "rahul", "wave" if f < E("rule") else "pointup", "smile", f, talk=True)
    T(c, "Main Rahul", 540, 260, 60, CREAM, f, L(3), "left")
    if f >= E("rule"):
        for i, (s_, col) in enumerate((("50", NEED), ("30", WANT), ("20", SAVE))):
            r = ent("drop", f, E("rule") + i * 7, 14)
            if r: mtext(c, s_, 270 + i * 270, 450 + r[1], 150, col, (10, 16, 30), 10, par=0)

def sh_split(c, f):                      # L4: one salary bar splits into three
    bg(c, f)
    t = fin(f, L(4) + 12, 18)
    x0, x1, y = 90, 990, 560
    parts = [(0.5, NEED), (0.3, WANT), (0.2, SAVE)]
    cx = x0
    for i, (p, col) in enumerate(parts):
        w = (x1 - x0) * p; gap = 30 * t * i
        c.rrect(cx + gap, y - 110, cx + w + gap - 30 * t * (i < 2) * 0 , y + 110, 18, col if t > 0.05 else GOLD, INKM, 4, 0)
        cx += w
    T(c, "Salary", 540, 380, 70, CREAM, f, L(4), "zoom")
    if t > 0.6: T(c, "3 hisse", 540, 800, 80, GOLD, f, L(4) + 26, "stamp")
    draw_stick(c, 900, 1270, 1.0, "rahul", "point", "smile", f, flip=True, look=-1)

def bucket(c, f, f0, label, pct, col, icons, x=540):
    r = ent("up", f, f0, 12)
    if not r: return
    dy = r[1]
    c.rrect(x - 330, 360 + dy, x + 330, 560 + dy, 30, col, INKM, 5, 0)
    mtext(c, pct, x - 200, 460 + dy, 110, CREAM, (10, 16, 30), 8, par=0)
    mtext(c, label, x + 110, 460 + dy, 70, CREAM, (10, 16, 30), 6, par=0)
    for i, (fn, key) in enumerate(icons):
        if f >= E(key):
            k = pop(f, E(key))
            fn(c, x - 260 + i * 260 + 0, 820, 1.3 * k)
def sh_need(c, f):
    bg(c, f, NEED); bucket(c, f, L(5), "Zaroorat", "50%", NEED, [(icon_house, "kiraya"), (icon_bag, "ration"), (icon_bulb, "bills")])
    draw_stick(c, 880, 1270, 0.8, "rahul", "think", "neutral", f, flip=True)
def sh_want(c, f):
    bg(c, f, WANT); bucket(c, f, L(6), "Shauk", "30%", WANT, [(icon_popcorn, "movie"), (lambda c_, x, y, s: icon_bag(c_, x, y, s, (240, 160, 190)), "shopping"), (icon_plate, "khana")])
    draw_stick(c, 130, 1270, 0.8, "priya", "cheer", "happy", f)
def sh_save(c, f):
    bg(c, f, SAVE)
    bucket(c, f, L(7), "Bachat", "20%", SAVE, [])
    gullak(c, 540, 880, 1.2)
    if f >= E("pehle"):
        k = ent("stamp", f, E("pehle"), 10)
        if k: mtext(c, "SABSE PEHLE", 500 + k[0], 1120, 80, GOLD, (10, 16, 30), 8, scale=k[2], par=0)
    draw_stick(c, 900, 1270, 0.8, "rahul", "thumb", "happy", f, flip=True)

def sh_priya(c, f):                      # L8: Priya's salary counts up
    bg(c, f, PINK)
    draw_stick(c, 250, 1270, 1.4, "priya", "wave", "smile", f)
    v = count(f, E("40k") - 6, E("40k") + 12, 0, 40000)
    box(c, 420, 520, 1000, 760, CREAM, f=f, f0=L(8), kind="right")
    if f >= L(8) + 6: mtext(c, rupees(round(v, -2)), 710, 640, 96, INKM, None, 0, par=0, shadow=False)
    T(c, "Priya ki salary", 540, 300, 64, CREAM, f, L(8), "left")

def sh_donut(c, f):                      # L9: donut chart draws on, segment by segment
    bg(c, f)
    cx, cy, R = 540, 680, 300
    segs = [(0.5, NEED, "₹20,000", E("20k")), (0.3, WANT, "₹12,000", E("12k"))]
    a0 = -90
    for p, col, lab, f0 in segs:
        t = fin(f, f0, 14)
        if t > 0:
            a1 = a0 + 360 * p * t
            c.arc(cx, cy, R, R, a0, a1, col, 110, 0)
            if t > 0.9:
                lx = 330 if col == NEED else 750
                mtext(c, lab, lx, 1100, 60, col, (10, 16, 30), 6, par=0, scale=pop(f, f0 + 12))
        a0 += 360 * p
    c.arc(cx, cy, R, R, a0, 270, (60, 80, 110), 110, 0)
    mtext(c, "?", cx, cy, 120, GOLD, None, 0, par=0)
def sh_eight(c, f):                      # L10: ₹8,000 coin drops into the gullak
    bg(c, f, SAVE)
    gullak(c, 540, 900, 1.4)
    t = prog(f, E("8k"), E("8k") + 16)
    if t > 0: coin(c, 540, lerp(300, 760, ease_in(t)) if t < 1 else 760, 70 * (1 - 0.4 * (t >= 1)))
    T(c, "₹8,000", 540, 330 if t < 1 else 500, 110, GOLD, f, E("8k"), "zoom")
    T(c, "seedha bachat", 540, 1180, 60, CREAM, f, E("8k") + 10, "up")
def sh_year(c, f):                       # L11: 12 coins stack, counter to ₹96,000
    bg(c, f, GOLD)
    n = int(12 * fin(f, L(11), max(10, E("96k") - L(11))))
    for i in range(n):
        x = 160 + (i % 6) * 150; y = 1020 - (i // 6) * 170
        coin(c, x, y, 55); mtext(c, ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][i], x, y + 80, 28, CREAM, None, 0, par=0)
    v = count(f, E("96k") - 4, E("96k") + 14, 0, 96000)
    if f >= E("96k") - 4: mtext(c, rupees(round(v, -3)), 540, 420, 130, GOLD, (10, 16, 30), 10, par=0)
    T(c, "1 saal mein", 540, 260, 64, CREAM, f, L(11), "left")
def sh_dream(c, f):                      # L12: savings become an umbrella (emergency) and a dream cloud
    bg(c, f, TEAL)
    r = ent("left", f, L(12), 12)
    if r:
        x = 300 + r[0]
        c.arc(x, 640, 170, 150, 180, 360, TEAL, 18, 0)
        c.poly([(x - 170, 640)] + [(x + 170 * math.cos(math.radians(a)), 640 - 150 * math.sin(math.radians(a))) for a in range(180, -1, -10)], TEAL, INKM, 4, 0)
        c.line([(x, 640), (x, 860)], INKM, 8, 0); c.arc(x - 20, 860, 20, 20, 0, 180, INKM, 8, 0)
        for i in range(6):
            yy = ((f * 12 + i * 60) % 300) + 300; c.line([(x - 260 + i * 25, yy), (x - 270 + i * 25, yy + 30)], (140, 180, 230), 4, 0)
        mtext(c, "Emergency fund", x, 940, 50, CREAM, (10, 16, 30), 5, par=0)
    if f >= E("sapna"):
        k = pop(f, E("sapna"), 12)
        cx, cy = 780, 520
        for dx, dy, rr in ((-90, 10, 90), (0, -40, 110), (90, 10, 90), (0, 50, 100)): c.ell(cx + dx * k, cy + dy * k, rr * k, rr * 0.8 * k, CREAM, None, 0, 0)
        for i, rr in enumerate((24, 16)): c.ell(cx - 150 - i * 40, cy + 170 + i * 40, rr * k, rr * k, CREAM, None, 0, 0)
        if k > 0.8:
            icon_house(c, cx - 70, cy + 10, 1.0); mtext(c, "Sapna", cx + 70, cy + 10, 56, INKM, None, 0, par=0, shadow=False)
    draw_stick(c, 780, 1270, 1.2, "priya", "think" if f < E("sapna") else "cheer", "smile" if f < E("sapna") else "happy", f, flip=True)

def sh_metro(c, f):                      # L13: city skyline slides in, bars morph 50/30/20 -> 60/20/20
    bg(c, f, BLUE)
    r = ent("up", f, L(13), 14)
    if r:
        for i in range(8):
            h = 180 + (i * 97) % 220; x = 70 + i * 135
            c.rrect(x - 55, 1270 - h + r[1], x + 55, 1270 + r[1], 6, (50, 76, 116), INKM, 3, 0)
            for j in range(int(h // 60)): c.rrect(x - 30, 1270 - h + 25 + j * 60 + r[1], x + 30, 1270 - h + 45 + j * 60 + r[1], 3, (250, 220, 140), None, 0, 0)
    t = fin(f, E("602020"), 18)
    ps = [lerp(0.5, 0.6, t), lerp(0.3, 0.2, t), 0.2]; labels = ["50%", "30%", "20%"] if t < 0.5 else ["60%", "20%", "20%"]
    x = 90
    for p, col, lab in zip(ps, (NEED, WANT, SAVE), labels):
        w = 900 * p; c.rrect(x, 450, x + w - 10, 640, 16, col, INKM, 4, 0); mtext(c, lab, x + w / 2, 545, 60, CREAM, None, 0, par=0); x += w
    T(c, "Kiraya zyada?", 540, 300, 70, CREAM, f, L(13), "zoom")
def sh_rule(c, f):                       # L13: two cards flip: bachat pehle / kharcha baad
    bg(c, f, SAVE)
    for i, (txt, col, key) in enumerate((("1. Bachat", SAVE, "bachatpehle"), ("2. Kharcha", WANT, "kharcha"))):
        t = prog(f, E(key), E(key) + 10)
        if t <= 0: continue
        sx = abs(math.cos((1 - ease_out(t)) * math.pi / 2))
        y = 450 + i * 260
        c.rrect(540 - 380 * sx, y - 100, 540 + 380 * sx, y + 100, 24, col, INKM, 4, 0)
        if sx > 0.5: mtext(c, txt, 540, y, 80, CREAM, (10, 16, 30), 6, par=0)
    draw_stick(c, 540, 1270, 1.0, "rahul", "thumb", "smile", f)
def sh_end(c, f):                        # L14: confetti, Priya and Rahul happy
    bg(c, f, GOLD)
    for i in range(30):
        x = (i * 71 + 13) % W; y = ((f - L(15)) * (6 + i % 5) + i * 53) % 1300
        c.rrect(x, y, x + 14, y + 22, 3, [GOLD, TEAL, PINK, BLUE][i % 4], None, 0, 0)
    draw_stick(c, 330, 1270, 1.3, "priya", "cheer", "happy", f)
    draw_stick(c, 750, 1270, 1.3, "rahul", "cheer", "happy", f, flip=True)
    T(c, "Kal se shuru!", 540, 420, 100, GOLD, f, E("kal"), "stamp")
    T(c, "50-30-20", 540, 600, 90, CREAM, f, L(15), "drop")

SHOTS = [(0, sh_salary), (1, sh_empty), (2, sh_you), (3, sh_intro), (4, sh_split), (5, sh_need), (6, sh_want), (7, sh_save),
         (8, sh_priya), (9, sh_donut), (10, sh_eight), (11, sh_year), (12, sh_dream), (13, sh_metro), (14, sh_rule), (15, sh_end)]
def shot_at(f):
    cur = SHOTS[0][1]
    for li, fn in SHOTS:
        if f >= L(li) - 2: cur = fn
    return cur

def chunks(i):
    w = CAPS[i].split(); n = len(w); k = max(1, math.ceil(n / 4)); per = math.ceil(n / k)
    cs = [" ".join(w[j:j + per]) for j in range(0, n, per)]
    t0, t1 = LT[i]; tot = sum(len(x) for x in cs); out = []; t = t0
    for x in cs:
        d = (t1 - t0) * len(x) / tot; out.append((t, t + d, x)); t += d
    return out
CH = [x for i in range(len(CAPS)) for x in chunks(i)]
def runs_for(s): return [(w + " ", GOLD if (any(ch.isdigit() for ch in w) or "₹" in w) else IVORYM) for w in s.split(" ")]
def caption(c, f):
    t = f / 30; cur = None
    for a, b, s in CH:
        if a - 0.04 <= t < b + 0.1: cur = s; break
    if cur is None:
        last = [x for x in CH if x[1] <= t]
        if last and t - last[-1][1] < 0.6: cur = last[-1][2]
    if cur: mtext(c, "", 540, 1450, 62, IVORYM, (10, 8, 6), 6, par=0, runs=runs_for(cur))

def frame(f):
    c = Canvas(); shot_at(f)(c, f)
    # quick white flash on every cut so each change reads as new
    for li, _ in SHOTS[1:]:
        d = f - (L(li) - 2)
        if 0 <= d < 4: c.fill((255, 250, 235), 0.35 * (1 - d / 4))
    im = c.final()
    # slow push-in on every shot so the picture never stands still
    starts = [L(li) - 2 for li, _ in SHOTS] + [N]
    s0 = max(x for x in starts if x <= f) if f >= starts[0] else 0
    s1 = min(x for x in starts if x > f) if any(x > f for x in starts) else N
    z = 1 + 0.05 * ease_io(prog(f, s0, s1))
    cw, chh = W / z, H / z
    im = im.crop((int((W - cw) / 2), int((H - chh) / 2), int((W + cw) / 2), int((H + chh) / 2))).resize((W, H), Image.BICUBIC)
    im = grade(im, vign=0.18)
    c2 = Canvas(); c2.img = im.convert("RGBA").resize((W * SS, H * SS), Image.BILINEAR); c2.d = ImageDraw.Draw(c2.img, "RGBA")
    caption(c2, f)
    return c2.final()
