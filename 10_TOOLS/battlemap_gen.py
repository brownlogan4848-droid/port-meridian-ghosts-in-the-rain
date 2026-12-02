#!/usr/bin/env python3
"""Original Port Meridian battle maps, drawn entirely by code (no third-party art).

    python3 10_TOOLS/battlemap_gen.py OUT_DIR [--only ID ...] [--zip]

Every map is 20 x 30 squares at 50 px per square (1000 x 1500 px), 1 square = 1.5 m,
so a free 6 m move is 4 squares and a 10 m Sprint is about 7. Output is deterministic:
the same ID always produces the same image. A JSON + Markdown index is written next to
the images. Requires Pillow and numpy.
"""
from __future__ import annotations
import json, math, random, sys, zipfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CELL, COLS, ROWS = 50, 20, 30
W, H = CELL * COLS, CELL * ROWS
SQUARE_M = 1.5
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    try:
        return ImageFont.truetype(FONT_B if bold else FONT_R, size)
    except OSError:
        return ImageFont.load_default()


# ----------------------------------------------------------------------------- helpers
def noise(w, h, seed, layers=((4, .45), (16, .35), (70, .2))):
    g = np.random.default_rng(seed)
    acc = np.zeros((h, w), np.float32)
    for per1000, wt in layers:
        sw, sh = max(2, w * per1000 // 1000 + 2), max(2, h * per1000 // 1000 + 2)
        a = (g.random((sh, sw)) * 255).astype(np.uint8)
        acc += np.asarray(Image.fromarray(a).resize((w, h), Image.BICUBIC), np.float32) / 255 * wt
    acc /= sum(wt for _, wt in layers)
    return np.clip((acc - acc.min()) / max(1e-6, acc.max() - acc.min()), 0, 1)


def tex(w, h, c1, c2, seed, grain=10, layers=None):
    n = noise(w, h, seed, layers) if layers else noise(w, h, seed)
    c1, c2 = np.array(c1, np.float32), np.array(c2, np.float32)
    arr = c1 + (c2 - c1) * n[..., None]
    g = np.random.default_rng(seed + 7).normal(0, grain, (h, w, 1)).astype(np.float32)
    return Image.fromarray(np.clip(arr + g, 0, 255).astype(np.uint8))


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


def rot(pts, cx, cy, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]


NEON = {"pink": (255, 50, 170), "cyan": (40, 230, 255), "red": (255, 40, 50), "violet": (170, 80, 255),
        "amber": (255, 170, 40), "green": (60, 255, 140), "blue": (60, 120, 255), "white": (230, 240, 255)}
SIGN_WORDS = ["OPEN", "NOODLE", "24H", "BAR", "REPAIR", "HOTEL", "CLINIC", "RAMEN", "VOID", "PAWN", "LIVE", "KARAOKE",
              "CASH", "IMPLANTS", "SUSHI", "DRINK", "NO VACANCY", "LOUNGE", "ARCADE", "MERIDIAN"]


# ----------------------------------------------------------------------------- canvas
class Map:
    def __init__(self, seed, time="night", weather="rain", tint=(1, 1, 1)):
        self.seed, self.rng = seed, random.Random(seed)
        self.time, self.weather, self.tint = time, weather, tint
        self.img = Image.new("RGB", (W, H), (22, 22, 26))
        self.d = ImageDraw.Draw(self.img)
        self.glow = Image.new("RGB", (W, H), (0, 0, 0))
        self.g = ImageDraw.Draw(self.glow)
        self.light = Image.new("RGB", (W, H), (0, 0, 0))
        self.ld = ImageDraw.Draw(self.light)
        self.wet = Image.new("L", (W, H), 0)
        self.wd = ImageDraw.Draw(self.wet)
        self.k = 0

    def s(self):
        self.k += 1
        return self.seed * 1000 + self.k

    # areas -------------------------------------------------------------
    def area(self, box, c1, c2, layers=None, grain=10):
        x0, y0, x1, y1 = [int(v) for v in box]
        if x1 <= x0 or y1 <= y0:
            return
        self.img.paste(tex(x1 - x0, y1 - y0, c1, c2, self.s(), grain, layers), (x0, y0))

    def poly_area(self, pts, c1, c2, layers=None, grain=10):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        x0, y0, x1, y1 = int(max(0, min(xs))), int(max(0, min(ys))), int(min(W, max(xs)) + 1), int(min(H, max(ys)) + 1)
        if x1 <= x0 or y1 <= y0:
            return
        t = tex(x1 - x0, y1 - y0, c1, c2, self.s(), grain, layers)
        m = Image.new("L", (x1 - x0, y1 - y0), 0)
        ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in pts], fill=255)
        self.img.paste(t, (x0, y0), m)

    def shadow(self, pts, off=(10, 14), blur=8, strength=0.55):
        xs, ys = [p[0] + off[0] for p in pts], [p[1] + off[1] for p in pts]
        pad = blur * 3
        x0, y0 = int(max(0, min(xs) - pad)), int(max(0, min(ys) - pad))
        x1, y1 = int(min(W, max(xs) + pad)), int(min(H, max(ys) + pad))
        if x1 <= x0 or y1 <= y0:
            return
        m = Image.new("L", (x1 - x0, y1 - y0), 0)
        ImageDraw.Draw(m).polygon([(p[0] + off[0] - x0, p[1] + off[1] - y0) for p in pts], fill=int(255 * strength))
        m = m.filter(ImageFilter.GaussianBlur(blur))
        crop = self.img.crop((x0, y0, x1, y1))
        self.img.paste(Image.composite(Image.new("RGB", crop.size, (0, 0, 0)), crop, m), (x0, y0))

    def rshadow(self, box, h=1.0):
        x0, y0, x1, y1 = box
        self.shadow([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (int(8 * h), int(12 * h)), int(5 + 4 * h))

    # lights -------------------------------------------------------------
    def neon_line(self, pts, color, w=4):
        c = NEON.get(color, color) if isinstance(color, str) else color
        self.g.line(pts, fill=c, width=w + 4, joint="curve")
        self.d.line(pts, fill=mix(c, (255, 255, 255), .55), width=max(1, w - 1), joint="curve")

    def neon_rect(self, box, color, w=3):
        x0, y0, x1, y1 = box
        self.neon_line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], color, w)

    def pool(self, x, y, r, color, k=0.55):
        c = NEON.get(color, color) if isinstance(color, str) else color
        self.ld.ellipse([x - r, y - r, x + r, y + r], fill=shade(c, k))

    def lamp(self, x, y, color=(255, 210, 150), r=110):
        self.pool(x, y, r, color, .45)
        self.d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(40, 40, 46))
        self.g.ellipse([x - 9, y - 9, x + 9, y + 9], fill=color)
        self.d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 250, 235))

    def beacon(self, x, y, color="red"):
        c = NEON[color] if isinstance(color, str) else color
        self.d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=shade(c, .9))
        self.g.ellipse([x - 12, y - 12, x + 12, y + 12], fill=c)
        self.pool(x, y, 45, c, .5)

    def sign(self, x, y, text, color, horiz=True, size=18):
        c = NEON[color] if isinstance(color, str) else color
        f = font(size)
        tw = int(self.d.textlength(text, font=f))
        if horiz:
            box = (x, y, x + tw + 16, y + size + 12)
        else:
            box = (x, y, x + size + 12, y + (size + 2) * len(text) + 10)
        self.d.rectangle(box, fill=(18, 14, 22))
        self.neon_rect(box, c, 2)
        if horiz:
            self.g.text((x + 8, y + 5), text, font=f, fill=c)
            self.d.text((x + 8, y + 5), text, font=f, fill=mix(c, (255, 255, 255), .6))
        else:
            for i, ch in enumerate(text):
                self.g.text((x + 6, y + 5 + i * (size + 2)), ch, font=f, fill=c)
                self.d.text((x + 6, y + 5 + i * (size + 2)), ch, font=f, fill=mix(c, (255, 255, 255), .6))
        self.pool((box[0] + box[2]) / 2, (box[1] + box[3]) / 2, max(box[2] - box[0], box[3] - box[1]), c, .28)

    def puddle(self, x, y, rx, ry):
        pts = []
        for i in range(14):
            a = 2 * math.pi * i / 14
            rr = 1 + self.rng.uniform(-.3, .25)
            pts.append((x + rx * rr * math.cos(a), y + ry * rr * math.sin(a)))
        self.wd.polygon(pts, fill=255)

    # props --------------------------------------------------------------
    def building(self, box, c1=(60, 62, 70), c2=(36, 38, 44), h=2.0, details=True, rust=False, snow=False, edge=None):
        x0, y0, x1, y1 = box
        self.rshadow(box, h)
        if snow:
            c1, c2 = (215, 228, 235), (170, 190, 200)
        self.area(box, c1, c2)
        if rust:
            self._rust(box)
        e = edge or shade(c2, .55)
        self.d.rectangle(box, outline=e, width=5)
        self.d.rectangle((x0 + 7, y0 + 7, x1 - 7, y1 - 7), outline=shade(c1, 1.15), width=2)
        if details:
            r = self.rng
            for _ in range(int((x1 - x0) * (y1 - y0) / 9000) + 1):
                w, hh = r.randint(20, 46), r.randint(20, 40)
                if x1 - x0 < w + 30 or y1 - y0 < hh + 30:
                    break
                px, py = r.randint(int(x0) + 14, int(x1 - w - 14)), r.randint(int(y0) + 14, int(y1 - hh - 14))
                kind = r.random()
                if kind < .45:
                    self.hvac(px, py, w, hh, snow)
                elif kind < .7:
                    self.rshadow((px, py, px + w, py + hh), .4)
                    self.d.rectangle((px, py, px + w, py + hh), fill=shade(c2, .8), outline=shade(c2, .5), width=2)
                else:
                    cx, cy = px + w / 2, py + hh / 2
                    self.d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=shade(c2, .7), outline=shade(c1, 1.2), width=2)

    def _rust(self, box):
        x0, y0, x1, y1 = [int(v) for v in box]
        n = noise(x1 - x0, y1 - y0, self.s(), ((10, .6), (40, .4)))
        a = np.clip((n - .62) * 4, 0, 1)
        rust = tex(x1 - x0, y1 - y0, (150, 75, 30), (95, 45, 20), self.s())
        m = Image.fromarray((a * 220).astype(np.uint8))
        crop = self.img.crop((x0, y0, x1, y1))
        self.img.paste(Image.composite(rust, crop, m), (x0, y0))

    def hvac(self, x, y, w, h, snow=False):
        base = (200, 210, 215) if snow else (88, 92, 100)
        self.rshadow((x, y, x + w, y + h), .5)
        self.d.rectangle((x, y, x + w, y + h), fill=base, outline=(30, 32, 36), width=2)
        r = min(w, h) / 2 - 5
        cx, cy = x + w / 2, y + h / 2
        self.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(35, 37, 42), outline=(120, 125, 130), width=2)
        self.d.line((cx - r, cy, cx + r, cy), fill=(120, 125, 130), width=2)
        self.d.line((cx, cy - r, cx, cy + r), fill=(120, 125, 130), width=2)

    def crate(self, x, y, s=40, color=(150, 110, 60)):
        self.rshadow((x, y, x + s, y + s), .5)
        self.d.rectangle((x, y, x + s, y + s), fill=color, outline=shade(color, .5), width=3)
        self.d.line((x + 4, y + 4, x + s - 4, y + s - 4), fill=shade(color, .7), width=3)
        self.d.line((x + s - 4, y + 4, x + 4, y + s - 4), fill=shade(color, .7), width=3)

    def barrel(self, x, y, r=16, color=(60, 90, 140)):
        self.shadow([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], (6, 8), 5)
        self.d.ellipse((x - r, y - r, x + r, y + r), fill=color, outline=shade(color, .5), width=3)
        self.d.ellipse((x - r * .5, y - r * .5, x + r * .5, y + r * .5), outline=shade(color, 1.3), width=2)

    def container(self, box, color, vertical=None):
        x0, y0, x1, y1 = box
        v = (y1 - y0) > (x1 - x0) if vertical is None else vertical
        self.rshadow(box, 1.2)
        self.d.rectangle(box, fill=color, outline=shade(color, .45), width=3)
        if v:
            for yy in range(int(y0) + 8, int(y1) - 4, 9):
                self.d.line((x0 + 4, yy, x1 - 4, yy), fill=shade(color, .78), width=2)
        else:
            for xx in range(int(x0) + 8, int(x1) - 4, 9):
                self.d.line((xx, y0 + 4, xx, y1 - 4), fill=shade(color, .78), width=2)
        self.d.rectangle(box, outline=shade(color, .4), width=3)

    def car(self, cx, cy, ang, color=None, lights=True, wreck=False, length=92, width=44):
        r = self.rng
        color = color or r.choice([(40, 44, 54), (120, 20, 30), (210, 210, 215), (30, 60, 110), (25, 25, 28), (90, 90, 96)])
        L, Wd = length / 2, width / 2
        body = rot([(-L + 8, -Wd), (L - 10, -Wd), (L, -Wd + 8), (L, Wd - 8), (L - 10, Wd), (-L + 8, Wd), (-L, Wd - 6), (-L, -Wd + 6)], cx, cy, ang)
        self.shadow(body, (8, 11), 6, .6)
        self.d.polygon(body, fill=shade(color, .7 if wreck else 1), outline=(10, 10, 12))
        self.d.polygon(rot([(L * .1, -Wd + 6), (L * .55, -Wd + 8), (L * .55, Wd - 8), (L * .1, Wd - 6)], cx, cy, ang), fill=(25, 35, 48))
        self.d.polygon(rot([(-L * .75, -Wd + 7), (-L * .45, -Wd + 7), (-L * .45, Wd - 7), (-L * .75, Wd - 7)], cx, cy, ang), fill=(25, 35, 48))
        if wreck:
            for _ in range(5):
                px, py = rot([(r.uniform(-L, L), r.uniform(-Wd, Wd))], cx, cy, ang)[0]
                self.d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=(20, 18, 16))
            return
        if lights:
            for sgn in (-1, 1):
                hx, hy = rot([(L - 3, sgn * (Wd - 9))], cx, cy, ang)[0]
                tx, ty = rot([(-L + 3, sgn * (Wd - 9))], cx, cy, ang)[0]
                self.g.ellipse((hx - 6, hy - 6, hx + 6, hy + 6), fill=(255, 250, 220))
                self.g.ellipse((tx - 6, ty - 6, tx + 6, ty + 6), fill=(255, 30, 30))
            cone = rot([(L, -Wd + 4), (L + 170, -Wd - 50), (L + 170, Wd + 50), (L, Wd - 4)], cx, cy, ang)
            self.ld.polygon(cone, fill=(70, 66, 50))

    def tree_round(self, x, y, r, palette):
        self.shadow([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], (int(r * .4), int(r * .5)), int(r * .4), .5)
        rr = self.rng
        for i in range(9):
            a, d = rr.uniform(0, 6.28), rr.uniform(0, r * .55)
            px, py, pr = x + d * math.cos(a), y + d * math.sin(a), r * rr.uniform(.45, .7)
            self.d.ellipse((px - pr, py - pr, px + pr, py + pr), fill=shade(rr.choice(palette), rr.uniform(.75, 1.0)))
        for i in range(6):
            a, d = rr.uniform(0, 6.28), rr.uniform(0, r * .5)
            px, py, pr = x - r * .2 + d * math.cos(a), y - r * .2 + d * math.sin(a), r * .25
            self.d.ellipse((px - pr, py - pr, px + pr, py + pr), fill=shade(rr.choice(palette), 1.2))

    def pine(self, x, y, r, snow=False):
        self.shadow([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], (int(r * .5), int(r * .6)), int(r * .4), .5)
        for layer, k in ((1.0, .55), (.72, .75), (.45, .95)):
            pts = []
            n = 9
            for i in range(n * 2):
                a = math.pi * i / n + self.rng.uniform(-.1, .1)
                rr = r * layer * (1 if i % 2 == 0 else .55)
                pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
            col = shade((40, 75, 60), k)
            self.d.polygon(pts, fill=col)
            if snow:
                self.d.polygon([(x + (px - x) * .8 - 2, y + (py - y) * .8 - 2) for px, py in pts[::2]], outline=(225, 238, 245))
        if snow:
            self.d.ellipse((x - r * .18, y - r * .18, x + r * .18, y + r * .18), fill=(230, 240, 245))

    def stairs(self, box, vertical=True, color=(70, 72, 78)):
        x0, y0, x1, y1 = box
        self.d.rectangle(box, fill=color)
        if vertical:
            for yy in range(int(y0), int(y1), 10):
                self.d.line((x0, yy, x1, yy), fill=shade(color, .6), width=3)
        else:
            for xx in range(int(x0), int(x1), 10):
                self.d.line((xx, y0, xx, y1), fill=shade(color, .6), width=3)
        self.d.rectangle(box, outline=shade(color, .45), width=3)

    def grate(self, box, color=(55, 60, 66)):
        x0, y0, x1, y1 = box
        self.d.rectangle(box, fill=shade(color, .6))
        for xx in range(int(x0), int(x1), 8):
            self.d.line((xx, y0, xx, y1), fill=color, width=2)
        for yy in range(int(y0), int(y1), 8):
            self.d.line((x0, yy, x1, yy), fill=color, width=2)
        self.d.rectangle(box, outline=shade(color, .4), width=3)

    def railing(self, pts, color=(170, 175, 180)):
        self.d.line(pts, fill=(20, 20, 22), width=6)
        self.d.line(pts, fill=color, width=3)

    def water(self, box=None, c1=(10, 40, 55), c2=(20, 70, 85), pts=None, foam=False):
        if pts:
            self.poly_area(pts, c1, c2, ((3, .4), (12, .4), (40, .2)), 4)
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            box2 = (min(xs), min(ys), max(xs), max(ys))
        else:
            self.area(box, c1, c2, ((3, .4), (12, .4), (40, .2)), 4)
            box2 = box
        x0, y0, x1, y1 = [int(v) for v in box2]
        for _ in range(int((x1 - x0) * (y1 - y0) / 2500)):
            px, py = self.rng.randint(x0, max(x0, x1 - 1)), self.rng.randint(y0, max(y0, y1 - 1))
            if pts and not _inside((px, py), pts):
                continue
            l = self.rng.randint(8, 26)
            self.d.line((px, py, px + l, py), fill=shade(c2, 1.35), width=1)
        self.wd.rectangle((x0, y0, x1, y1), fill=140) if not pts else self.wd.polygon(pts, fill=140)

    def surf(self, pts, width=26):
        # white foam along an edge polyline
        for i in range(3):
            self.d.line([(x + self.rng.uniform(-3, 3), y + i * 7) for x, y in pts], fill=(200, 230, 235), width=max(2, width // (i + 3)))

    def label(self, title, sub):
        f1, f2 = font(22), font(14, False)
        tw = max(self.d.textlength(title, font=f1), self.d.textlength(sub, font=f2))
        x0, y0 = 16, H - 74
        box = (x0, y0, x0 + tw + 28, H - 14)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.rounded_rectangle(box, 6, fill=(8, 10, 14, 210), outline=(80, 220, 240, 230), width=2)
        od.text((x0 + 14, y0 + 8), title, font=f1, fill=(235, 245, 250, 255))
        od.text((x0 + 14, y0 + 36), sub, font=f2, fill=(150, 220, 235, 255))
        self.img = Image.alpha_composite(self.img.convert("RGBA"), ov).convert("RGB")

    # finish -------------------------------------------------------------
    def finish(self, title, sub, grid=True):
        amb = {"night": .42, "dusk": .7, "day": 1.0, "dark": .3}[self.time]
        base = np.asarray(self.img, np.float32) * amb * np.array(self.tint, np.float32)
        light = np.asarray(self.light.filter(ImageFilter.GaussianBlur(40)), np.float32)
        glow = self.glow
        g1 = np.asarray(glow.filter(ImageFilter.GaussianBlur(7)), np.float32)
        g2 = np.asarray(glow.filter(ImageFilter.GaussianBlur(26)), np.float32)
        lk = {"night": 1.0, "dark": 1.1, "dusk": .6, "day": .15}[self.time]
        out = base + light * lk * (np.asarray(self.img, np.float32) / 255 * 1.2 + .25) + g1 * .9 + g2 * .6
        wet = np.asarray(self.wet.filter(ImageFilter.GaussianBlur(3)), np.float32)[..., None] / 255
        if self.weather in ("rain", "storm") or wet.max() > 0:
            refl = np.asarray(glow.filter(ImageFilter.GaussianBlur(14)), np.float32) + light * .5
            k = .75 if self.weather in ("rain", "storm") else .3
            out = out * (1 - wet * .35) + refl * wet * k
        img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
        img = self._weather(img)
        if grid:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            for x in range(0, W + 1, CELL):
                od.line((x, 0, x, H), fill=(255, 255, 255, 34), width=1)
            for y in range(0, H + 1, CELL):
                od.line((0, y, W, y), fill=(255, 255, 255, 34), width=1)
            img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
        self.img = img
        self.d = ImageDraw.Draw(self.img)
        self.label(title, sub)
        return self.img

    def _weather(self, img):
        r = random.Random(self.seed + 99)
        if self.weather in ("rain", "storm"):
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            n = 1400 if self.weather == "rain" else 2600
            for _ in range(n):
                x, y, l = r.uniform(-100, W), r.uniform(-50, H), r.uniform(18, 46)
                od.line((x, y, x + l * .35, y + l), fill=(200, 220, 255, r.randint(35, 95)), width=1)
            for _ in range(260):
                x, y, s = r.uniform(0, W), r.uniform(0, H), r.uniform(2, 6)
                od.ellipse((x - s, y - s * .5, x + s, y + s * .5), outline=(210, 230, 255, 70))
            return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
        if self.weather == "snow":
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            for _ in range(900):
                x, y, s = r.uniform(0, W), r.uniform(0, H), r.choice([1.5, 2, 2.5, 3, 4, 5])
                od.ellipse((x - s, y - s, x + s, y + s), fill=(245, 250, 255, r.randint(120, 230)))
            soft = ov.filter(ImageFilter.GaussianBlur(1))
            return Image.alpha_composite(img.convert("RGBA"), soft).convert("RGB")
        if self.weather == "fog":
            f = Image.fromarray((noise(W, H, self.seed + 5, ((3, .6), (10, .4))) * 120).astype(np.uint8))
            return Image.composite(Image.new("RGB", (W, H), (150, 160, 170)), img, f)
        if self.weather == "smoke":
            f = Image.fromarray((np.clip(noise(W, H, self.seed + 5, ((4, .6), (14, .4))) - .45, 0, 1) * 300).astype(np.uint8))
            return Image.composite(Image.new("RGB", (W, H), (70, 66, 62)), img, f)
        return img


def _inside(p, poly):
    x, y = p
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


# ============================================================================= templates
ASPHALT = ((38, 40, 46), (24, 25, 30))
SIDEWALK = ((70, 72, 78), (50, 52, 58))
CONCRETE = ((92, 94, 98), (64, 66, 72))
ROOFS = [((70, 72, 80), (42, 44, 52)), ((86, 78, 70), (52, 46, 42)), ((60, 66, 74), (36, 40, 48)), ((92, 92, 96), (58, 58, 64))]


def city_blocks(m, rects, neon_sides=True, palette=("pink", "cyan", "violet", "red", "amber")):
    r = m.rng
    for b in rects:
        c1, c2 = r.choice(ROOFS)
        m.building(b, c1, c2, h=r.uniform(2, 3.5), rust=r.random() < .3)
        if neon_sides:
            x0, y0, x1, y1 = b
            col = r.choice(palette)
            side = r.choice(["l", "r", "t", "b"])
            if side == "l":
                m.neon_line([(x0 + 3, y0 + 20), (x0 + 3, y1 - 20)], col, 3)
            elif side == "r":
                m.neon_line([(x1 - 3, y0 + 20), (x1 - 3, y1 - 20)], col, 3)
            elif side == "t":
                m.neon_line([(x0 + 20, y0 + 3), (x1 - 20, y0 + 3)], col, 3)
            else:
                m.neon_line([(x0 + 20, y1 - 3), (x1 - 20, y1 - 3)], col, 3)


def street(m, variant="cross", words=None, stalls=False):
    r = m.rng
    words = words or SIGN_WORDS
    m.area((0, 0, W, H), *SIDEWALK)
    vx0, vx1 = 7 * CELL, 13 * CELL           # vertical road
    hy0, hy1 = 12 * CELL, 18 * CELL          # horizontal road
    roads = []
    if variant in ("cross", "straight", "skybridge", "underpass", "tee"):
        roads.append((vx0, 0, vx1, H))
    if variant in ("cross", "tee"):
        roads.append((0 if variant == "cross" else vx0, hy0, W, hy1))
    for rb in roads:
        m.area(rb, *ASPHALT)
    # sidewalks edges / curbs
    for rb in roads:
        x0, y0, x1, y1 = rb
        m.d.rectangle(rb, outline=(95, 97, 104), width=4)
    # lane markings
    for yy in range(0, H, 60):
        if not (hy0 - 20 < yy < hy1 + 20) or variant not in ("cross", "tee"):
            m.neon_line([(W / 2, yy + 8), (W / 2, yy + 32)], "cyan", 3) if variant in ("skybridge", "straight") else m.d.line((W / 2, yy + 8, W / 2, yy + 34), fill=(210, 190, 90), width=4)
    if variant in ("cross", "tee"):
        for xx in range(vx1 + 10, W, 60):
            m.d.line((xx, (hy0 + hy1) / 2, xx + 26, (hy0 + hy1) / 2), fill=(210, 190, 90), width=4)
        # crosswalks
        for i in range(6):
            m.d.rectangle((vx0 + 18 + i * 50, hy0 - 70, vx0 + 40 + i * 50, hy0 - 14), fill=(200, 190, 120))
            m.d.rectangle((vx0 + 18 + i * 50, hy1 + 14, vx0 + 40 + i * 50, hy1 + 70), fill=(200, 190, 120))
        for i in range(6):
            m.d.rectangle((vx1 + 14, hy0 + 18 + i * 50, vx1 + 70, hy0 + 40 + i * 50), fill=(200, 190, 120))
    else:
        for i in range(6):
            m.d.rectangle((vx0 + 18 + i * 50, 8 * CELL, vx0 + 40 + i * 50, 9 * CELL + 10), fill=(200, 190, 120))
    # building blocks
    blocks = []
    def add_blocks(x0, x1, y0, y1):
        y = y0
        while y < y1 - 80:
            h = r.randint(4, 7) * CELL
            yb = min(y1, y + h)
            blocks.append((x0, y, x1, yb - 10))
            y = yb + r.choice([0, CELL])
    inset = 2 * CELL
    if variant in ("cross", "tee"):
        add_blocks(0, vx0 - inset, 0, hy0 - inset)
        add_blocks(0, vx0 - inset, hy1 + inset, H) if variant == "cross" else add_blocks(0, vx0 - inset, hy0, H)
        add_blocks(vx1 + inset, W, 0, hy0 - inset)
        add_blocks(vx1 + inset, W, hy1 + inset, H)
    else:
        add_blocks(0, vx0 - inset, 0, H)
        add_blocks(vx1 + inset, W, 0, H)
    city_blocks(m, blocks)
    # storefront signs on sidewalk-facing edges
    for b in blocks:
        x0, y0, x1, y1 = b
        if r.random() < .8:
            w = r.choice(words)
            if x1 <= vx0:
                m.sign(x1 - 34, y0 + 20, w[:7], r.choice(list(NEON)), horiz=False, size=16)
            elif x0 >= vx1:
                m.sign(x0 + 4, y0 + 20, w[:7], r.choice(list(NEON)), horiz=False, size=16)
    # street furniture
    for y in range(80, H, 260):
        m.lamp(vx0 - 30, y, (255, 200, 140))
        m.lamp(vx1 + 30, y + 130, (200, 220, 255))
    for _ in range(r.randint(3, 6)):
        x = r.choice([vx0 + 75, vx1 - 75])
        y = r.randint(100, H - 140)
        if variant in ("cross", "tee") and hy0 - 120 < y < hy1 + 120:
            continue
        m.car(x, y, math.pi / 2 if x < W / 2 else -math.pi / 2)
    if variant in ("cross",):
        for _ in range(2):
            m.car(r.choice([3 * CELL, 17 * CELL]), hy0 + 75 + r.choice([0, 150]), r.choice([0, math.pi]))
    for _ in range(14):
        m.puddle(r.randint(vx0, vx1), r.randint(0, H), r.randint(20, 60), r.randint(10, 26))
    # sidewalk clutter
    for _ in range(r.randint(6, 10)):
        side = r.choice([(vx0 - 2 * CELL + 10, vx0 - 20), (vx1 + 20, vx1 + 2 * CELL - 50)])
        x, y = r.randint(int(side[0]), int(side[1])), r.randint(30, H - 120)
        k = r.random()
        if k < .35:
            m.crate(x, y, 32, (70, 80, 90))
        elif k < .6:
            m.d.rectangle((x, y, x + 34, y + 50), fill=(30, 30, 36), outline=(10, 10, 12), width=2)
            m.neon_rect((x + 6, y + 6, x + 28, y + 30), r.choice(["cyan", "pink", "green"]), 2)
        else:
            m.barrel(x + 15, y + 15, 14, (55, 70, 60))
    if stalls:
        for y in range(60, H - 200, 150):
            for x in (vx0 - 2 * CELL + 10, vx1 + 10):
                col = r.choice([(150, 40, 60), (40, 110, 140), (170, 120, 40)])
                m.rshadow((x, y, x + 80, y + 90), .6)
                for i in range(0, 80, 16):
                    m.d.rectangle((x + i, y, x + i + 8, y + 90), fill=col)
                    m.d.rectangle((x + i + 8, y, x + i + 16, y + 90), fill=(210, 205, 195))
                m.g.line((x, y + 95, x + 80, y + 95), fill=NEON["amber"], width=4)
    if variant == "skybridge":
        y0 = 15 * CELL
        m.shadow([(vx0 - 60, y0), (vx1 + 60, y0), (vx1 + 60, y0 + 90), (vx0 - 60, y0 + 90)], (30, 40), 18, .6)
        m.area((vx0 - 60, y0, vx1 + 60, y0 + 90), (120, 135, 140), (80, 95, 100))
        for xx in range(vx0 - 60, vx1 + 60, 10):
            m.d.line((xx, y0 + 8, xx, y0 + 82), fill=(150, 165, 170), width=2)
        m.railing([(vx0 - 60, y0 + 4), (vx1 + 60, y0 + 4)])
        m.railing([(vx0 - 60, y0 + 86), (vx1 + 60, y0 + 86)])
        m.neon_line([(vx0 - 60, y0 + 45), (vx1 + 60, y0 + 45)], "white", 2)
        m.stairs((vx0 - 2 * CELL + 6, y0 - 160, vx0 - 70, y0), True)
        m.stairs((vx1 + 70, y0 + 90, vx1 + 2 * CELL - 6, y0 + 250), True)
    if variant == "underpass":
        for y in range(120, H - 100, 250):
            for x in (vx0 + 20, vx1 - 60):
                m.rshadow((x, y, x + 40, y + 40), .3)
                m.d.rectangle((x, y, x + 40, y + 40), fill=(80, 82, 86), outline=(30, 30, 34), width=3)
        m.area((vx0 + 120, 0, vx1 - 120, H), (52, 46, 42), (30, 28, 26))
        for y in range(0, H, 24):
            m.d.line((vx0 + 130, y, vx1 - 130, y), fill=(70, 60, 50), width=6)
        m.d.line((vx0 + 160, 0, vx0 + 160, H), fill=(150, 150, 155), width=4)
        m.d.line((vx1 - 160, 0, vx1 - 160, H), fill=(150, 150, 155), width=4)
        for _ in range(26):
            m.puddle(r.randint(0, W), r.randint(0, H), r.randint(30, 80), r.randint(14, 30))
        m.tint = (.9, .95, 1.05)


def alley(m, pipes=False, words=None):
    r = m.rng
    m.area((0, 0, W, H), (46, 46, 50), (28, 28, 32))
    a0, a1 = 7 * CELL, 13 * CELL
    left = [(0, y, a0, y + r.randint(5, 8) * CELL) for y in range(0, H, 8 * CELL)]
    right = [(a1, y, W, y + r.randint(5, 8) * CELL) for y in range(-CELL * 2, H, 7 * CELL)]
    city_blocks(m, left + right)
    # side passage
    py = r.randint(10, 18) * CELL
    m.area((a1, py, W, py + 2 * CELL), (46, 46, 50), (28, 28, 32))
    for y in range(40, H, 170):
        x = r.choice([a0 + 10, a1 - 70])
        k = r.random()
        if k < .4:
            m.rshadow((x, y, x + 60, y + 90), .8)
            m.d.rectangle((x, y, x + 60, y + 90), fill=(40, 80, 60), outline=(15, 30, 22), width=4)
            m.d.line((x + 6, y + 45, x + 54, y + 45), fill=(25, 50, 38), width=3)
        elif k < .7:
            m.crate(x, y, 40)
            m.crate(x + 12, y + 44, 34, (120, 100, 70))
        else:
            m.barrel(x + 20, y + 20, 16, (90, 60, 40))
            m.barrel(x + 26, y + 60, 16, (60, 70, 90))
    for y in range(100, H, 300):
        m.stairs((a0 - 6, y, a0 + 60, y + 140), True, (60, 62, 66))
        m.stairs((a1 - 60, y + 150, a1 + 6, y + 290), True, (60, 62, 66))
    words = words or SIGN_WORDS
    for y in range(60, H, 240):
        m.sign(a0 - 36, y, r.choice(words)[:6], r.choice(list(NEON)), False, 15)
        m.sign(a1 + 4, y + 110, r.choice(words)[:6], r.choice(list(NEON)), False, 15)
    if pipes:
        for xx in (a0 + 18, a1 - 18):
            m.d.line((xx, 0, xx, H), fill=(20, 20, 22), width=22)
            m.d.line((xx, 0, xx, H), fill=(140, 90, 60), width=16)
            m.d.line((xx - 4, 0, xx - 4, H), fill=(190, 140, 100), width=3)
        for y in range(0, H, 140):
            m.d.line((a0, y, a1, y + 40), fill=(20, 20, 22), width=14)
            m.d.line((a0, y, a1, y + 40), fill=(110, 115, 120), width=9)
            m.pool(r.randint(a0, a1), y + 20, 50, (255, 120, 50), .4)
    for y in range(80, H, 220):
        m.lamp((a0 + a1) / 2 + r.randint(-80, 80), y, r.choice([(255, 190, 120), (170, 220, 255)]), 90)
    for _ in range(18):
        m.puddle(r.randint(a0, a1), r.randint(0, H), r.randint(20, 60), r.randint(10, 26))


def rooftop(m, pad=True, garden=False, skybridge=False, city_view=True):
    r = m.rng
    top = 6 * CELL if city_view else 0
    if city_view:
        m.area((0, 0, W, top), (14, 16, 24), (6, 6, 10))
        for _ in range(120):
            x, y = r.randint(0, W), r.randint(0, top - 20)
            w, h = r.randint(30, 110), r.randint(30, 120)
            m.d.rectangle((x, y, x + w, y + h), fill=(20, 22, 30), outline=(8, 8, 12))
            for _ in range(6):
                wx, wy = r.randint(x, x + w), r.randint(y, y + h)
                m.g.rectangle((wx, wy, wx + 3, wy + 3), fill=r.choice([(255, 220, 150), (150, 220, 255)]))
        for _ in range(6):
            x, y = r.randint(0, W - 160), r.randint(10, top - 60)
            m.d.rectangle((x, y, x + 150, y + 50), fill=(10, 12, 20))
            m.neon_rect((x, y, x + 150, y + 50), r.choice(["cyan", "pink", "violet", "blue"]), 3)
        m.d.rectangle((0, top - 70, W, top - 30), fill=(26, 28, 34))
        for x in range(10, W, 90):
            m.car(x, top - 50, 0, None, True, length=60, width=28)
    m.area((0, top, W, H), (78, 80, 86), (50, 52, 58))
    for x in range(0, W, CELL * 2):
        m.d.line((x, top, x, H), fill=(60, 62, 68), width=2)
    m.d.rectangle((6, top + 6, W - 6, H - 6), outline=(25, 26, 30), width=16)
    m.d.rectangle((14, top + 14, W - 14, H - 14), outline=(110, 112, 118), width=3)
    if pad:
        cx, cy, rad = W / 2, top + (H - top) * .58, 6.5 * CELL
        oct_ = [(cx + rad * math.cos(math.pi / 8 + i * math.pi / 4), cy + rad * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]
        m.shadow(oct_, (10, 14), 10)
        m.poly_area(oct_, (70, 72, 76), (48, 50, 54))
        m.d.polygon(oct_, outline=(25, 25, 28))
        for i in range(8):
            a = math.pi / 8 + i * math.pi / 4
            stripe = [(cx + (rad - 4) * math.cos(a - .04), cy + (rad - 4) * math.sin(a - .04)), (cx + (rad - 4) * math.cos(a + .04), cy + (rad - 4) * math.sin(a + .04))]
            m.d.line(stripe, fill=(220, 170, 30), width=10)
        R = rad * .55
        for k in range(4):
            m.d.arc((cx - R, cy - R, cx + R, cy + R), k * 90 + 15, k * 90 + 75, fill=(225, 175, 35), width=12)
        m.d.line((cx - R * .6, cy, cx + R * .6, cy), fill=(230, 230, 230), width=8)
        m.d.line((cx, cy - R * .6, cx, cy + R * .6), fill=(230, 230, 230), width=8)
        for i in range(8):
            a = i * math.pi / 4
            m.beacon(cx + (rad + 14) * math.cos(a), cy + (rad + 14) * math.sin(a), "red")
        # walkway from pad to stair house
        m.area((cx - 40, top + 40, cx + 40, cy - rad), (95, 97, 102), (70, 72, 78))
        for y in range(int(top + 50), int(cy - rad), 40):
            m.g.ellipse((cx - 44, y - 4, cx - 36, y + 4), fill=(255, 255, 255))
            m.g.ellipse((cx + 36, y - 4, cx + 44, y + 4), fill=(255, 255, 255))
        m.building((cx - 90, top + 30, cx + 90, top + 140), (60, 62, 68), (40, 42, 48), 1.5, False)
        m.stairs((cx - 40, top + 140, cx + 40, top + 190), True)
    for _ in range(r.randint(5, 9)):
        x = r.choice([r.randint(40, 200), r.randint(W - 260, W - 100)])
        y = r.randint(top + 60, H - 160)
        m.hvac(x, y, r.randint(60, 110), r.randint(60, 100))
    if garden:
        for x in range(60, W - 60, 140):
            for y in range(top + 80, H - 80, 220):
                if pad:
                    break
                m.rshadow((x, y, x + 100, y + 160), .5)
                m.d.rectangle((x, y, x + 100, y + 160), fill=(80, 60, 45), outline=(40, 30, 22), width=4)
                for py in range(y + 15, y + 150, 30):
                    for px in range(x + 15, x + 95, 28):
                        m.d.ellipse((px - 11, py - 11, px + 11, py + 11), fill=r.choice([(50, 120, 60), (70, 140, 70), (40, 100, 55)]))
                m.pool(x + 50, y + 80, 70, (200, 120, 255), .35)
        m.d.line((40, H / 2, W - 40, H / 2), fill=(70, 130, 160), width=10)
        for x in range(80, W - 80, 220):
            m.barrel(x, H / 2 + 50, 26, (60, 90, 120))
    if skybridge:
        y0 = top + 7 * CELL
        m.area((0, y0, W, y0 + 3 * CELL), (130, 150, 160), (90, 110, 120))
        for xx in range(0, W, 12):
            m.d.line((xx, y0 + 6, xx, y0 + 3 * CELL - 6), fill=(160, 180, 190), width=2)
        m.railing([(0, y0 + 4), (W, y0 + 4)])
        m.railing([(0, y0 + 3 * CELL - 4), (W, y0 + 3 * CELL - 4)])
        m.neon_line([(0, y0 + 75), (W, y0 + 75)], "cyan", 2)
        for x in (3 * CELL, 17 * CELL):
            m.d.rectangle((x - 30, y0 - 10, x + 30, y0 + 3 * CELL + 10), fill=(40, 42, 48), outline=(200, 60, 60), width=4)
    for x in (30, W - 30):
        for y in range(top + 40, H, 200):
            m.beacon(x, y, "red")


# ---------------------------------------------------------------- interiors (BSP rooms)
FLOORS = {
    "concrete": ((88, 90, 92), (60, 62, 64)), "tile": ((170, 178, 180), (130, 138, 142)), "metal": ((70, 76, 82), (46, 50, 56)),
    "wood": ((120, 84, 52), (84, 56, 34)), "carpet": ((80, 30, 40), (50, 18, 26)), "dark": ((40, 42, 48), (24, 25, 30)),
    "marble": ((200, 198, 192), (160, 158, 152)), "grime": ((78, 74, 64), (48, 44, 38)),
}


def bsp(box, rng, min_w=4 * CELL, min_h=4 * CELL, depth=0, splits=None, rooms=None):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    can_v, can_h = w >= 2 * min_w, h >= 2 * min_h
    if depth > 4 or not (can_v or can_h) or (depth > 1 and rng.random() < .25):
        rooms.append(box)
        return
    vert = can_v and (not can_h or (w > h if rng.random() < .8 else rng.random() < .5))
    if vert:
        s = x0 + rng.randint(min_w // CELL, (w - min_w) // CELL) * CELL
        splits.append(("v", s, y0, y1))
        bsp((x0, y0, s, y1), rng, min_w, min_h, depth + 1, splits, rooms)
        bsp((s, y0, x1, y1), rng, min_w, min_h, depth + 1, splits, rooms)
    else:
        s = y0 + rng.randint(min_h // CELL, (h - min_h) // CELL) * CELL
        splits.append(("h", s, x0, x1))
        bsp((x0, y0, x1, s), rng, min_w, min_h, depth + 1, splits, rooms)
        bsp((x0, s, x1, y1), rng, min_w, min_h, depth + 1, splits, rooms)


def interior(m, kind):
    r = m.rng
    floor = {"office": "carpet", "lobby": "marble", "clinic": "tile", "lab": "tile", "server": "metal", "club": "dark",
             "restaurant": "wood", "warehouse": "concrete", "factory": "grime", "precinct": "tile", "apartment": "wood",
             "chapel": "wood", "archive": "wood", "kitchen": "tile", "garage": "concrete", "theater": "carpet", "arcade": "dark",
             "court": "marble", "shelter": "concrete", "morgue": "tile", "school": "wood", "suites": "carpet",
             "substation": "metal", "tanks": "concrete"}[kind]
    m.area((0, 0, W, H), (8, 8, 10), (2, 2, 4))
    margin = CELL
    hall = (margin, margin, W - margin, H - margin)
    m.area(hall, *FLOORS[floor])
    if floor in ("tile", "marble", "metal"):
        step = CELL if floor != "metal" else CELL * 2
        for x in range(margin, W - margin, step):
            m.d.line((x, margin, x, H - margin), fill=shade(FLOORS[floor][1], .85), width=1)
        for y in range(margin, H - margin, step):
            m.d.line((margin, y, W - margin, y), fill=shade(FLOORS[floor][1], .85), width=1)
    open_plan = kind in ("warehouse", "factory", "club", "theater", "chapel", "arcade", "garage", "tanks", "substation", "court")
    splits, rooms = [], []
    if open_plan:
        # one big hall plus a strip of side rooms
        side = 5 * CELL
        if r.random() < .5:
            bsp((margin, margin, W - margin, margin + side), r, 3 * CELL, side, 3, splits, rooms)
            splits.append(("h", margin + side, margin, W - margin))
            main = (margin, margin + side, W - margin, H - margin)
        else:
            bsp((margin, H - margin - side, W - margin, H - margin), r, 3 * CELL, side, 3, splits, rooms)
            splits.append(("h", H - margin - side, margin, W - margin))
            main = (margin, margin, W - margin, H - margin - side)
    else:
        bsp(hall, r, 4 * CELL, 4 * CELL, 0, splits, rooms)
        main = None
    wall = (20, 21, 25)
    for t, s, a, b in splits:
        if t == "v":
            m.d.line((s, a, s, b), fill=wall, width=14)
            m.d.line((s - 6, a, s - 6, b), fill=(70, 72, 78), width=2)
        else:
            m.d.line((a, s, b, s), fill=wall, width=14)
            m.d.line((a, s - 6, b, s - 6), fill=(70, 72, 78), width=2)
    m.d.rectangle(hall, outline=wall, width=22)
    # doors in every split
    for t, s, a, b in splits:
        n = 2 if (b - a) > 10 * CELL else 1
        for _ in range(n):
            p = r.randint(int(a / CELL) + 1, int(b / CELL) - 2) * CELL
            fc = FLOORS[floor][0]
            if t == "v":
                m.d.rectangle((s - 9, p + 6, s + 9, p + CELL + 24), fill=shade(fc, .8))
                m.d.line((s, p + 6, s + 30, p + 26), fill=(150, 120, 80), width=4)
            else:
                m.d.rectangle((p + 6, s - 9, p + CELL + 24, s + 9), fill=shade(fc, .8))
                m.d.line((p + 6, s, p + 26, s + 30), fill=(150, 120, 80), width=4)
    # entrance + stairwell
    ex = r.randint(4, COLS - 6) * CELL
    m.d.rectangle((ex, H - margin - 12, ex + 2 * CELL, H - margin + 12), fill=FLOORS[floor][0])
    m.stairs((ex, H - margin + 6, ex + 2 * CELL, H - 6), True, (55, 56, 60))
    emerg = "red" if kind in ("warehouse", "factory", "server", "lab", "substation", "tanks", "garage") else None
    for room in rooms:
        furnish(m, room, kind, r)
    if main:
        furnish_hall(m, main, kind, r)
    # ceiling lights
    lc = {"club": None, "theater": None, "arcade": None}.get(kind, (255, 235, 200) if floor in ("wood", "carpet") else (200, 230, 255))
    for room in rooms + ([main] if main else []):
        x0, y0, x1, y1 = room
        if lc and r.random() < .8:
            m.pool((x0 + x1) / 2, (y0 + y1) / 2, min(x1 - x0, y1 - y0) * .6, lc, .28)
            m.g.rectangle(((x0 + x1) / 2 - 30, (y0 + y1) / 2 - 3, (x0 + x1) / 2 + 30, (y0 + y1) / 2 + 3), fill=lc)
    if emerg:
        for _ in range(4):
            m.beacon(r.choice([margin + 14, W - margin - 14]), r.randint(margin, H - margin), emerg)
    for x in (margin + 4, W - margin - 4):
        for y in range(margin + 80, H - margin, 300):
            m.neon_line([(x, y), (x, y + 60)], "cyan", 3)


def furnish(m, room, kind, r):
    x0, y0, x1, y1 = [v + 16 for v in room[:2]] + [v - 16 for v in room[2:]]
    w, h = x1 - x0, y1 - y0
    if w < 60 or h < 60:
        return
    role = kind
    if kind in ("office", "school", "court", "precinct", "lobby") and r.random() < .3:
        role = "office"
    if role in ("office", "school", "precinct"):
        for yy in range(int(y0) + 20, int(y1) - 60, 90):
            for xx in range(int(x0) + 10, int(x1) - 90, 120):
                m.rshadow((xx, yy, xx + 80, yy + 40), .3)
                m.d.rectangle((xx, yy, xx + 80, yy + 40), fill=(110, 90, 70) if role != "precinct" else (90, 95, 100), outline=(30, 25, 20), width=2)
                m.g.rectangle((xx + 25, yy + 6, xx + 55, yy + 14), fill=(80, 200, 255))
                m.d.ellipse((xx + 28, yy + 46, xx + 52, yy + 70), fill=(40, 40, 46))
        if role == "precinct" and r.random() < .5:
            for xx in range(int(x0), int(x1), 14):
                m.d.line((xx, y0, xx, y0 + h * .4), fill=(150, 155, 160), width=3)
    elif role in ("clinic", "morgue"):
        for yy in range(int(y0) + 10, int(y1) - 90, 110):
            for xx in range(int(x0) + 10, int(x1) - 60, 100):
                m.rshadow((xx, yy, xx + 50, yy + 90), .3)
                m.d.rectangle((xx, yy, xx + 50, yy + 90), fill=(225, 230, 232) if role == "clinic" else (150, 160, 168), outline=(60, 70, 80), width=2)
                m.d.rectangle((xx + 8, yy + 6, xx + 42, yy + 22), fill=(190, 200, 210))
                m.d.line((xx + 60, yy - 6, xx + 60, yy + 96), fill=(120, 170, 180), width=3)
                m.g.ellipse((xx + 55, yy + 2, xx + 65, yy + 12), fill=(60, 255, 140))
    elif role in ("lab",):
        m.rshadow((x0, y0 + 20, x1, y0 + 70), .3)
        m.d.rectangle((x0, y0 + 20, x1, y0 + 70), fill=(200, 205, 210), outline=(80, 85, 90), width=2)
        for xx in range(int(x0) + 30, int(x1) - 30, 70):
            m.g.ellipse((xx - 8, y0 + 37, xx + 8, y0 + 53), fill=r.choice([(60, 255, 200), (255, 80, 200), (80, 160, 255)]))
        if h > 200:
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 40
            for dx in (-60, 60):
                m.d.ellipse((cx + dx - 34, cy - 34, cx + dx + 34, cy + 34), fill=(30, 60, 70), outline=(150, 200, 210), width=4)
                m.g.ellipse((cx + dx - 26, cy - 26, cx + dx + 26, cy + 26), fill=(40, 200, 220))
    elif role in ("server", "archive"):
        for xx in range(int(x0) + 10, int(x1) - 30, 70):
            m.rshadow((xx, y0 + 10, xx + 30, y1 - 10), .8)
            m.d.rectangle((xx, y0 + 10, xx + 30, y1 - 10), fill=(30, 32, 38) if role == "server" else (90, 64, 40), outline=(10, 10, 12), width=2)
            if role == "server":
                for yy in range(int(y0) + 20, int(y1) - 20, 14):
                    m.g.point((xx + 8, yy), fill=r.choice([(60, 255, 140), (60, 200, 255), (255, 60, 60)]))
                    m.g.rectangle((xx + 6, yy, xx + 9, yy + 2), fill=r.choice([(60, 255, 140), (60, 200, 255)]))
            else:
                for yy in range(int(y0) + 16, int(y1) - 16, 10):
                    m.d.line((xx + 3, yy, xx + 27, yy), fill=r.choice([(150, 40, 40), (40, 80, 120), (170, 150, 90)]), width=4)
    elif role in ("apartment", "suites", "shelter"):
        m.rshadow((x0 + 10, y0 + 10, x0 + 90, y0 + 130), .4)
        m.d.rectangle((x0 + 10, y0 + 10, x0 + 90, y0 + 130), fill=(150, 150, 170) if role != "suites" else (140, 40, 70), outline=(40, 40, 50), width=2)
        m.d.rectangle((x0 + 18, y0 + 16, x0 + 82, y0 + 40), fill=(220, 220, 225))
        if w > 180:
            m.rshadow((x1 - 130, y1 - 60, x1 - 10, y1 - 10), .4)
            m.d.rounded_rectangle((x1 - 130, y1 - 60, x1 - 10, y1 - 10), 10, fill=(70, 80, 100), outline=(30, 30, 40), width=2)
        if role == "shelter":
            for xx in range(int(x0) + 110, int(x1) - 60, 70):
                m.d.rectangle((xx, y0 + 10, xx + 50, y0 + 100), fill=(90, 110, 90), outline=(40, 50, 40), width=2)
        if role == "suites":
            m.neon_rect((x0 + 2, y0 + 2, x1 - 2, y1 - 2), "pink", 2)
    elif role in ("kitchen", "restaurant"):
        for yy in range(int(y0) + 20, int(y1) - 60, 90):
            m.rshadow((x0 + 20, yy, x1 - 20, yy + 40), .3)
            m.d.rectangle((x0 + 20, yy, x1 - 20, yy + 40), fill=(130, 95, 60), outline=(50, 35, 20), width=2)
            for xx in range(int(x0) + 30, int(x1) - 30, 34):
                m.d.ellipse((xx, yy - 18, xx + 16, yy - 4), fill=(60, 60, 66))
                m.d.ellipse((xx, yy + 44, xx + 16, yy + 58), fill=(60, 60, 66))
    elif role == "lobby":
        for xx in range(int(x0) + 20, int(x1) - 60, 80):
            m.d.rectangle((xx, y0 + 10, xx + 60, y0 + 70), fill=(15, 15, 18), outline=(170, 150, 90), width=4)
            m.d.line((xx + 30, y0 + 10, xx + 30, y0 + 70), fill=(170, 150, 90), width=2)
        for xx in range(int(x0) + 20, int(x1) - 40, 50):
            m.d.line((xx, y1 - 100, xx, y1 - 20), fill=(190, 170, 110), width=3)
        m.tree_round((x0 + x1) / 2, (y0 + y1) / 2 + 20, 30, [(50, 110, 60), (70, 130, 70)])
    else:
        for _ in range(int(w * h / 14000) + 1):
            m.crate(r.randint(int(x0), int(x1) - 40), r.randint(int(y0), int(y1) - 40), r.choice([32, 40, 48]))


def furnish_hall(m, box, kind, r):
    x0, y0, x1, y1 = [v + 24 for v in box[:2]] + [v - 24 for v in box[2:]]
    if kind == "warehouse":
        for xx in range(int(x0) + 20, int(x1) - 60, 150):
            m.rshadow((xx, y0 + 40, xx + 50, y1 - 120), 1.3)
            m.d.rectangle((xx, y0 + 40, xx + 50, y1 - 120), fill=(50, 60, 90), outline=(15, 18, 28), width=3)
            for yy in range(int(y0) + 50, int(y1) - 130, 50):
                m.crate(xx + 6, yy, 38, r.choice([(150, 110, 60), (120, 100, 70), (90, 110, 120)]))
        m.d.rectangle((x0, y1 - 80, x1, y1), fill=(200, 170, 30))
        for xx in range(int(x0), int(x1), 40):
            m.d.polygon([(xx, y1 - 80), (xx + 20, y1 - 80), (xx, y1 - 60)], fill=(20, 20, 20))
        m.car(x0 + 160, y1 - 160, 0, (220, 170, 30), False, length=70, width=40)
    elif kind in ("factory", "substation", "tanks"):
        if kind == "tanks":
            for yy in range(int(y0) + 80, int(y1) - 80, 220):
                for xx in range(int(x0) + 90, int(x1) - 80, 220):
                    m.shadow([(xx - 80, yy - 80), (xx + 80, yy - 80), (xx + 80, yy + 80), (xx - 80, yy + 80)], (12, 16), 12)
                    m.d.ellipse((xx - 80, yy - 80, xx + 80, yy + 80), fill=(120, 130, 135), outline=(40, 45, 50), width=5)
                    m.d.ellipse((xx - 55, yy - 55, xx + 55, yy + 55), fill=(30, 90, 110), outline=(160, 170, 175), width=3)
                    m.g.ellipse((xx - 45, yy - 45, xx + 45, yy + 45), fill=(0, 60, 80))
            return
        if kind == "substation":
            for yy in range(int(y0) + 30, int(y1) - 120, 170):
                for xx in range(int(x0) + 20, int(x1) - 120, 180):
                    m.rshadow((xx, yy, xx + 120, yy + 120), 1.2)
                    m.d.rectangle((xx, yy, xx + 120, yy + 120), fill=(70, 80, 70), outline=(20, 25, 20), width=4)
                    for k in range(5):
                        m.d.line((xx + 10, yy + 20 + k * 20, xx + 110, yy + 20 + k * 20), fill=(110, 125, 110), width=6)
                    m.beacon(xx + 110, yy + 10, "amber")
            m.neon_line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], (255, 220, 60), 3)
            return
        # conveyors
        for yy in (y0 + 80, y1 - 160):
            m.rshadow((x0 + 20, yy, x1 - 20, yy + 60), .6)
            m.d.rectangle((x0 + 20, yy, x1 - 20, yy + 60), fill=(50, 52, 56), outline=(20, 20, 22), width=3)
            for xx in range(int(x0) + 26, int(x1) - 26, 14):
                m.d.line((xx, yy + 4, xx, yy + 56), fill=(90, 92, 96), width=3)
            for xx in range(int(x0) + 60, int(x1) - 60, 120):
                m.crate(xx, yy + 10, 40, (110, 90, 70))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        m.shadow([(cx - 120, cy - 90), (cx + 120, cy - 90), (cx + 120, cy + 90), (cx - 120, cy + 90)], (14, 18), 14)
        m.d.rounded_rectangle((cx - 120, cy - 90, cx + 120, cy + 90), 20, fill=(70, 50, 40), outline=(25, 15, 10), width=6)
        m.d.ellipse((cx - 60, cy - 60, cx + 60, cy + 60), fill=(255, 120, 30))
        m.g.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(255, 110, 20))
        m.pool(cx, cy, 300, (255, 100, 20), .7)
        for xx in (x0 + 60, x1 - 60):
            m.d.line((xx, y0, xx, y1), fill=(200, 170, 40), width=6)
    elif kind in ("club", "arcade"):
        if kind == "club":
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            for i in range(-4, 4):
                for j in range(-4, 4):
                    col = r.choice(["pink", "cyan", "violet", "blue"])
                    bx, by = cx + i * 40, cy + j * 40
                    m.d.rectangle((bx, by, bx + 38, by + 38), fill=shade(NEON[col], .45))
                    m.g.rectangle((bx + 6, by + 6, bx + 32, by + 32), fill=shade(NEON[col], .7))
            m.rshadow((x0, y0, x1, y0 + 60), .5)
            m.d.rectangle((x0 + 60, y0, x1 - 60, y0 + 60), fill=(30, 20, 40), outline=(10, 5, 15), width=3)
            m.neon_line([(x0 + 60, y0 + 62), (x1 - 60, y0 + 62)], "violet", 4)
            for yy in range(int(y0) + 120, int(y1) - 90, 140):
                for xx in (x0 + 10, x1 - 110):
                    m.d.rounded_rectangle((xx, yy, xx + 100, yy + 90), 30, fill=(110, 20, 50), outline=(40, 5, 20), width=4)
                    m.d.ellipse((xx + 30, yy + 25, xx + 70, yy + 65), fill=(40, 40, 50))
            m.d.rectangle((cx - 140, y1 - 90, cx + 140, y1), fill=(20, 20, 26), outline=(255, 50, 170), width=3)
            m.neon_line([(cx - 140, y1 - 92), (cx + 140, y1 - 92)], "pink", 4)
        else:
            for yy in range(int(y0) + 30, int(y1) - 60, 110):
                for xx in range(int(x0) + 20, int(x1) - 50, 70):
                    m.rshadow((xx, yy, xx + 46, yy + 56), .6)
                    m.d.rectangle((xx, yy, xx + 46, yy + 56), fill=(25, 25, 32), outline=(5, 5, 8), width=2)
                    m.g.rectangle((xx + 6, yy + 6, xx + 40, yy + 26), fill=NEON[r.choice(list(NEON))])
    elif kind in ("theater", "chapel", "court"):
        stage_h = 160
        m.rshadow((x0, y0, x1, y0 + stage_h), .8)
        m.area((x0, y0, x1, y0 + stage_h), (110, 70, 45) if kind != "court" else (130, 100, 70), (80, 50, 30))
        m.d.rectangle((x0, y0, x1, y0 + stage_h), outline=(30, 20, 10), width=4)
        if kind == "theater":
            m.d.rectangle((x0, y0, x0 + 40, y0 + stage_h), fill=(130, 20, 30))
            m.d.rectangle((x1 - 40, y0, x1, y0 + stage_h), fill=(130, 20, 30))
            m.pool((x0 + x1) / 2, y0 + stage_h / 2, 200, (255, 220, 160), .8)
        elif kind == "chapel":
            m.d.rectangle(((x0 + x1) / 2 - 60, y0 + 40, (x0 + x1) / 2 + 60, y0 + 90), fill=(200, 190, 170))
            for dx in (-80, 80):
                m.g.ellipse(((x0 + x1) / 2 + dx - 8, y0 + 50, (x0 + x1) / 2 + dx + 8, y0 + 66), fill=(255, 200, 120))
        else:
            m.d.rectangle(((x0 + x1) / 2 - 120, y0 + 30, (x0 + x1) / 2 + 120, y0 + 100), fill=(90, 60, 35), outline=(40, 25, 15), width=4)
        aisle = (x0 + x1) / 2
        for yy in range(int(y0) + stage_h + 50, int(y1) - 40, 60):
            for a, b in ((x0 + 20, aisle - 50), (aisle + 50, x1 - 20)):
                m.d.rectangle((a, yy, b, yy + 22), fill=(90, 60, 40) if kind != "theater" else (120, 25, 35), outline=(30, 20, 12), width=2)
        if kind == "court":
            m.d.line((x0, y0 + stage_h + 30, x1, y0 + stage_h + 30), fill=(150, 120, 80), width=6)
    elif kind == "garage":
        for xx in range(int(x0) + 30, int(x1) - 100, 170):
            m.d.rectangle((xx - 10, y0 + 30, xx + 120, y0 + 220), outline=(220, 180, 40), width=4)
            m.car(xx + 55, y0 + 125, math.pi / 2, None, r.random() < .5)
            m.d.rectangle((xx - 10, y1 - 200, xx + 120, y1 - 20), outline=(220, 180, 40), width=4)
            m.d.rectangle((xx + 25, y1 - 170, xx + 85, y1 - 50), fill=(20, 20, 22), outline=(80, 80, 85), width=3)
        for xx in range(int(x0) + 20, int(x1) - 20, 60):
            m.g.rectangle((xx, (y0 + y1) / 2 - 3, xx + 30, (y0 + y1) / 2 + 3), fill=(60, 220, 255))


# ---------------------------------------------------------------- outdoor templates
def docks(m, variant="berth"):
    r = m.rng
    quay = 13 * CELL if variant != "drydock" else 9 * CELL
    m.area((0, 0, W, quay), *CONCRETE)
    m.water((0, quay, W, H))
    m.d.rectangle((0, quay - 14, W, quay + 4), fill=(50, 50, 54))
    for x in range(30, W, 120):
        m.d.ellipse((x - 9, quay - 30, x + 9, quay - 12), fill=(30, 30, 34), outline=(140, 140, 140), width=2)
    # crane rails
    for yy in (quay - 80, quay - 9 * CELL):
        m.d.line((0, yy, W, yy), fill=(140, 140, 150), width=4)
    if variant in ("berth", "crane", "funeral", "ferry", "jetty"):
        if variant in ("berth", "crane"):
            hull = [(2 * CELL, quay + 60), (17 * CELL, quay + 60), (19 * CELL + 20, quay + 3.5 * CELL), (17 * CELL, quay + 6 * CELL), (2 * CELL, quay + 6 * CELL)]
            m.shadow(hull, (16, 22), 16)
            m.poly_area(hull, (70, 40, 40), (40, 20, 22))
            m.d.polygon(hull, outline=(15, 10, 10))
            for i, xx in enumerate(range(3 * CELL, 15 * CELL, 2 * CELL)):
                m.container((xx, quay + 90, xx + 90, quay + 5.5 * CELL), r.choice([(160, 60, 40), (40, 90, 140), (60, 120, 70), (190, 150, 40)]))
            m.building((15 * CELL + 20, quay + 80, 17 * CELL, quay + 5 * CELL + 30), (200, 200, 205), (150, 150, 160), 2.5, False)
            m.g.rectangle((15 * CELL + 30, quay + 90, 17 * CELL - 10, quay + 100), fill=(255, 240, 200))
        else:
            for i, xx in enumerate(range(CELL, W - 3 * CELL, 5 * CELL)):
                m.area((xx + 2 * CELL, quay, xx + 3 * CELL, H - 3 * CELL), (110, 90, 70), (80, 62, 46))
                for yy in range(int(quay), H - 3 * CELL, 18):
                    m.d.line((xx + 2 * CELL, yy, xx + 3 * CELL, yy), fill=(60, 45, 32), width=3)
                boat = [(xx + 20, quay + 3 * CELL), (xx + 85, quay + 2 * CELL), (xx + 2 * CELL - 10, quay + 3 * CELL), (xx + 2 * CELL - 10, quay + 9 * CELL), (xx + 20, quay + 9 * CELL)]
                m.shadow(boat, (10, 14), 10)
                m.poly_area(boat, (210, 210, 215) if variant != "funeral" else (30, 30, 34), (170, 170, 178) if variant != "funeral" else (16, 16, 18))
                m.d.polygon(boat, outline=(20, 20, 24))
                m.d.rectangle((xx + 30, quay + 4 * CELL, xx + 2 * CELL - 20, quay + 6 * CELL), fill=(60, 80, 100) if variant != "funeral" else (140, 120, 80))
                if variant == "funeral":
                    for k in range(3):
                        m.g.ellipse((xx + 45, quay + 6.5 * CELL + k * 30, xx + 55, quay + 6.5 * CELL + k * 30 + 10), fill=(255, 190, 90))
                if variant == "ferry":
                    break
    if variant == "drydock":
        bx0, by0, bx1, by1 = 3 * CELL, quay + 2 * CELL, 17 * CELL, H - 2 * CELL
        m.area((0, quay, W, H), *CONCRETE)
        m.area((bx0, by0, bx1, by1), (40, 44, 48), (24, 26, 30))
        m.d.rectangle((bx0, by0, bx1, by1), outline=(20, 20, 22), width=10)
        for yy in range(int(by0) + 60, int(by1) - 40, 120):
            m.d.rectangle((bx0 + 20, yy, bx1 - 20, yy + 30), fill=(200, 160, 40))
        hull = [(7 * CELL, by0 + 60), (13 * CELL, by0 + 60), (14 * CELL, by0 + 6 * CELL), (10 * CELL, by1 - 30), (6 * CELL, by0 + 6 * CELL)]
        m.shadow(hull, (14, 18), 14)
        m.poly_area(hull, (120, 70, 40), (70, 40, 24))
        m.d.polygon(hull, outline=(20, 12, 8))
        for k in range(6):
            sx, sy = r.randint(7 * CELL, 13 * CELL), r.randint(int(by0) + 80, int(by1) - 200)
            m.g.ellipse((sx - 6, sy - 6, sx + 6, sy + 6), fill=(255, 200, 120))
            m.pool(sx, sy, 60, (255, 160, 60), .6)
        m.water((bx0 + 20, by1 - 120, bx1 - 20, by1 - 20))
    if variant in ("berth", "crane", "drydock"):
        gx = r.randint(3, 12) * CELL
        gy0, gy1 = quay - 9 * CELL - 20, quay + (5 * CELL if variant != "drydock" else 3 * CELL)
        col = (60, 150, 80) if variant == "crane" else (220, 170, 40)
        m.shadow([(gx, gy0), (gx + 4 * CELL, gy0), (gx + 4 * CELL, gy1), (gx, gy1)], (40, 50), 20, .45)
        for xx in (gx, gx + 4 * CELL - 30):
            m.d.rectangle((xx, gy0, xx + 30, gy1), fill=col, outline=shade(col, .4), width=3)
            for yy in range(int(gy0), int(gy1) - 30, 60):
                m.d.line((xx, yy, xx + 30, yy + 60), fill=shade(col, .55), width=3)
        for yy in (gy0 + 20, gy1 - 40):
            m.d.rectangle((gx, yy, gx + 4 * CELL, yy + 26), fill=col, outline=shade(col, .4), width=3)
        m.d.rectangle((gx + 50, quay - 60, gx + 150, quay - 10), fill=(40, 44, 50), outline=(15, 15, 18), width=3)
        m.g.rectangle((gx + 60, quay - 52, gx + 140, quay - 40), fill=(255, 230, 170))
        m.d.line((gx + 100, quay - 10, gx + 100, quay + 70), fill=(30, 30, 30), width=3)
        m.container((gx + 55, quay + 70, gx + 145, quay + 110), (160, 60, 40))
    # containers on quay
    for yy in range(CELL, quay - 10 * CELL, 2 * CELL):
        for xx in range(CELL, W - 2 * CELL, 3 * CELL):
            if r.random() < .75:
                m.container((xx, yy, xx + 2.6 * CELL, yy + CELL + 20), r.choice([(160, 60, 40), (40, 90, 140), (60, 120, 70), (190, 150, 40), (120, 120, 125)]))
    for x in range(60, W, 300):
        m.lamp(x, quay - 4 * CELL, (255, 240, 200), 160)
    for _ in range(10):
        m.puddle(r.randint(0, W), r.randint(0, quay), r.randint(30, 70), r.randint(12, 26))


def yard(m, variant="containers"):
    r = m.rng
    m.area((0, 0, W, H), *CONCRETE)
    for x in range(0, W, CELL * 4):
        m.d.line((x, 0, x, H), fill=(200, 180, 60), width=3)
    cols = [(160, 60, 40), (40, 90, 140), (60, 120, 70), (190, 150, 40), (120, 120, 125), (150, 40, 90)]
    if variant == "containers":
        for yy in range(CELL, H - 2 * CELL, 3 * CELL + 30):
            for xx in range(CELL, W - CELL, 4 * CELL):
                if r.random() < .8:
                    for k in range(r.randint(1, 2)):
                        m.container((xx + k * 6, yy + k * 6, xx + 2 * CELL + 10 + k * 6, yy + 3 * CELL - 10 + k * 6), r.choice(cols), True)
        m.car(10 * CELL, 14 * CELL, math.pi / 2, (200, 160, 30), True, 130, 50)
    elif variant == "customs":
        for xx in range(CELL, W - CELL, 4 * CELL):
            m.d.rectangle((xx, 2 * CELL, xx + 2 * CELL, H - 6 * CELL), fill=(48, 50, 54), outline=(20, 20, 22), width=3)
            for yy in range(2 * CELL + 6, H - 6 * CELL, 14):
                m.d.line((xx + 4, yy, xx + 2 * CELL - 4, yy), fill=(80, 82, 86), width=3)
            for yy in range(3 * CELL, H - 7 * CELL, 5 * CELL):
                m.crate(xx + 30, yy, 40, (120, 100, 70))
            m.building((xx + 2 * CELL + 10, 6 * CELL, xx + 4 * CELL - 10, 8 * CELL), (180, 180, 185), (130, 130, 140), 1.2, False)
            m.g.rectangle((xx + 2 * CELL + 20, 6 * CELL + 10, xx + 4 * CELL - 20, 6 * CELL + 18), fill=(255, 60, 60))
        for xx in range(0, W, 10):
            m.d.line((xx, H - 4 * CELL, xx + 10, H - 4 * CELL + 10), fill=(140, 145, 150), width=1)
        m.d.line((0, H - 4 * CELL, W, H - 4 * CELL), fill=(170, 175, 180), width=3)
        for x in range(0, W, 3 * CELL):
            m.container((x + 10, H - 3 * CELL, x + 2.6 * CELL, H - 2 * CELL + 10), r.choice(cols))
    elif variant == "buoys":
        m.water((0, 21 * CELL, W, H))
        for _ in range(26):
            x, y, rr = r.randint(60, W - 60), r.randint(60, 19 * CELL), r.randint(24, 44)
            col = r.choice([(200, 60, 40), (220, 180, 40), (40, 120, 60), (220, 220, 220)])
            m.barrel(x, y, rr, col)
            m.d.ellipse((x - rr * .3, y - rr * .3, x + rr * .3, y + rr * .3), fill=(30, 30, 30))
        for _ in range(6):
            m.crate(r.randint(40, W - 80), r.randint(40, 19 * CELL), 44)
    for x in range(80, W, 280):
        m.lamp(x, r.randint(100, H - 300), (255, 240, 200), 160)
    for _ in range(12):
        m.puddle(r.randint(0, W), r.randint(0, H), r.randint(30, 70), r.randint(12, 26))


def market(m, kind="neon"):
    r = m.rng
    ground = {"neon": ((54, 50, 56), (32, 30, 36)), "fish": ((70, 74, 76), (44, 48, 52)), "scrap": ((80, 70, 58), (50, 44, 36)), "repair": ((66, 66, 70), (40, 40, 44))}[kind]
    m.area((0, 0, W, H), *ground)
    awn = {"neon": [(150, 30, 90), (40, 80, 150), (110, 40, 150)], "fish": [(40, 110, 140), (200, 200, 205), (40, 140, 110)],
           "scrap": [(120, 90, 50), (90, 70, 50), (70, 80, 60)], "repair": [(60, 90, 130), (130, 110, 60), (90, 50, 50)]}[kind]
    for yy in range(CELL, H - 2 * CELL, 4 * CELL):
        for xx in range(CELL // 2, W - 2 * CELL, 3 * CELL + 10):
            if r.random() < .85:
                col = r.choice(awn)
                w, h = 2 * CELL + 20, 2 * CELL + 20
                m.rshadow((xx, yy, xx + w, yy + h), .9)
                for i in range(0, w, 18):
                    m.d.rectangle((xx + i, yy, xx + i + 9, yy + h), fill=col)
                    m.d.rectangle((xx + i + 9, yy, xx + i + 18, yy + h), fill=shade(col, .7) if kind == "scrap" else (205, 200, 190))
                m.d.rectangle((xx, yy, xx + w, yy + h), outline=(20, 20, 22), width=3)
                m.d.rectangle((xx, yy + h, xx + w, yy + h + 24), fill=(90, 70, 50), outline=(30, 20, 15), width=2)
                if kind == "fish":
                    for k in range(5):
                        m.d.ellipse((xx + 8 + k * 22, yy + h + 4, xx + 24 + k * 22, yy + h + 18), fill=(170, 190, 200))
                if kind in ("scrap", "repair"):
                    for k in range(3):
                        m.d.rectangle((xx + 10 + k * 34, yy + h + 4, xx + 30 + k * 34, yy + h + 20), fill=r.choice([(140, 140, 150), (90, 100, 110), (160, 100, 50)]))
        y = yy + 3 * CELL + 10
        pts = [(x, y + 12 * math.sin(x / 60)) for x in range(0, W + 1, 40)]
        m.d.line(pts, fill=(30, 30, 30), width=2)
        for x, yv in pts[::2]:
            c = r.choice([(255, 180, 80), (255, 80, 160), (80, 220, 255)]) if kind == "neon" else (255, 200, 130)
            m.g.ellipse((x - 6, yv - 6, x + 6, yv + 6), fill=c)
            m.pool(x, yv, 40, c, .4)
    if kind in ("scrap",):
        for _ in range(8):
            x, y = r.randint(40, W - 120), r.randint(40, H - 120)
            for k in range(10):
                px, py = x + r.randint(0, 80), y + r.randint(0, 80)
                m.d.polygon([(px, py), (px + r.randint(10, 30), py + r.randint(-10, 10)), (px + r.randint(0, 20), py + r.randint(10, 30))], fill=r.choice([(110, 100, 90), (90, 60, 40), (70, 75, 80)]))
    for _ in range(16):
        m.puddle(r.randint(0, W), r.randint(0, H), r.randint(20, 60), r.randint(10, 24))


def plaza(m):
    r = m.rng
    m.area((0, 0, W, H), (70, 70, 78), (46, 46, 52))
    for x in range(0, W, CELL):
        for y in range(0, H, CELL):
            if (x // CELL + y // CELL) % 2 == 0:
                m.d.rectangle((x + 2, y + 2, x + CELL - 2, y + CELL - 2), outline=(80, 80, 88))
    cx, cy = W / 2, H * .55
    for rr, col in ((220, (90, 90, 96)), (170, (20, 60, 80)), (40, (120, 120, 128))):
        m.d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col, outline=(30, 30, 34), width=4)
    m.g.ellipse((cx - 170, cy - 170, cx + 170, cy + 170), outline=NEON["cyan"], width=6)
    m.water(pts=[(cx + 160 * math.cos(a / 10), cy + 160 * math.sin(a / 10)) for a in range(63)])
    m.d.ellipse((cx - 40, cy - 40, cx + 40, cy + 40), fill=(120, 120, 128), outline=(30, 30, 34), width=4)
    for k in range(4):
        m.stairs((cx - 260 + k * 0, cy - 260 - k * 10, cx + 260, cy - 240 - k * 10), True, (80, 80, 88))
    m.rshadow((4 * CELL, CELL, 16 * CELL, 5 * CELL), 1.4)
    m.area((4 * CELL, CELL, 16 * CELL, 5 * CELL), (60, 50, 60), (36, 30, 40))
    m.d.rectangle((4 * CELL, CELL, 16 * CELL, 5 * CELL), outline=(15, 10, 18), width=5)
    m.neon_line([(4 * CELL, 5 * CELL + 4), (16 * CELL, 5 * CELL + 4)], "pink", 5)
    for x in range(5 * CELL, 16 * CELL, 2 * CELL):
        m.beacon(x, 5 * CELL - 14, r.choice(["cyan", "pink", "violet"]))
    for (x, y, a) in ((2 * CELL, 22 * CELL, math.pi / 2), (18 * CELL, 21 * CELL, -math.pi / 2), (3 * CELL, 9 * CELL, 0)):
        m.car(x, y, a, (200, 200, 205), True, 130, 56)
    for _ in range(8):
        x, y = r.randint(60, W - 60), r.randint(6 * CELL, H - 80)
        m.d.rectangle((x - 12, y - 12, x + 12, y + 12), fill=(30, 30, 36))
        m.g.rectangle((x - 8, y - 8, x + 8, y + 8), fill=NEON[r.choice(list(NEON))])
        m.pool(x, y, 80, NEON[r.choice(list(NEON))], .3)
    for x in range(60, W, 220):
        m.lamp(x, H - 60)
    for _ in range(20):
        m.puddle(r.randint(0, W), r.randint(0, H), r.randint(20, 70), r.randint(10, 26))


def park(m, kind="park"):
    r = m.rng
    grass = ((60, 90, 55), (36, 60, 34)) if kind != "cemetery" else ((52, 70, 50), (30, 44, 32))
    m.area((0, 0, W, H), *grass)
    path = ((140, 130, 115), (100, 92, 80))
    m.area((9 * CELL, 0, 11 * CELL, H), *path)
    m.area((0, 14 * CELL, W, 16 * CELL), *path)
    if kind in ("park", "memorial", "listening"):
        m.poly_area([(10 * CELL, 9 * CELL), (15 * CELL, 15 * CELL), (10 * CELL, 21 * CELL), (5 * CELL, 15 * CELL)], *path)
        if kind == "memorial":
            m.shadow([(9 * CELL, 14 * CELL), (11 * CELL, 14 * CELL), (11 * CELL, 16 * CELL), (9 * CELL, 16 * CELL)], (20, 26), 14)
            m.d.rectangle((9 * CELL, 14 * CELL, 11 * CELL, 16 * CELL), fill=(170, 165, 155), outline=(60, 58, 52), width=5)
            m.d.ellipse((9.5 * CELL, 14.5 * CELL, 10.5 * CELL, 15.5 * CELL), fill=(110, 110, 105))
            for a in range(0, 360, 30):
                x, y = 10 * CELL + 4 * CELL * math.cos(math.radians(a)), 15 * CELL + 4 * CELL * math.sin(math.radians(a))
                m.g.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 200, 120))
        else:
            m.d.ellipse((9 * CELL, 14 * CELL, 11 * CELL, 16 * CELL), fill=(30, 70, 80), outline=(140, 140, 140), width=6)
    if kind == "cemetery":
        for yy in range(CELL, H - CELL, 70):
            if 13 * CELL < yy < 17 * CELL:
                continue
            for xx in list(range(CELL, 9 * CELL - 30, 60)) + list(range(11 * CELL + 20, W - 40, 60)):
                m.shadow([(xx, yy), (xx + 30, yy), (xx + 30, yy + 14), (xx, yy + 14)], (5, 7), 4)
                m.d.rectangle((xx, yy, xx + 30, yy + 14), fill=(150, 150, 145), outline=(60, 60, 58), width=2)
        m.building((12 * CELL, 2 * CELL, 18 * CELL, 7 * CELL), (110, 108, 104), (70, 68, 64), 2.5, False)
        m.d.line((10 * CELL, H - 3 * CELL, 10 * CELL, H), fill=(20, 20, 20), width=8)
        m.building((7 * CELL, H - 4 * CELL, 9 * CELL - 10, H - CELL), (90, 70, 60), (60, 46, 40), 1.8, False)
        m.d.line((2 * CELL, 0, 2 * CELL, H), fill=(40, 70, 70), width=20)
    for _ in range(r.randint(14, 22)):
        x, y = r.randint(30, W - 30), r.randint(30, H - 30)
        if 8 * CELL < x < 12 * CELL or 13 * CELL < y < 17 * CELL:
            continue
        m.tree_round(x, y, r.randint(35, 70), [(40, 80, 45), (55, 100, 50), (30, 65, 40)])
    for y in range(2 * CELL, H, 5 * CELL):
        m.d.rectangle((CELL, y, 3 * CELL, y + 20), fill=(60, 90, 50), outline=(30, 50, 26), width=4)
        m.d.rectangle((17 * CELL, y, 19 * CELL, y + 20), fill=(60, 90, 50), outline=(30, 50, 26), width=4)
    for x, y in ((8 * CELL, 13 * CELL), (12 * CELL, 13 * CELL), (8 * CELL, 17 * CELL), (12 * CELL, 17 * CELL)):
        m.lamp(x, y, (255, 220, 170), 140)
    if kind in ("park", "listening"):
        for y in range(2 * CELL, H, 6 * CELL):
            m.d.rectangle((11 * CELL + 8, y, 11 * CELL + 30, y + 60), fill=(110, 80, 50), outline=(40, 28, 18), width=2)
    if kind == "listening":
        m.area((15 * CELL, 0, W, H), *ASPHALT)
        m.d.rectangle((15 * CELL - 20, 0, 15 * CELL, H), fill=(110, 110, 112))
        m.car(17 * CELL + 20, 8 * CELL, math.pi / 2)


def bridge(m, broken=False, kind="road", raised=False):
    r = m.rng
    m.water((0, 0, W, H))
    if kind == "foot":
        x0, x1 = 8 * CELL, 12 * CELL
    else:
        x0, x1 = 4 * CELL, 16 * CELL
    m.area((0, 0, W, 4 * CELL), *CONCRETE)
    m.area((0, H - 4 * CELL, W, H), *CONCRETE)
    for py in range(6 * CELL, H - 5 * CELL, 6 * CELL):
        for px in (x0 + 40, x1 - 40):
            m.d.ellipse((px - 40, py - 40, px + 40, py + 40), fill=(70, 72, 76), outline=(30, 30, 32), width=4)
    gap = None
    if broken or raised:
        gy0, gy1 = 13 * CELL, 17 * CELL
        gap = (gy0, gy1)
    segs = [(0, H)] if not gap else [(0, gap[0]), (gap[1], H)]
    for a, b in segs:
        pts = [(x0, a), (x1, a), (x1, b), (x0, b)]
        if broken:
            if a == 0:
                pts = [(x0, a), (x1, a), (x1, b - 20)] + [(x1 - i * (x1 - x0) / 6, b + r.randint(-40, 30)) for i in range(1, 6)] + [(x0, b - 10)]
            else:
                pts = [(x0, a + 10)] + [(x0 + i * (x1 - x0) / 6, a + r.randint(-30, 40)) for i in range(1, 6)] + [(x1, a + 20), (x1, b), (x0, b)]
        m.shadow(pts, (24, 30), 18, .65)
        m.poly_area(pts, *(ASPHALT if kind != "foot" else ((90, 110, 140), (60, 78, 104))))
        m.d.polygon(pts, outline=(15, 15, 18))
    if raised and gap:
        for a, b in ((gap[0], gap[0] + 70), (gap[1] - 70, gap[1])):
            m.area((x0, a, x1, b), (140, 110, 40), (100, 80, 30))
            for xx in range(int(x0), int(x1), 40):
                m.d.polygon([(xx, a), (xx + 20, a), (xx, b)], fill=(20, 20, 20))
    for xx in (x0 + 4, x1 - 4):
        for a, b in segs:
            m.railing([(xx, a + 10), (xx, b - 10)])
    if kind != "foot":
        for a, b in segs:
            for yy in range(int(a) + 10, int(b) - 40, 70):
                m.d.line(((x0 + x1) / 2, yy, (x0 + x1) / 2, yy + 34), fill=(210, 190, 90), width=4)
                for lx in (x0 + (x1 - x0) / 4, x1 - (x1 - x0) / 4):
                    m.d.line((lx, yy, lx, yy + 30), fill=(200, 200, 200), width=3)
        for _ in range(r.randint(4, 7)):
            a, b = r.choice(segs)
            if b - a < 200:
                continue
            y = r.randint(int(a) + 80, int(b) - 80)
            lane = r.choice([x0 + (x1 - x0) / 8, x0 + 3 * (x1 - x0) / 8, x0 + 5 * (x1 - x0) / 8, x0 + 7 * (x1 - x0) / 8])
            m.car(lane, y, math.pi / 2 if lane < (x0 + x1) / 2 else -math.pi / 2, None, not broken, broken and r.random() < .5)
    else:
        m.neon_line([(x0 + 14, 0), (x0 + 14, H)], "cyan", 3)
        m.neon_line([(x1 - 14, 0), (x1 - 14, H)], "cyan", 3)
        m.stairs((x0, 2 * CELL, x1, 4 * CELL), True, (60, 80, 120))
        m.stairs((x0, H - 4 * CELL, x1, H - 2 * CELL), True, (60, 80, 120))
    for a, b in segs:
        for yy in range(int(a) + 60, int(b) - 20, 200):
            m.lamp(x0 + 10, yy, (255, 210, 150), 120)
            m.lamp(x1 - 10, yy + 100, (255, 210, 150), 120)
    if broken and gap:
        for _ in range(20):
            px, py = r.randint(x0, x1), r.randint(gap[0] - 40, gap[1] + 40)
            s = r.randint(10, 40)
            m.d.polygon([(px, py), (px + s, py + r.randint(-10, 10)), (px + r.randint(0, s), py + s)], fill=r.choice([(80, 80, 84), (60, 60, 64), (100, 98, 92)]))
        for _ in range(14):
            px = r.randint(x0, x1)
            m.d.line((px, gap[0] - 10, px + r.randint(-20, 20), gap[0] + r.randint(20, 60)), fill=(120, 70, 40), width=2)
        m.pool((x0 + x1) / 2, gap[0], 160, (255, 120, 40), .6)
    for _ in range(12):
        m.puddle(r.randint(x0, x1), r.randint(0, H), r.randint(20, 50), r.randint(10, 20))


def highway(m, overgrown=False, roadblock=False, overpass=True):
    r = m.rng
    m.area((0, 0, W, H), (40, 50, 40) if overgrown else (30, 32, 36), (24, 34, 24) if overgrown else (20, 22, 26))
    x0, x1 = 3 * CELL, 17 * CELL
    m.area((x0, 0, x1, H), *ASPHALT)
    if overgrown:
        n = noise(x1 - x0, H, m.s(), ((8, .6), (30, .4)))
        a = np.clip((n - .55) * 3, 0, 1)
        grass = tex(x1 - x0, H, (70, 100, 50), (40, 70, 30), m.s())
        crop = m.img.crop((x0, 0, x1, H))
        m.img.paste(Image.composite(grass, crop, Image.fromarray((a * 230).astype(np.uint8))), (x0, 0))
    mid = (x0 + x1) / 2
    m.d.rectangle((mid - 14, 0, mid + 14, H), fill=(120, 122, 126), outline=(50, 50, 54), width=3)
    for lane in (x0 + 2.33 * CELL, x0 + 4.66 * CELL, mid + 2.33 * CELL, mid + 4.66 * CELL):
        for yy in range(0, H, 70):
            m.d.line((lane, yy, lane, yy + 34), fill=(220, 220, 220), width=3)
    m.d.line((x0 + 6, 0, x0 + 6, H), fill=(210, 190, 90), width=4)
    m.d.line((x1 - 6, 0, x1 - 6, H), fill=(210, 190, 90), width=4)
    if overpass:
        y0 = 9 * CELL
        m.shadow([(0, y0), (W, y0), (W, y0 + 4 * CELL), (0, y0 + 4 * CELL)], (30, 50), 24, .7)
        m.area((0, y0, W, y0 + 4 * CELL), (52, 54, 60), (34, 36, 40))
        m.railing([(0, y0 + 6), (W, y0 + 6)])
        m.railing([(0, y0 + 4 * CELL - 6), (W, y0 + 4 * CELL - 6)])
        for xx in range(0, W, 70):
            m.d.line((xx, y0 + 2 * CELL, xx + 34, y0 + 2 * CELL), fill=(210, 190, 90), width=4)
        m.car(4 * CELL, y0 + CELL, 0)
        m.car(14 * CELL, y0 + 3 * CELL, math.pi)
        for xx in (CELL, W - CELL):
            m.lamp(xx, y0 + 2 * CELL, (255, 200, 140), 140)
    for _ in range(r.randint(5, 8)):
        lane = r.choice([x0 + 1.15 * CELL, x0 + 3.5 * CELL, x0 + 5.8 * CELL, mid + 1.15 * CELL, mid + 3.5 * CELL, mid + 5.8 * CELL])
        y = r.randint(15 * CELL, H - 100) if r.random() < .6 else r.randint(60, 8 * CELL)
        wreck = overgrown or r.random() < .35
        m.car(lane, y, (math.pi / 2 if lane < mid else -math.pi / 2) + (r.uniform(-.6, .6) if wreck else 0), None, not wreck, wreck)
    if roadblock:
        yb = 20 * CELL
        for xx in range(int(x0) + 10, int(x1) - 40, 60):
            m.rshadow((xx, yb, xx + 50, yb + 24), .5)
            m.d.rectangle((xx, yb, xx + 50, yb + 24), fill=(200, 200, 200), outline=(60, 60, 60), width=2)
            for k in range(0, 50, 14):
                m.d.line((xx + k, yb, xx + k + 8, yb + 24), fill=(200, 40, 40), width=5)
        m.beacon(x0 + 30, yb - 30, "red")
        m.beacon(x1 - 30, yb - 30, "blue")
        m.building((CELL // 2, 22 * CELL, 2.5 * CELL, 25 * CELL), (120, 120, 110), (80, 80, 72), 1.3, False, rust=True)
    for yy in range(50, H, 240):
        m.lamp(x0 - 20, yy, (255, 200, 140), 140)
        m.lamp(x1 + 20, yy + 120, (255, 200, 140), 140)
    for _ in range(10):
        m.puddle(r.randint(x0, x1), r.randint(0, H), r.randint(30, 80), r.randint(12, 26))


def station(m, kind="subway"):
    r = m.rng
    m.area((0, 0, W, H), (54, 56, 60), (34, 36, 40))
    if kind == "lift":
        interior(m, "lobby")
        return
    tracks = [(5 * CELL, 9 * CELL), (11 * CELL, 15 * CELL)] if kind != "tram" else [(8 * CELL, 12 * CELL)]
    for a, b in tracks:
        m.area((a, 0, b, H), (40, 34, 30), (24, 20, 18))
        for yy in range(0, H, 22):
            m.d.line((a + 20, yy, b - 20, yy), fill=(70, 56, 44), width=7)
        for rx in (a + 55, b - 55):
            m.d.line((rx, 0, rx, H), fill=(170, 170, 175), width=5)
        if kind == "monorail":
            m.d.rectangle(((a + b) / 2 - 20, 0, (a + b) / 2 + 20, H), fill=(150, 155, 165), outline=(60, 60, 66), width=3)
            m.neon_line([((a + b) / 2, 0), ((a + b) / 2, H)], "cyan", 2)
    for a, b in tracks:
        for xx in (a + 6, b - 6):
            m.d.line((xx, 0, xx, H), fill=(220, 180, 40), width=8)
    for y in range(2 * CELL, H - 2 * CELL, 5 * CELL):
        for x in (2 * CELL, 10 * CELL if kind != "tram" else 4 * CELL, 18 * CELL):
            m.rshadow((x - 25, y - 25, x + 25, y + 25), .3)
            m.d.rectangle((x - 25, y - 25, x + 25, y + 25), fill=(90, 92, 98), outline=(30, 30, 34), width=3)
    for y in range(3 * CELL, H - 3 * CELL, 6 * CELL):
        m.d.rectangle((CELL, y, 1.6 * CELL, y + 2 * CELL), fill=(90, 70, 50), outline=(40, 30, 20), width=2)
    m.stairs((CELL, H - 5 * CELL, 4 * CELL, H - CELL), True)
    m.stairs((W - 4 * CELL, CELL, W - CELL, 5 * CELL), True)
    if kind != "abandoned":
        a, b = tracks[0]
        ty0 = r.randint(2, 10) * CELL
        m.shadow([(a + 20, ty0), (b - 20, ty0), (b - 20, ty0 + 13 * CELL), (a + 20, ty0 + 13 * CELL)], (14, 18), 12)
        m.area((a + 20, ty0, b - 20, ty0 + 13 * CELL), (170, 175, 185) if kind != "tram" else (200, 140, 40), (130, 135, 145) if kind != "tram" else (150, 100, 30))
        for yy in range(ty0 + 20, ty0 + 13 * CELL - 20, 3 * CELL):
            m.d.rectangle((a + 30, yy, b - 30, yy + 2 * CELL), outline=(60, 60, 66), width=3)
        m.g.rectangle((a + 26, ty0 + 6, b - 26, ty0 + 12), fill=(255, 255, 240))
        m.neon_line([(a + 22, ty0 + 20), (a + 22, ty0 + 13 * CELL - 20)], "amber" if kind == "tram" else "cyan", 2)
        for y in range(CELL, H, 4 * CELL):
            m.d.rectangle((W - CELL * 1.6, y, W - CELL * .6, y + CELL), fill=(20, 20, 26))
            m.g.rectangle((W - CELL * 1.5, y + 6, W - CELL * .7, y + CELL - 6), fill=NEON[r.choice(["cyan", "amber", "pink"])])
    else:
        m.weather = "none"
        for _ in range(30):
            m.puddle(r.randint(0, W), r.randint(0, H), r.randint(30, 90), r.randint(14, 36))
        for _ in range(12):
            m.crate(r.randint(40, W - 80), r.randint(40, H - 80), r.choice([30, 40]), (90, 80, 70))
        for y in range(CELL, H, 5 * CELL):
            m.beacon(r.choice([3 * CELL, 17 * CELL]), y, "amber")
    for y in range(CELL, H, 4 * CELL):
        m.pool(10 * CELL, y, 200, (200, 230, 255) if kind != "abandoned" else (255, 180, 90), .5)


def seawall(m, kind="gate"):
    r = m.rng
    sea_y = 17 * CELL
    m.area((0, 0, W, sea_y - 3 * CELL), *CONCRETE)
    m.water((0, sea_y, W, H), (8, 34, 48), (16, 60, 74))
    n = noise(W, H - sea_y, m.s(), ((6, .5), (24, .5)))
    foam = np.clip((n - .62) * 4, 0, 1)
    crop = m.img.crop((0, sea_y, W, H))
    m.img.paste(Image.composite(Image.new("RGB", crop.size, (200, 225, 230)), crop, Image.fromarray((foam * 200).astype(np.uint8))), (0, sea_y))
    m.area((0, sea_y - 3 * CELL, W, sea_y), (110, 112, 116), (80, 82, 86))
    for x in range(0, W, CELL):
        m.d.line((x, sea_y - 3 * CELL, x, sea_y), fill=(70, 72, 76), width=2)
    m.surf([(x, sea_y + 6) for x in range(0, W + 1, 25)])
    m.railing([(0, sea_y - 3 * CELL + 8), (W, sea_y - 3 * CELL + 8)])
    m.railing([(0, sea_y - 8), (W, sea_y - 8)])
    if kind == "gate":
        gx0, gx1 = 7 * CELL, 13 * CELL
        m.water((gx0, 0, gx1, sea_y))
        for yy in (sea_y - 3 * CELL, 9 * CELL):
            m.d.rectangle((gx0 - 20, yy - 40, gx1 + 20, yy + 20), fill=(60, 62, 66), outline=(20, 20, 22), width=4)
            for xx in range(gx0 - 20, gx1 + 20, 30):
                m.d.polygon([(xx, yy - 40), (xx + 15, yy - 40), (xx, yy + 20)], fill=(210, 170, 30))
        m.grate((gx0, 9 * CELL + 30, gx1, 9 * CELL + 70))
        m.building((CELL, 2 * CELL, 5 * CELL, 7 * CELL), (90, 92, 96), (60, 62, 66), 2, True)
        m.g.rectangle((CELL + 20, 2 * CELL + 14, 5 * CELL - 20, 2 * CELL + 22), fill=(80, 220, 255))
    elif kind == "turbine":
        for x in (4 * CELL, 10 * CELL, 16 * CELL):
            y = sea_y + 6 * CELL
            m.d.ellipse((x - 2 * CELL, y - 2 * CELL, x + 2 * CELL, y + 2 * CELL), fill=(60, 64, 70), outline=(20, 20, 24), width=6)
            for a in range(3):
                ang = a * 2 * math.pi / 3 + r.random()
                m.d.line((x, y, x + 85 * math.cos(ang), y + 85 * math.sin(ang)), fill=(170, 175, 180), width=14)
            m.d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(200, 160, 40))
            m.area((x - 25, sea_y, x + 25, y - 2 * CELL), (90, 92, 96), (70, 72, 76))
            m.grate((x - 60, y + 2 * CELL + 10, x + 60, y + 2 * CELL + 50))
        m.building((CELL, CELL, 7 * CELL, 6 * CELL), (80, 84, 90), (52, 56, 62), 2)
    elif kind == "beacon":
        m.area((0, 0, W, sea_y - 3 * CELL), (8, 34, 48), (16, 60, 74))
        cx, cy = W / 2, 8 * CELL
        m.shadow([(cx - 4 * CELL, cy - 4 * CELL), (cx + 4 * CELL, cy - 4 * CELL), (cx + 4 * CELL, cy + 4 * CELL), (cx - 4 * CELL, cy + 4 * CELL)], (30, 40), 20)
        oct_ = [(cx + 4 * CELL * math.cos(i * math.pi / 4), cy + 4 * CELL * math.sin(i * math.pi / 4)) for i in range(8)]
        m.poly_area(oct_, (100, 104, 110), (70, 72, 78))
        m.d.polygon(oct_, outline=(20, 20, 24))
        m.grate((cx - 2 * CELL, cy - 2 * CELL, cx + 2 * CELL, cy + 2 * CELL))
        for i in range(8):
            a = i * math.pi / 4
            m.beacon(cx + 3.6 * CELL * math.cos(a), cy + 3.6 * CELL * math.sin(a), "red")
        m.d.line((cx, cy, cx, cy), fill=(0, 0, 0))
        m.d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=(200, 200, 210))
        m.g.ellipse((cx - 40, cy - 40, cx + 40, cy + 40), fill=(255, 255, 220))
        m.ld.polygon([(cx, cy), (W, cy - 300), (W, cy + 100)], fill=(90, 90, 70))
        m.area((cx - 30, cy + 4 * CELL, cx + 30, sea_y - 3 * CELL), (90, 92, 96), (60, 62, 66))
        m.stairs((cx - 30, cy + 4 * CELL, cx + 30, sea_y - 3 * CELL), True)
    elif kind == "breakwater":
        for _ in range(60):
            x, y = r.randint(0, W), r.randint(sea_y + 20, H - 40)
            s = r.randint(30, 60)
            pts = rot([(-s, -s / 3), (s / 3, -s), (s, s / 3), (-s / 3, s)], x, y, r.random() * 6)
            m.shadow(pts, (10, 14), 8)
            m.d.polygon(pts, fill=r.choice([(140, 140, 136), (120, 120, 116), (160, 158, 150)]), outline=(60, 60, 58))
        for x in range(CELL, W, 3 * CELL):
            m.d.rectangle((x, sea_y + 4, x + 20, sea_y + 3 * CELL), fill=(140, 120, 40))
            for yy in range(int(sea_y) + 10, int(sea_y + 3 * CELL), 12):
                m.d.line((x, yy, x + 20, yy), fill=(60, 50, 20), width=3)
    for x in range(30, W, 200):
        m.lamp(x, sea_y - 1.5 * CELL, (255, 230, 190), 140)
    if kind != "beacon":
        for xx in range(CELL, W - 2 * CELL, 4 * CELL):
            if r.random() < .6:
                m.container((xx, CELL // 2, xx + 2.6 * CELL, CELL * 1.5 + 10), (120, 120, 125))
        for _ in range(6):
            m.barrel(r.randint(60, W - 60), r.randint(8 * CELL, sea_y - 4 * CELL), 16, (60, 90, 130))


def snow_outpost(m):
    r = m.rng
    m.area((0, 0, W, H), (205, 222, 230), (150, 175, 188), ((4, .5), (16, .3), (60, .2)), 6)
    for _ in range(8):
        x0 = r.randint(0, W)
        pts = [(x0 + 120 * math.sin(y / 230 + r.random()), y) for y in range(0, H + 1, 40)]
        m.d.line(pts, fill=(160, 185, 195), width=r.randint(6, 12))
    cx = W / 2 + r.randint(-60, 60)
    for xx in (cx - 30, cx + 30):
        m.d.line((xx, 0, xx, H), fill=(80, 90, 96), width=4)
    for yy in range(0, H, 22):
        m.d.line((cx - 44, yy, cx + 44, yy), fill=(110, 100, 90), width=6)
    n = noise(W, H, m.s(), ((6, .6), (24, .4)))
    dirt = np.clip((n - .64) * 3, 0, 1)
    dt = tex(W, H, (150, 110, 60), (110, 80, 45), m.s())
    m.img = Image.composite(dt, m.img, Image.fromarray((dirt * 160).astype(np.uint8)))
    m.d = ImageDraw.Draw(m.img)
    bl = [(CELL, 6 * CELL, 7 * CELL, 10 * CELL), (12 * CELL, 9 * CELL, 17 * CELL, 13 * CELL), (3 * CELL, 14 * CELL, 8 * CELL, 22 * CELL),
          (12 * CELL, 16 * CELL, 16 * CELL, 25 * CELL), (6 * CELL, 2 * CELL, 13 * CELL, 5 * CELL), (CELL, 24 * CELL, 4 * CELL, 28 * CELL)]
    for b in bl:
        if r.random() < .9:
            m.building(b, h=2.2, rust=True, snow=True)
            x0, y0, x1, y1 = b
            n2 = noise(int(x1 - x0), int(y1 - y0), m.s(), ((8, .6), (30, .4)))
            a = np.clip((n2 - .5) * 3, 0, 1)
            crop = m.img.crop((int(x0), int(y0), int(x1), int(y1)))
            dark = tex(crop.size[0], crop.size[1], (70, 84, 92), (44, 54, 60), m.s())
            m.img.paste(Image.composite(dark, crop, Image.fromarray((a * 170).astype(np.uint8))), (int(x0), int(y0)))
            m.d = ImageDraw.Draw(m.img)
    for _ in range(r.randint(4, 7)):
        m.car(r.randint(80, W - 80), r.randint(80, H - 80), r.uniform(0, 6.28), (60, 66, 70), False, r.random() < .5)
    for _ in range(14):
        m.barrel(r.randint(40, W - 40), r.randint(40, H - 40), 14, r.choice([(70, 80, 90), (140, 60, 30)]))
    for _ in range(r.randint(16, 26)):
        x = r.choice([r.randint(0, 2 * CELL), r.randint(W - 2 * CELL, W), r.randint(0, W)])
        m.pine(x, r.randint(0, H), r.randint(30, 60), True)
    for _ in range(6):
        m.crate(r.randint(40, W - 80), r.randint(40, H - 80), 36, (110, 100, 80))
    for y in range(CELL, H, 7 * CELL):
        m.lamp(cx + 90, y, (255, 200, 140), 120)


def autumn_village(m):
    r = m.rng
    m.area((0, 0, W, H), (110, 100, 60), (70, 70, 40), ((5, .5), (20, .3), (70, .2)), 9)
    road = [(W / 2 + 80 * math.sin(y / 300) + r.randint(-10, 10), y) for y in range(0, H + 1, 50)]
    m.d.line(road, fill=(150, 120, 85), width=110)
    m.d.line(road, fill=(170, 140, 100), width=70)
    side = [(W / 2 + 80 * math.sin(14 * CELL / 300), 14 * CELL), (CELL, 18 * CELL), (0, 19 * CELL)]
    m.d.line(side, fill=(150, 120, 85), width=80)
    for _ in range(40):
        x, y = r.randint(0, W), r.randint(0, H)
        m.d.line((x, y, x + r.randint(-40, 40), y + r.randint(20, 80)), fill=(120, 95, 65), width=3)
    shacks = [(CELL, 2 * CELL, 5 * CELL, 6 * CELL), (13 * CELL, 3 * CELL, 18 * CELL, 8 * CELL), (CELL, 9 * CELL, 6 * CELL, 12 * CELL),
              (14 * CELL, 12 * CELL, 18 * CELL, 15 * CELL), (2 * CELL, 20 * CELL, 7 * CELL, 25 * CELL), (13 * CELL, 21 * CELL, 18 * CELL, 26 * CELL),
              (6 * CELL, 26 * CELL, 9 * CELL, 29 * CELL), (5 * CELL, 14 * CELL, 7 * CELL, 16 * CELL)]
    for b in shacks:
        x0, y0, x1, y1 = b
        m.rshadow(b, 2)
        col = r.choice([(110, 105, 100), (120, 80, 60), (90, 95, 100), (130, 110, 80)])
        m.area(b, col, shade(col, .65))
        vert = (y1 - y0) > (x1 - x0)
        if vert:
            for xx in range(int(x0), int(x1), 9):
                m.d.line((xx, y0, xx, y1), fill=shade(col, .75), width=3)
            m.d.line(((x0 + x1) / 2, y0, (x0 + x1) / 2, y1), fill=shade(col, .5), width=6)
        else:
            for yy in range(int(y0), int(y1), 9):
                m.d.line((x0, yy, x1, yy), fill=shade(col, .75), width=3)
            m.d.line((x0, (y0 + y1) / 2, x1, (y0 + y1) / 2), fill=shade(col, .5), width=6)
        m._rust(b)
        m.d.rectangle(b, outline=(40, 30, 22), width=4)
    for _ in range(r.randint(22, 32)):
        x, y = r.randint(0, W), r.randint(0, H)
        if abs(x - W / 2) < 90:
            continue
        m.tree_round(x, y, r.randint(40, 85), r.choice([[(200, 120, 40), (180, 90, 30), (220, 160, 60)], [(150, 140, 50), (120, 110, 40)], [(170, 70, 30), (140, 50, 25)], [(70, 100, 50), (50, 80, 40)]]))
    for _ in range(4):
        x, y = r.randint(2 * CELL, W - 2 * CELL), r.randint(2 * CELL, H - 2 * CELL)
        for k in range(8):
            m.d.line((x + k * 25, y, x + k * 25 + 4, y + 40), fill=(90, 70, 50), width=3)
        m.d.line((x, y + 10, x + 180, y + 10), fill=(110, 90, 60), width=3)
    p0, p1 = (0, 4 * CELL), (W, 3 * CELL)
    m.d.line((p0, p1), fill=(30, 30, 30), width=2)
    for k in range(1, 4):
        px, py = W * k / 4, 4 * CELL - CELL * k / 4
        m.shadow([(px - 6, py - 6), (px + 6, py - 6), (px + 6, py + 6), (px - 6, py + 6)], (40, 50), 4)
        m.d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=(80, 60, 40))
    for _ in range(4):
        m.car(r.randint(80, W - 80), r.randint(80, H - 80), r.uniform(0, 6.28), (90, 70, 50), False, True)
    for _ in range(10):
        m.crate(r.randint(40, W - 80), r.randint(40, H - 80), 34, (120, 95, 60))


def canal(m, kind="sewer"):
    r = m.rng
    m.area((0, 0, W, H), (60, 62, 60), (36, 38, 36))
    c0, c1 = 7 * CELL, 13 * CELL
    m.water((c0, 0, c1, H), (24, 40, 30), (44, 70, 52))
    for xx in (c0, c1):
        m.d.line((xx, 0, xx, H), fill=(30, 32, 30), width=10)
        m.railing([(xx + (-14 if xx == c0 else 14), 0), (xx + (-14 if xx == c0 else 14), H)])
    for y in range(3 * CELL, H, 8 * CELL):
        m.shadow([(c0 - 10, y), (c1 + 10, y), (c1 + 10, y + CELL), (c0 - 10, y + CELL)], (12, 16), 8)
        m.grate((c0 - 10, y, c1 + 10, y + CELL), (90, 96, 100))
    for y in range(CELL, H, 5 * CELL):
        side = r.choice([0, 1])
        x = c0 - 30 if side == 0 else c1 + 30
        m.d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=(20, 22, 20), outline=(90, 92, 90), width=6)
        m.pool(x, y, 60, (120, 255, 140), .25)
    for xx in (CELL, W - CELL):
        m.d.line((xx, 0, xx, H), fill=(20, 20, 22), width=26)
        m.d.line((xx, 0, xx, H), fill=(110, 80, 60), width=18)
    for y in range(CELL, H, 4 * CELL):
        m.beacon(r.choice([3 * CELL, 17 * CELL]), y, "amber")
    for _ in range(8):
        m.crate(r.randint(2 * CELL, c0 - 60), r.randint(40, H - 80), 32, (80, 74, 64))
        m.crate(r.randint(c1 + 20, W - 2 * CELL - 30), r.randint(40, H - 80), 32, (80, 74, 64))


# ============================================================================= catalog
def T(fn, *a, **k):
    return (fn, a, k)


SITES = {
    "CR-01": T(interior, "office"), "CR-02": T(interior, "apartment"), "CR-03": T(rooftop, pad=False, garden=True),
    "CR-04": T(interior, "clinic"), "CR-05": T(station, "lift"), "CR-06": T(interior, "restaurant"), "CR-07": T(interior, "apartment"),
    "CR-08": T(interior, "office"), "CR-09": T(interior, "school"), "CR-10": T(park, "park"), "CR-11": T(interior, "garage"),
    "TI-01": T(docks, "berth"), "TI-02": T(docks, "crane"), "TI-03": T(market, "fish"), "TI-04": T(docks, "jetty"),
    "TI-05": T(interior, "warehouse"), "TI-06": T(docks, "ferry"), "TI-07": T(docks, "drydock"), "TI-08": T(yard, "customs"),
    "TI-09": T(interior, "kitchen"), "TI-10": T(interior, "substation"), "TI-11": T(yard, "buoys"),
    "SC-01": T(interior, "court"), "SC-02": T(interior, "archive"), "SC-03": T(interior, "clinic"), "SC-04": T(interior, "lobby"),
    "SC-05": T(interior, "precinct"), "SC-06": T(interior, "office"), "SC-07": T(interior, "office"), "SC-08": T(interior, "chapel"),
    "SC-09": T(interior, "morgue"), "SC-10": T(bridge, kind="foot"), "SC-11": T(interior, "court"),
    "LM-01": T(interior, "theater"), "LM-02": T(interior, "arcade"), "LM-03": T(interior, "suites"), "LM-04": T(street, "straight", stalls=True),
    "LM-05": T(interior, "suites"), "LM-06": T(interior, "theater"), "LM-07": T(station, "tram"), "LM-08": T(interior, "server"),
    "LM-09": T(interior, "lab"), "LM-10": T(plaza), "LM-11": T(interior, "archive"),
    "GR-01": T(market, "repair"), "GR-02": T(interior, "clinic"), "GR-03": T(interior, "kitchen"), "GR-04": T(interior, "apartment"),
    "GR-05": T(rooftop, pad=False, garden=True, city_view=False), "GR-06": T(interior, "garage"), "GR-07": T(interior, "factory"),
    "GR-08": T(street, "underpass", stalls=True), "GR-09": T(park, "listening"), "GR-10": T(interior, "shelter"), "GR-11": T(interior, "warehouse"),
    "HS-01": T(interior, "lab"), "HS-02": T(interior, "apartment"), "HS-03": T(interior, "server"), "HS-04": T(alley, pipes=True),
    "HS-05": T(interior, "lab"), "HS-06": T(rooftop, pad=False, skybridge=True), "HS-07": T(interior, "server"), "HS-08": T(station, "monorail"),
    "HS-09": T(interior, "apartment"), "HS-10": T(interior, "factory"), "HS-11": T(interior, "lab"),
    "AS-01": T(park, "memorial"), "AS-02": T(interior, "factory"), "AS-03": T(interior, "chapel"), "AS-04": T(station, "abandoned"),
    "AS-05": T(interior, "theater"), "AS-06": T(market, "scrap"), "AS-07": T(interior, "clinic"), "AS-08": T(highway, overgrown=True, overpass=False),
    "AS-09": T(park, "cemetery"), "AS-10": T(interior, "apartment"), "AS-11": T(interior, "archive"),
    "BW-01": T(seawall, "gate"), "BW-02": T(seawall, "beacon"), "BW-03": T(interior, "shelter"), "BW-04": T(seawall, "breakwater"),
    "BW-05": T(docks, "jetty"), "BW-06": T(seawall, "turbine"), "BW-07": T(interior, "shelter"), "BW-08": T(interior, "chapel"),
    "BW-09": T(highway, overgrown=True, roadblock=True, overpass=False), "BW-10": T(interior, "tanks"), "BW-11": T(docks, "funeral"),
}

# Map-wide moods: (time, weather, tint)
MOOD = {"CR": ("night", "rain", (1, 1, 1.05)), "SC": ("night", "rain", (.95, 1, 1.08)), "LM": ("night", "rain", (1.05, .95, 1.1)),
        "HS": ("night", "rain", (.95, 1, 1.1)), "GR": ("night", "smoke", (1.08, 1, .92)), "TI": ("night", "rain", (.95, 1.02, 1.05)),
        "AS": ("dusk", "fog", (1.05, 1, .95)), "BW": ("night", "storm", (.92, 1, 1.08))}
INDOOR = {interior, station}

EXTRAS = [
    ("MR-25-A", "Meridian Reach Bridge (intact)", "Bridge · Saint Coil ↔ Halo Stack", T(bridge), ("night", "rain", (.95, 1, 1.1))),
    ("MR-25-B", "Meridian Reach Bridge (destroyed)", "Bridge · use only at tables where it fell", T(bridge, broken=True), ("night", "storm", (1, .95, 1))),
    ("MR-26", "Old Meridian Bridge (ruined stub)", "Bridge · Ashborough ↔ The Graft", T(bridge, broken=True), ("dusk", "fog", (1, 1, 1))),
    ("MR-34", "Gantry Mouth Bascule (leaves raised)", "Lift bridge · Ashborough ↔ Tidehook", T(bridge, raised=True), ("night", "rain", (1, 1, 1.05))),
    ("MR-08", "Foundry Freeway", "Highway · The Graft east edge", T(highway), ("night", "rain", (1.05, 1, .95))),
    ("MR-04", "Crown Concourse", "Highway · Crownline / Lantern Mile", T(highway, roadblock=True), ("night", "rain", (1, .95, 1.1))),
    ("T-3", "Canal Mouth Interchange", "Street crossing · Saint Coil / Ashborough", T(street, "cross"), ("night", "rain", (1, 1, 1.05))),
    ("T-1", "Coilgate Interchange", "Street junction · Saint Coil / Crownline", T(street, "tee"), ("night", "rain", (.95, 1, 1.1))),
    ("ST-LM-12", "Neon Row Skybridge", "Street · Lantern Mile", T(street, "skybridge"), ("night", "rain", (1.05, .95, 1.1))),
    ("ST-LM-04", "Ravel Street Crossing", "Street · Lantern Mile", T(street, "cross"), ("night", "storm", (1.05, .95, 1.1))),
    ("AL-LM-01", "Velvet Gutter", "Alley · Lantern Mile", T(alley), ("night", "rain", (1.05, .95, 1.1))),
    ("AL-TI-01", "Rope Walk", "Alley · Tidehook", T(alley), ("night", "rain", (.95, 1.02, 1.05))),
    ("AL-GR-01", "Solder Alley", "Alley · The Graft", T(alley), ("night", "smoke", (1.08, 1, .92))),
    ("LMK-01", "Citadel Tower Helipad", "Rooftop · Crownline", T(rooftop), ("night", "rain", (1, 1, 1.08))),
    ("HS-PAD", "Halo Stack Corporate Landing Deck", "Rooftop · Halo Stack", T(rooftop), ("night", "none", (.95, 1, 1.1))),
    ("WW-04", "Graft Reach Spillway", "Canal · The Graft / Tidehook", T(canal), ("dark", "none", (1, 1.05, .95))),
    ("BWX-1", "Frozen Relay Outpost", "Beyond the wall · winter", T(snow_outpost), ("day", "snow", (.92, 1, 1.08))),
    ("BWX-2", "Snowbound Rail Depot", "Beyond the wall · winter", T(snow_outpost), ("dusk", "snow", (.9, .98, 1.1))),
    ("BWX-3", "Whiteout Checkpoint", "Beyond the wall · winter", T(snow_outpost), ("night", "snow", (.9, 1, 1.15))),
    ("BWX-4", "Ochre Hollow", "Beyond the wall · autumn", T(autumn_village), ("day", "none", (1.05, 1, .9))),
    ("BWX-5", "Rustleaf Crossing", "Beyond the wall · autumn", T(autumn_village), ("dusk", "none", (1.1, .95, .85))),
    ("BWX-6", "Ember Lane Settlement", "Beyond the wall · autumn", T(autumn_village), ("dusk", "fog", (1.08, .98, .9))),
]


def catalog():
    locs = {l["id"]: l for l in json.loads((ROOT / "02_WORLD/locations.json").read_text(encoding="utf-8"))}
    dn = {"CR": "Crownline", "SC": "Saint Coil", "LM": "Lantern Mile", "HS": "Halo Stack", "GR": "The Graft", "TI": "Tidehook", "AS": "Ashborough", "BW": "Breakwater"}
    out = []
    for i, (lid, spec) in enumerate(SITES.items()):
        l = locs[lid]
        time, weather, tint = MOOD[lid[:2]]
        if spec[0] in INDOOR:
            weather = "none"
            time = "dark" if spec[0] is station and spec[1] == ("abandoned",) else "night"
        if lid[:2] == "BW" and spec[0] in (seawall, docks):
            weather = "storm"
        out.append({"id": lid, "title": l["name"], "sub": f"{lid} · {dn[lid[:2]]} · {l['public_role']}", "spec": spec,
                    "mood": (time, weather, tint), "district": dn[lid[:2]], "terrain": l["combat_terrain"], "seed": 1000 + i})
    for j, (mid, title, sub, spec, mood) in enumerate(EXTRAS):
        out.append({"id": mid, "title": title, "sub": f"{mid} · {sub}", "spec": spec, "mood": mood, "district": sub.split("·")[-1].strip(),
                    "terrain": "", "seed": 5000 + j})
    return out


def render(entry):
    fn, a, k = entry["spec"]
    time, weather, tint = entry["mood"]
    m = Map(entry["seed"], time, weather, tint)
    fn(m, *a, **k)
    return m.finish(entry["title"], entry["sub"] + f" · 1 sq = {SQUARE_M} m")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        raise SystemExit(2)
    out = Path(argv[1])
    out.mkdir(parents=True, exist_ok=True)
    only = set(argv[argv.index("--only") + 1:]) if "--only" in argv else None
    entries = [e for e in catalog() if not only or e["id"] in only]
    index = []
    for n, e in enumerate(entries, 1):
        fname = f"{n:03d}_{e['id']}_{''.join(c if c.isalnum() else '_' for c in e['title'])[:40].strip('_')}.jpg"
        render(e).save(out / fname, quality=84, optimize=True)
        index.append({"file": fname, "id": e["id"], "title": e["title"], "district": e["district"], "description": e["sub"],
                      "combat_terrain": e["terrain"], "grid": f"{COLS} x {ROWS} squares, {CELL} px per square, 1 square = {SQUARE_M} m",
                      "time": e["mood"][0], "weather": e["mood"][1]})
        print(f"[{n}/{len(entries)}] {fname}", flush=True)
    (out / "INDEX.json").write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Port Meridian Battle Maps", "",
             f"{len(index)} original battle maps generated by `10_TOOLS/battlemap_gen.py` for the Port Meridian setting. "
             "No third-party art is used. Every map is 20 × 30 squares (1000 × 1500 px, 50 px per square), "
             f"and **1 square = {SQUARE_M} m**, so a free 6 m move is 4 squares and a 10 m Sprint is about 7.", "",
             "Site IDs match `02_WORLD/locations.json` and the road network in `02_WORLD/map/`. "
             "A map shows one plausible layout of a site, not sealed canon about it.", "",
             "| # | File | Site | District | Time / weather | Terrain notes |", "|---|---|---|---|---|---|"]
    for n, x in enumerate(index, 1):
        lines.append(f"| {n} | `{x['file']}` | **{x['title']}** (`{x['id']}`) | {x['district']} | {x['time']} / {x['weather']} | {x['combat_terrain']} |")
    (out / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if "--zip" in argv:
        z = out.with_suffix(".zip")
        with zipfile.ZipFile(z, "w", zipfile.ZIP_STORED) as zf:
            for p in sorted(out.iterdir()):
                zf.write(p, f"{out.name}/{p.name}")
        print("zip:", z)


if __name__ == "__main__":
    main(sys.argv)
