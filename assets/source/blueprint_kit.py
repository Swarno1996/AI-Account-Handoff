"""Pen kit for cyanotype plates: pressure strokes, hatching, door swings, dimension lines, hand lettering.

Adapted from the Design Atlas ink kit (github.com/Swarno1996/Design-Atlas, assets/source/inkkit.py).
Deterministic: the same seed text always draws the same line.
Lettering: Architects Daughter (SIL Open Font License, github.com/google/fonts/tree/main/ofl/architectsdaughter).
"""
import hashlib
import math
import os

from PIL import ImageFont

INK = "#eef3f8"          # chalk white of a blueprint line
INK_DIM = "#b9cbe0"
GROUND = "#1f4a7c"       # Prussian blue
GROUND_DEEP = "#14345c"
STAMP = "#f2c46b"        # the inspector's stamp, the only warm colour
FONT_FILE = os.environ.get("HAND_FONT", os.path.expanduser("~/.fonts/ArchitectsDaughter-Regular.ttf"))
FAMILY = "Architects Daughter"


class Rand:
    def __init__(self, seed):
        self.state = int(hashlib.sha1(str(seed).encode()).hexdigest()[:12], 16)

    def __call__(self):
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.state >> 11) / float(1 << 53)

    def uni(self, a, b):
        return a + (b - a) * self()


def harmonics(seed, n=6, decay=1.3):
    r = Rand(seed)
    return [(k, r.uni(0, 2 * math.pi), 1.0 / (k ** decay)) for k in range(2, 2 + n)]


def noise(h, t):
    return sum(a * math.sin(k * t + p) for k, p, a in h)


def fmt(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def path_d(pts, close=False):
    return "M" + " L".join(fmt(x) + "," + fmt(y) for x, y in pts) + (" Z" if close else "")


def jitter(pts, amp, seed, steps=6):
    out, h = [], harmonics(seed, 4, 1.1)
    seg = [math.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(pts, pts[1:])]
    total, s = sum(seg) or 1, 0.0
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
        L = seg[i] or 1
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        n = max(2, int(L / steps))
        for j in range(n):
            t = j / n
            off = amp * noise(h, (s + L * t) / total * 2 * math.pi * 1.7)
            out.append((x0 + (x1 - x0) * t + nx * off, y0 + (y1 - y0) * t + ny * off))
        s += L
    out.append(pts[-1])
    return out


def stroke(pts, width, seed, color=INK, taper=0.2, pressure=0.3, opacity=1.0):
    h = harmonics(str(seed) + "w", 3, 1.0)
    n = len(pts)
    left, right = [], []
    for i in range(n):
        x, y = pts[i]
        xa, ya = pts[max(0, i - 1)]
        xb, yb = pts[min(n - 1, i + 1)]
        L = math.hypot(xb - xa, yb - ya) or 1
        nx, ny = -(yb - ya) / L, (xb - xa) / L
        t = i / max(1, n - 1)
        end = 1.0
        if taper:
            end = 0.3 + 0.7 * max(0.0, min(1.0, t / taper, (1 - t) / taper)) ** 0.6
        w = width * (1 + pressure * noise(h, t * 9)) * end / 2
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    op = "" if opacity >= 1 else ' fill-opacity="%s"' % fmt(opacity)
    return '<path d="%s" fill="%s"%s/>' % (path_d(left + right[::-1], True), color, op)


def line(p, q, seed, w=2.2, amp=0.9, **kw):
    return stroke(jitter([p, q], amp, seed), w, seed, **kw)


def poly(pts, seed, w=2.2, amp=0.9, **kw):
    return stroke(jitter(pts, amp, seed), w, seed, **kw)


def rect(x, y, w, h, seed, width=2.4, amp=0.8, **kw):
    """Four separate pen strokes that overshoot the corners slightly, as a draughtsman draws a box."""
    o = 5
    return "\n".join([
        line((x - o, y), (x + w + o * 0.6, y), seed + "t", width, amp, **kw),
        line((x + w, y - o * 0.6), (x + w, y + h + o), seed + "r", width, amp, **kw),
        line((x + w + o * 0.4, y + h), (x - o, y + h), seed + "b", width, amp, **kw),
        line((x, y + h + o * 0.5), (x, y - o), seed + "l", width, amp, **kw),
    ])


def dashed(p, q, seed, on=14, off=9, w=2.0, **kw):
    (x0, y0), (x1, y1) = p, q
    L = math.hypot(x1 - x0, y1 - y0) or 1
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    out, s, k = [], 0.0, 0
    while s < L:
        e = min(L, s + on)
        out.append(line((x0 + ux * s, y0 + uy * s), (x0 + ux * e, y0 + uy * e), "%s%d" % (seed, k), w, 0.4, taper=0.35, **kw))
        s, k = e + off, k + 1
    return "\n".join(out)


_clip = [0]


def hatch(x, y, w, h, seed, gap=11, width=1.3, **kw):
    """45 degree section hatching clipped to a rectangle: the drawing convention for 'not in this contract'."""
    _clip[0] += 1
    cid = "hc%d" % _clip[0]
    out, k, c = [], 0, -h
    while c < w:
        out.append(line((x + c, y + h), (x + c + h, y), "%s%d" % (seed, k), width, 0.5, taper=0.25, **kw))
        c += gap
        k += 1
    return '<clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s"/></clipPath><g clip-path="url(#%s)">%s</g>' % (
        cid, fmt(x), fmt(y), fmt(w), fmt(h), cid, "\n".join(out))


def arc(cx, cy, r, a0, a1, seed, w=1.6, **kw):
    n = max(8, int(abs(a1 - a0) / 4))
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return poly(pts, seed, w, 0.4, **kw)


def door(x, y, size, seed):
    """Plan symbol for a door in a vertical wall at x, opening at y: the leaf stands open into the next room
    and a thin arc shows the swing back to the closed position."""
    leaf = line((x, y), (x + size, y), seed + "leaf", 2.2, 0.3, taper=0.1)
    return leaf + "\n" + arc(x, y, size, 0, 90, seed + "arc", 1.1, opacity=0.7)


def arrowhead(p, q, seed, size=14, w=2.2, **kw):
    (x0, y0), (x1, y1) = p, q
    a = math.atan2(y1 - y0, x1 - x0)
    l = (x1 - size * math.cos(a - 0.42), y1 - size * math.sin(a - 0.42))
    r = (x1 - size * math.cos(a + 0.42), y1 - size * math.sin(a + 0.42))
    return poly([l, (x1, y1), r], seed, w, 0.3, taper=0.3, **kw)


def tick(x, y, seed, s=10):
    """Architectural dimension tick: a short 45 degree slash."""
    return line((x - s * 0.6, y + s * 0.6), (x + s * 0.6, y - s * 0.6), seed, 2.0, 0.2, taper=0)


def dimension(x0, x1, y, label, seed, size=19, below=False):
    out = [line((x0, y), (x1, y), seed + "d", 1.4, 0.4), tick(x0, y, seed + "a"), tick(x1, y, seed + "b"),
           line((x0, y - 12), (x0, y + 12), seed + "e0", 1.0, 0.2, taper=0), line((x1, y - 12), (x1, y + 12), seed + "e1", 1.0, 0.2, taper=0)]
    out.append(hand((x0 + x1) / 2, y + (26 if below else -10), label, size, seed + "l", anchor="middle"))
    return "\n".join(out)


_font = {}


def font(size):
    if size not in _font:
        _font[size] = ImageFont.truetype(FONT_FILE, size)
    return _font[size]


def width_of(s, size, spacing=0):
    return font(size).getlength(s) + spacing * max(0, len(s) - 1)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def hand(x, y, s, size, seed, color=INK, anchor="start", spacing=0.0, opacity=1.0, rot=0.0):
    """Lettering placed glyph by glyph with a small wobble in baseline and angle, as a hand letters a drawing."""
    r = Rand(str(seed) + s)
    total = width_of(s, size, spacing)
    x0 = x - total / 2 if anchor == "middle" else (x - total if anchor == "end" else x)
    out, pos = [], 0.0
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    op = "" if opacity >= 1 else ' fill-opacity="%s"' % fmt(opacity)
    for ch in s:
        w = font(size).getlength(ch)
        if ch.strip():
            gx, gy = x0 + pos * ca, y + pos * sa
            dy = r.uni(-0.06, 0.06) * size
            ang = rot + r.uni(-3.2, 3.2)
            out.append('<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s"%s transform="rotate(%s %s %s)">%s</text>'
                       % (fmt(gx), fmt(gy + dy), FAMILY, fmt(size * r.uni(0.97, 1.03)), color, op, fmt(ang), fmt(gx), fmt(gy), esc(ch)))
        pos += w + spacing
    return "\n".join(out)


def ground(w, h, seed=3):
    """Cyanotype sheet: uneven exposure, paper fibre, and the brushed edge where the coating stops."""
    r = Rand(seed)
    blots = "".join('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" fill-opacity="%s" filter="url(#soft)"/>'
                    % (fmt(r.uni(0, w)), fmt(r.uni(0, h)), fmt(r.uni(60, 260)), fmt(r.uni(40, 160)),
                       GROUND_DEEP if r() < 0.6 else "#2f5f95", fmt(r.uni(0.18, 0.42))) for _ in range(26))
    # brush edge: a rough outline inset from the sheet, outside it the paper shows
    m = 26
    pts = []
    hh = harmonics(str(seed) + "edge", 9, 0.9)
    perim = [(m, m), (w - m, m), (w - m, h - m), (m, h - m), (m, m)]
    edge = jitter(perim, 7, str(seed) + "edge", 5)
    return f"""
<defs>
  <filter id="fibre" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.85 0.32" numOctaves="3" seed="{seed}"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.85  0 0 0 0 0.9  0 0 0 0 1  0 0 0 0.35 -0.08"/>
  </filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="2.2" numOctaves="1" seed="{seed + 4}"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 0.05  0 0 0 0 0.15  0 0 0 0.5 -0.15"/>
  </filter>
  <filter id="soft"><feGaussianBlur stdDeviation="40"/></filter>
  <filter id="brush" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency="0.035 0.6" numOctaves="2" seed="{seed + 9}" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="26"/>
  </filter>
  <radialGradient id="vig" cx="50%" cy="48%" r="72%">
    <stop offset="0.6" stop-color="#0b2240" stop-opacity="0"/>
    <stop offset="1" stop-color="#0b2240" stop-opacity="0.45"/>
  </radialGradient>
  <clipPath id="sheet"><path d="{path_d(edge, True)}" filter="url(#brush)"/></clipPath>
</defs>
<rect width="{w}" height="{h}" fill="#e9e4d6"/>
<rect width="{w}" height="{h}" filter="url(#fibre)" opacity="0.4"/>
<g filter="url(#brush)"><path d="{path_d(edge, True)}" fill="{GROUND}"/></g>
<g clip-path="url(#sheet)">
{blots}
<rect width="{w}" height="{h}" filter="url(#fibre)" opacity="0.22"/>
<rect width="{w}" height="{h}" filter="url(#grain)" opacity="0.8"/>
<rect width="{w}" height="{h}" fill="url(#vig)"/>
</g>
"""


def title_block(x, y, w, sheet, title, seed):
    """The box in the corner of every architectural sheet."""
    rows = [("PROJECT", "AI ACCOUNT HANDOFF"), ("SHEET", sheet), ("DRAWING", title), ("SCALE", "ONE ACCOUNT  :  ONE BLUEPRINT")]
    rh = 34
    out = [rect(x, y, w, rh * len(rows), seed + "tb", 2.0, 0.5)]
    for i, (k, v) in enumerate(rows):
        yy = y + rh * i
        if i:
            out.append(line((x, yy), (x + w, yy), seed + "r%d" % i, 1.2, 0.3, taper=0))
        out.append(hand(x + 12, yy + 23, k, 13, seed + k, color=INK_DIM, spacing=1.5))
        out.append(hand(x + 118, yy + 24, v, 17, seed + v, spacing=0.6))
    out.append(line((x + 106, y), (x + 106, y + rh * len(rows)), seed + "col", 1.2, 0.3, taper=0))
    return "\n".join(out)


def svg(w, h, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">\n%s\n</svg>\n' % (w, h, w, h, body))
