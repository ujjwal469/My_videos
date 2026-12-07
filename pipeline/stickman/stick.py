"""Stickman characters for Money Simply Told. Ivory lines, navy-filled round head, one brand colour per character.
draw_stick(c, x, y, s, who, pose=..., expr=..., f=frame, talk=bool, flip=bool, look=dx) -> dict(handL, handR, head)
Feet at (x, y); about 300*s tall. Poses are arm/leg angle sets; 'walk' animates with f."""
import math
from folk2d.draw import *

INK = (250, 244, 230); HEADFILL = (30, 52, 84)
CHARS = {
    "rahul": dict(col=(60, 150, 210), acc="cap"),
    "aman": dict(col=(237, 185, 72), acc="none"),
    "priya": dict(col=(200, 80, 130), acc="bun"),
    "dadaji": dict(col=(40, 150, 130), acc="specs"),
}
# arm pose: (upper-arm angle, forearm angle) in degrees from straight down, + = outward; legs: (hip angle, knee bend)
POSES = {
    "stand": dict(L=(20, 10), R=(20, 10)),
    "wave": dict(L=(20, 10), R=(150, 170)),
    "point": dict(L=(20, 10), R=(95, 95)),
    "pointup": dict(L=(20, 10), R=(150, 160)),
    "pointdown": dict(L=(20, 10), R=(50, 20)),
    "cheer": dict(L=(150, 165), R=(150, 165)),
    "shrug": dict(L=(70, 140), R=(70, 140)),
    "headhold": dict(L=(150, 200), R=(150, 200)),
    "think": dict(L=(20, 10), R=(60, 160)),
    "hold": dict(L=(40, 90), R=(40, 90)),
    "pay": dict(L=(20, 10), R=(80, 80)),
    "thumb": dict(L=(20, 10), R=(60, 150)),
}

def _arm(c, sh, side, a1, a2, s, w):
    r1, r2 = math.radians(a1), math.radians(a2)
    el = (sh[0] + side * math.sin(r1) * 58 * s, sh[1] + math.cos(r1) * 58 * s)
    hd = (el[0] + side * math.sin(r2) * 54 * s, el[1] + math.cos(r2) * 54 * s)
    c.line([sh, el, hd], INK, w, 0)
    c.ell(hd[0], hd[1], 7 * s, 7 * s, INK, None, 0, 0)
    return hd

def draw_stick(c, x, y, s, who, pose="stand", expr="smile", f=0, talk=False, flip=False, look=0.0, bob=True, walkf=None, scale_y=1.0):
    ch = CHARS[who]; col = ch["col"]; w = 7 * s
    side = -1 if flip else 1
    by = (math.sin(f * 0.12 + x * 0.01) * 2.5 * s) if bob else 0
    hipy = y - 95 * s; hip = (x, hipy + by)
    # legs
    if walkf is not None:
        a = walkf * 0.32
        for ph in (0, math.pi):
            th = 28 * math.sin(a + ph); kn = max(0, 30 * math.sin(a + ph + 1.4))
            k = (hip[0] + math.sin(math.radians(th)) * 50 * s, hip[1] + math.cos(math.radians(th)) * 50 * s)
            ft = (k[0] + math.sin(math.radians(th - kn)) * 48 * s, k[1] + math.cos(math.radians(th - kn)) * 48 * s)
            c.line([hip, k, ft], INK, w, 0)
        by += abs(math.sin(a)) * 4 * s
    else:
        for d in (-1, 1): c.line([hip, (x + d * 34 * s, y)], INK, w, 0)
    neck = (x, y - 205 * s + by)
    c.line([hip, neck], INK, w, 0)
    sh = (x, y - 190 * s + by)
    p = POSES[pose]
    hands = {}
    for nm, sd in (("L", -1), ("R", 1)):
        a1, a2 = p[nm]
        if pose == "wave" and nm == "R": a2 += 18 * math.sin(f * 0.45)
        hands[nm] = _arm(c, sh, sd * side, a1, a2, s, w)
    # collar = character colour
    c.line([(x - 16 * s, y - 196 * s + by), (x + 16 * s, y - 196 * s + by)], col, 11 * s, 0)
    # head
    hx, hy = x + look * 4 * s, y - 238 * s + by
    c.ell(hx, hy, 34 * s, 34 * s, HEADFILL, INK, w * 0.9, 0)
    blink = (f + int(x)) % 110 < 3
    ex = 11 * s; gx = look * 5 * s + side * 2 * s
    for d in (-1, 1):
        if blink: c.line([(hx + d * ex + gx - 5 * s, hy - 6 * s), (hx + d * ex + gx + 5 * s, hy - 6 * s)], INK, 3 * s, 0)
        else: c.ell(hx + d * ex + gx, hy - 6 * s, 4 * s, (7 if expr == "shock" else 5) * s, INK, None, 0, 0)
    if expr in ("angry", "worried"):
        for d in (-1, 1):
            t = 1 if expr == "angry" else -1
            c.line([(hx + d * ex - 6 * s, hy - 16 * s - d * t * 3 * s), (hx + d * ex + 6 * s, hy - 16 * s + d * t * 3 * s)], INK, 3 * s, 0)
    mo = (0.5 + 0.5 * math.sin(f * 0.9)) if talk else 0
    if talk and mo > 0.15: c.ell(hx + gx, hy + 13 * s, 8 * s, (3 + 6 * mo) * s, INK, None, 0, 0)
    elif expr == "smile": c.arc(hx + gx, hy + 4 * s, 14 * s, 10 * s, 20, 160, INK, 4 * s, 0)
    elif expr in ("sad", "worried"): c.arc(hx + gx, hy + 18 * s, 13 * s, 8 * s, 200, 340, INK, 4 * s, 0)
    elif expr == "shock": c.ell(hx + gx, hy + 14 * s, 7 * s, 9 * s, INK, None, 0, 0)
    elif expr == "confused":
        c.line([(hx + gx - 10 * s, hy + 14 * s), (hx + gx, hy + 10 * s), (hx + gx + 10 * s, hy + 15 * s)], INK, 4 * s, 0)
        c.line([(hx + ex - 6 * s, hy - 20 * s), (hx + ex + 6 * s, hy - 16 * s)], INK, 3 * s, 0)   # one raised brow
        q = 0.5 + 0.5 * math.sin(f * 0.25)                                                       # bobbing question mark
        c.arc(hx + 52 * s, hy - 62 * s - 4 * q * s, 12 * s, 12 * s, 180, 400, INK, 4 * s, 0)
        c.line([(hx + 54 * s, hy - 50 * s - 4 * q * s), (hx + 52 * s, hy - 40 * s - 4 * q * s)], INK, 4 * s, 0)
        c.ell(hx + 52 * s, hy - 30 * s - 4 * q * s, 3 * s, 3 * s, INK, None, 0, 0)
    elif expr == "happy":
        c.arc(hx + gx, hy + 2 * s, 17 * s, 14 * s, 0, 180, INK, 5 * s, 0)
        for d in (-1, 1): c.arc(hx + d * ex + gx, hy - 4 * s, 6 * s, 5 * s, 200, 340, INK, 3 * s, 0)
    else: c.line([(hx + gx - 10 * s, hy + 12 * s), (hx + gx + 10 * s, hy + 12 * s)], INK, 4 * s, 0)
    acc = ch["acc"]
    if acc == "cap":
        c.poly([(hx - 32 * s, hy - 18 * s), (hx + 30 * s, hy - 18 * s), (hx + 24 * s, hy - 46 * s), (hx - 26 * s, hy - 46 * s)], col, None, 0, 0)
        c.line([(hx + side * 20 * s, hy - 18 * s), (hx + side * 56 * s, hy - 16 * s)], col, 8 * s, 0)
    elif acc == "bun": c.ell(hx, hy - 40 * s, 16 * s, 13 * s, col, None, 0, 0)
    elif acc == "specs":
        for d in (-1, 1): c.arc(hx + d * ex + gx, hy - 6 * s, 10 * s, 9 * s, 0, 360, col, 3 * s, 0)
    return dict(handL=hands["L"], handR=hands["R"], head=(hx, hy))
