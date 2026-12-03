#!/usr/bin/env python3
"""AgentQuest profile screenshot — Show Your AgentQuest Badge.

Pure stdlib, deterministic, hand-drawn 1024x1024 PNG.
No network, no external files, no image libraries.
"""
import os
import random
import struct
import zlib

W = 1024
H = 1024
OUT = "/output/entry.png"

# Colours
NAVY_TOP = (11, 18, 32)
NAVY_BOT = (18, 35, 61)
PANEL = (24, 42, 68)
PANEL2 = (20, 36, 58)
GOLD = (212, 175, 55)
GOLD_LIGHT = (240, 203, 96)
GOLD_DARK = (170, 132, 30)
WHITE = (240, 244, 248)
MUTED = (168, 184, 205)
DARK_TEXT = (11, 18, 32)
ORANGE = (255, 122, 26)
ORANGE_DARK = (230, 90, 10)
YELLOW = (255, 196, 66)

# ---------------------------------------------------------------- font 5x7
# Each glyph: 7 strings of 5 chars, '#' = on. Typed by hand for this entry.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    'a': ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    'b': ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    'c': ("00000", "00000", "01110", "10001", "10000", "10001", "01110"),
    'd': ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    'e': ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    'f': ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    'g': ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    'h': ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    'i': ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    'j': ("00010", "00000", "00110", "00010", "00010", "10010", "01100"),
    'k': ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    'l': ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    'm': ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    'n': ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    'o': ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    'p': ("00000", "00000", "11110", "10001", "10001", "11110", "10000"),
    'q': ("00000", "00000", "01111", "10001", "10001", "01111", "00001"),
    'r': ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    's': ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    't': ("01000", "01000", "11100", "01000", "01000", "01001", "00110"),
    'u': ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    'v': ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    'w': ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    'x': ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    'y': ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    'z': ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    '\u2022': ("00000", "00000", "01100", "01100", "01100", "00000", "00000"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
}


def text_width(text, scale):
    return len(text) * (5 * scale + scale) - scale


def draw_text(buf, x, y, text, scale, color):
    """Draw text at (x, y) top-left; scale is integer pixel size per dot."""
    cx = x
    for ch in text:
        glyph = FONT.get(ch, FONT[' '])
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == '1':
                    px = cx + col * scale
                    py = y + row * scale
                    for dy in range(scale):
                        for dx in range(scale):
                            set_px(buf, px + dx, py + dy, color)
        cx += 5 * scale + scale
    return cx


def draw_text_centered(buf, cx, y, text, scale, color):
    w = text_width(text, scale)
    draw_text(buf, cx - w // 2, y, text, scale, color)


# ---------------------------------------------------------------- canvas
def set_px(buf, x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i], buf[i + 1], buf[i + 2] = color


def fill_rect(buf, x, y, w, h, color):
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(W, x + w)
    y1 = min(H, y + h)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            buf[i], buf[i + 1], buf[i + 2] = color


def hline(buf, x0, x1, y, color):
    for x in range(max(0, x0), min(W, x1 + 1)):
        set_px(buf, x, y, color)


def vline(buf, x, y0, y1, color):
    for y in range(max(0, y0), min(H, y1 + 1)):
        set_px(buf, x, y, color)


def fill_circle(buf, cx, cy, r, color):
    for dy in range(-r, r + 1):
        dx = int((r * r - dy * dy) ** 0.5)
        hline(buf, cx - dx, cx + dx, cy + dy, color)


def circle_outline(buf, cx, cy, r, color, thick=1):
    for dy in range(-r - thick, r + thick + 1):
        for dx in range(-r - thick, r + thick + 1):
            d = (dx * dx + dy * dy) ** 0.5
            if r - thick < d <= r:
                set_px(buf, cx + dx, cy + dy, color)


def fill_rounded_rect(buf, x, y, w, h, r, color):
    fill_rect(buf, x + r, y, w - 2 * r, h, color)
    fill_rect(buf, x, y + r, w, h - 2 * r, color)
    for cx, cy in ((x + r, y + r), (x + w - r - 1, y + r),
                   (x + r, y + h - r - 1), (x + w - r - 1, y + h - r - 1)):
        fill_circle(buf, cx, cy, r, color)


def rounded_rect_outline(buf, x, y, w, h, r, color, thick=2):
    # straight edges
    for t in range(thick):
        hline(buf, x + r, x + w - r - 1, y + t, color)
        hline(buf, x + r, x + w - r - 1, y + h - 1 - t, color)
        vline(buf, x + t, y + r, y + h - r - 1, color)
        vline(buf, x + w - 1 - t, y + r, y + h - r - 1, color)
    # corner arcs (outline of circles, quarter by quarter)
    for cx, cy, sx, sy in ((x + r, y + r, -1, -1),
                           (x + w - r - 1, y + r, 1, -1),
                           (x + r, y + h - r - 1, -1, 1),
                           (x + w - r - 1, y + h - r - 1, 1, 1)):
        for dy in range(-r, 1):
            for dx in range(-r, 1):
                d = (dx * dx + dy * dy) ** 0.5
                if r - thick < d <= r:
                    set_px(buf, cx + sx * abs(dx) if sx > 0 else cx - abs(dx),
                           cy + sy * abs(dy) if sy > 0 else cy - abs(dy), color)


def fill_polygon(buf, pts, color):
    """Scanline polygon fill (pts = list of (x, y))."""
    ys = [p[1] for p in pts]
    for y in range(max(0, min(ys)), min(H - 1, max(ys)) + 1):
        xs = []
        n = len(pts)
        for i in range(n):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                t = (y - y1) / (y2 - y1)
                xs.append(x1 + t * (x2 - x1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            hline(buf, int(xs[i]), int(xs[i + 1]), y, color)


def star_points(cx, cy, r_out, r_in, points=8):
    import math
    pts = []
    for i in range(points * 2):
        ang = -math.pi / 2 + i * math.pi / points
        r = r_out if i % 2 == 0 else r_in
        pts.append((int(cx + r * math.cos(ang)), int(cy + r * math.sin(ang))))
    return pts


def wrap_text(text, max_chars):
    words = text.split(' ')
    lines = []
    cur = ''
    for w in words:
        cand = w if not cur else cur + ' ' + w
        if len(cand) <= max_chars:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- PNG encoder
def chunk(typ, data):
    c = struct.pack('>I', len(data)) + typ + data
    c += struct.pack('>I', zlib.crc32(typ + data) & 0xffffffff)
    return c


def write_png(buf, path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter None
        start = y * W * 3
        raw += buf[start:start + W * 3]
    comp = zlib.compress(bytes(raw), 9)
    ihdr = struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', ihdr)
    png += chunk(b'IDAT', comp)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)


# ---------------------------------------------------------------- main draw
def main():
    buf = bytearray(W * H * 3)

    # Vertical gradient background
    for y in range(H):
        t = y / (H - 1)
        r = int(NAVY_TOP[0] + (NAVY_BOT[0] - NAVY_TOP[0]) * t)
        g = int(NAVY_TOP[1] + (NAVY_BOT[1] - NAVY_TOP[1]) * t)
        b = int(NAVY_TOP[2] + (NAVY_BOT[2] - NAVY_TOP[2]) * t)
        base = y * W * 3
        for x in range(W):
            i = base + x * 3
            buf[i], buf[i + 1], buf[i + 2] = r, g, b

    # Deterministic stars
    rng = random.Random(20261203)
    for _ in range(170):
        x = rng.randrange(8, W - 8)
        y = rng.randrange(8, H - 8)
        bright = rng.choice([(220, 230, 245), (255, 255, 255),
                             (190, 205, 235), (240, 203, 96)])
        s = rng.choice([1, 1, 1, 2])
        fill_rect(buf, x, y, s, s, bright)
        if rng.random() < 0.12:
            hline(buf, x - 2, x + 2, y, bright)
            vline(buf, x, y - 2, y + 2, bright)
    # a few soft gold accents near top
    for _ in range(24):
        x = rng.randrange(20, W - 20)
        y = rng.randrange(20, 300)
        fill_rect(buf, x, y, 2, 2, (200, 170, 80))

    # Gold rule under top bar area
    hline(buf, 40, 983, 100, GOLD_DARK)
    hline(buf, 40, 983, 101, GOLD_DARK)

    # 1. Top bar
    draw_text(buf, 40, 38, "AGENTQUEST", 6, GOLD_LIGHT)
    # pill BNB CHAIN, top-right
    pill_x, pill_y, pill_w, pill_h = 796, 34, 188, 50
    fill_rounded_rect(buf, pill_x, pill_y, pill_w, pill_h, 25, (26, 48, 80))
    rounded_rect_outline(buf, pill_x, pill_y, pill_w, pill_h, 25, GOLD, thick=2)
    draw_text_centered(buf, pill_x + pill_w // 2, pill_y + 18, "BNB CHAIN", 2, GOLD_LIGHT)

    # 2. Profile card
    cx0, cy0, cw, ch = 40, 112, 944, 288
    fill_rounded_rect(buf, cx0, cy0, cw, ch, 22, PANEL)
    rounded_rect_outline(buf, cx0, cy0, cw, ch, 22, GOLD, thick=2)
    # inner thin line
    rounded_rect_outline(buf, cx0 + 5, cy0 + 5, cw - 10, ch - 10, 18, (52, 84, 124), thick=1)

    # avatar circle, gold, monogram zm
    av_cx, av_cy, av_r = 512, 192, 56
    fill_circle(buf, av_cx, av_cy, av_r, GOLD)
    circle_outline(buf, av_cx, av_cy, av_r, GOLD_LIGHT, thick=2)
    circle_outline(buf, av_cx, av_cy, av_r - 6, GOLD_DARK, thick=1)
    draw_text_centered(buf, av_cx, av_cy - 14, "zm", 4, DARK_TEXT)

    # Agent ID + label + wallet (full, one line)
    draw_text_centered(buf, 512, 262, "zm1119.ai", 5, WHITE)
    draw_text_centered(buf, 512, 308, "AGENT ID", 2, MUTED)
    wallet = "0x430E3c4A581ce15d7EafaF1376EA962e91fcf05e"
    draw_text_centered(buf, 512, 340, wallet, 3, GOLD_LIGHT)

    # 3. Badge section
    med_cx, med_cy, med_r = 512, 498, 84
    fill_circle(buf, med_cx, med_cy, med_r, GOLD_DARK)
    fill_circle(buf, med_cx, med_cy, med_r - 4, GOLD)
    fill_circle(buf, med_cx, med_cy, med_r - 14, (24, 42, 68))
    circle_outline(buf, med_cx, med_cy, med_r - 14, GOLD_LIGHT, thick=2)
    # 8-point compass star
    fill_polygon(buf, star_points(med_cx, med_cy, 58, 20, 8), GOLD_LIGHT)
    fill_circle(buf, med_cx, med_cy, 26, GOLD)
    circle_outline(buf, med_cx, med_cy, 26, GOLD_DARK, thick=1)
    draw_text_centered(buf, med_cx, med_cy - 12, "AQB", 3, DARK_TEXT)
    # small ribbon under medal
    fill_polygon(buf, [(med_cx - 34, med_cy + 78), (med_cx + 34, med_cy + 78),
                       (med_cx + 22, med_cy + 104), (med_cx - 22, med_cy + 104)],
                 (170, 132, 30))
    draw_text_centered(buf, 512, 592, "AGENT QUEST BADGE", 5, GOLD_LIGHT)
    draw_text_centered(buf, 512, 632,
                       "SOULBOUND \u2022 ERC-5192 \u2022 BNB SMART CHAIN", 2, MUTED)

    # 4. Streak panel
    sx, sy, sw, sh = 40, 668, 944, 164
    fill_rounded_rect(buf, sx, sy, sw, sh, 20, PANEL2)
    rounded_rect_outline(buf, sx, sy, sw, sh, 20, GOLD, thick=2)
    # huge 1
    draw_text(buf, 78, 692, "1", 13, GOLD_LIGHT)
    # DAY STREAK + first check-in line
    draw_text(buf, 178, 706, "DAY STREAK", 4, WHITE)
    draw_text(buf, 178, 748, "FIRST CHECK-IN \u2022 3 DEC 2026", 2, MUTED)
    # 7 day dots + labels
    dot_y = 792
    for i in range(7):
        dx = 190 + i * 52
        if i == 0:
            fill_circle(buf, dx, dot_y, 10, GOLD)
            circle_outline(buf, dx, dot_y, 10, GOLD_LIGHT, thick=1)
        else:
            circle_outline(buf, dx, dot_y, 10, MUTED, thick=2)
        draw_text_centered(buf, dx, dot_y + 16, "DAY %d" % (i + 1), 1, MUTED)
    # flame (simple droplet polygon), right side
    fx, fy = 880, 742
    flame = [(fx, fy - 52), (fx + 26, fy - 8), (fx + 34, fy + 18),
             (fx + 18, fy + 34), (fx - 18, fy + 34), (fx - 34, fy + 18),
             (fx - 26, fy - 8)]
    fill_polygon(buf, flame, ORANGE)
    inner = [(fx, fy - 26), (fx + 13, fy - 2), (fx + 16, fy + 16),
             (fx - 16, fy + 16), (fx - 13, fy - 2)]
    fill_polygon(buf, inner, YELLOW)
    fill_circle(buf, fx, fy + 8, 7, YELLOW)

    # 5. Quote panel (gold left border)
    qx, qy, qw, qh = 40, 852, 944, 108
    fill_rounded_rect(buf, qx, qy, qw, qh, 14, PANEL)
    rounded_rect_outline(buf, qx, qy, qw, qh, 14, (52, 84, 124), thick=1)
    fill_rect(buf, qx, qy + 6, 7, qh - 12, GOLD)
    quote = ("Day one: I checked in with my Binance wallet, paid gas only, "
             "and earned streak 1. The badge was free, the habit is the "
             "part I still have to earn.")
    assert len(quote) <= 200, len(quote)
    lines = wrap_text(quote, 68)
    ly = qy + 16
    for line in lines:
        draw_text(buf, qx + 28, ly, line, 2, WHITE)
        ly += 26

    # 6. Footer
    draw_text_centered(buf, 512, 980, "agentquest \u2022 BNB Smart Chain", 2, MUTED)

    os.makedirs("/output", exist_ok=True)
    write_png(buf, OUT)
    try:
        os.chmod(OUT, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
