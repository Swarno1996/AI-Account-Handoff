"""Draws the three README plates as cyanotype sheets.

  python3 assets/source/draw_plates.py        (needs rsvg-convert and Pillow; writes assets/*.svg and assets/*.jpg)

Reference point and translation table: assets/source/REFERENCES.md.
"""
import math
import os
import subprocess

from PIL import Image

from blueprint_kit import (INK, INK_DIM, STAMP, arc, arrowhead, dashed, dimension, door, ground, hand, hatch, line,
                           poly, rect, stroke, svg, tick, title_block, Rand, fmt)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)


def render(name, w, h, body):
    sv = os.path.join(OUT, name + ".svg")
    png = os.path.join(HERE, name + ".png")
    with open(sv, "w", encoding="utf-8") as fh:
        fh.write(svg(w, h, body))
    subprocess.run(["rsvg-convert", "-w", str(w), "-o", png, sv], check=True)
    Image.open(png).convert("RGB").save(os.path.join(OUT, name + ".jpg"), quality=86, optimize=True, progressive=True)
    os.remove(png)
    os.remove(sv)
    print("drew", name)


# ---------------------------------------------------------------- small furniture, drawn not iconned

def shelves(x, y, s):
    return "\n".join(line((x, y + i * 16), (x + 70, y + i * 16), "%s%d" % (s, i), 1.6, 0.6) for i in range(4)) + "\n" + \
        "\n".join(line((x + 8 + j * 13, y + i * 16 - 11), (x + 8 + j * 13, y + i * 16), "%sb%d%d" % (s, i, j), 2.4, 0.3, taper=0)
                  for i in range(4) for j in range(Rand(s + str(i))().__mul__(4).__int__() + 2))


def bubbles(x, y, s):
    return "\n".join([poly([(x, y), (x + 60, y), (x + 60, y + 28), (x + 18, y + 28), (x + 8, y + 40), (x + 10, y + 28), (x, y + 28), (x, y)], s + "a", 1.8, 0.7),
                      poly([(x + 34, y + 36), (x + 96, y + 36), (x + 96, y + 64), (x + 86, y + 64), (x + 90, y + 76), (x + 76, y + 64), (x + 34, y + 64), (x + 34, y + 36)], s + "b", 1.8, 0.7)])


def books(x, y, s):
    out = []
    for i, (w, h) in enumerate([(14, 58), (12, 50), (16, 62), (11, 46)]):
        out.append(rect(x + i * 19, y + 64 - h, w, h, s + str(i), 1.6, 0.4))
    out.append(poly([(x + 82, y + 64), (x + 104, y + 18), (x + 116, y + 23), (x + 94, y + 64)], s + "lean", 1.6, 0.5))
    return "\n".join(out)


def plug(x, y, s):
    return "\n".join([rect(x, y + 14, 42, 34, s + "body", 1.8, 0.4), line((x + 12, y + 14), (x + 12, y), s + "p1", 2.6, 0.2, taper=0),
                      line((x + 30, y + 14), (x + 30, y), s + "p2", 2.6, 0.2, taper=0),
                      poly([(x + 21, y + 48), (x + 24, y + 70), (x + 60, y + 74), (x + 96, y + 60)], s + "cord", 1.8, 1.4)])


def lists(x, y, s):
    out = [rect(x, y, 64, 74, s + "pg", 1.6, 0.5)]
    for i in range(4):
        out.append(line((x + 10, y + 16 + i * 15), (x + 52 - (i % 2) * 14, y + 16 + i * 15), "%s%d" % (s, i), 1.4, 0.6))
    out.append(arc(x + 104, y + 34, 26, 0, 359, s + "swatch", 1.6))
    out.append(arc(x + 104, y + 34, 12, 0, 359, s + "swatch2", 1.2))
    return "\n".join(out)


def stamp(cx, cy, r, top, bottom, seed, rot=-12):
    out = [arc(cx, cy, r, 0, 359, seed + "o", 2.6, color=STAMP, opacity=0.9), arc(cx, cy, r - 9, 0, 359, seed + "i", 1.4, color=STAMP, opacity=0.9)]
    ts = min(19, r * 1.25 / max(1, len(top)) * 1.6)
    bs = min(13, r * 1.25 / max(1, len(bottom)) * 1.5)
    out.append(hand(cx, cy - 2, top, ts, seed + "t", color=STAMP, anchor="middle", rot=rot))
    out.append(hand(cx, cy + 20, bottom, bs, seed + "b", color=STAMP, anchor="middle", rot=rot, spacing=0.5))
    return '<g opacity="0.92">%s</g>' % "\n".join(out)


# ---------------------------------------------------------------- Plate I

def plate_one():
    W, H = 1600, 1040
    b = [ground(W, H, 11)]
    b.append(hand(84, 118, "AI Account Handoff", 66, "title"))
    b.append(hand(88, 162, "what one AI learned with you, rebuilt in another", 26, "sub", color=INK_DIM))

    G = 730  # ground line
    b.append(line((60, G), (1540, G), "ground", 3.0, 0.8, taper=0.05))
    for i in range(70):
        x = 70 + i * 21
        b.append(line((x, G + 6), (x - 10, G + 18), "earth%d" % i, 1.1, 0.2, taper=0.3, opacity=0.6))

    # building A, the old account, drawn in section
    ax, aw, fh = 96, 560, 128
    floors = [("MEMORY", "CHATS"), ("SKILLS", "MCP + TOOLS"), ("RULES + DESIGNS", "PERSONAL")]
    furn = [(shelves, bubbles), (books, plug), (lists, None)]
    top = G - fh * 3
    b.append(rect(ax, top, aw, fh * 3, "A", 3.2, 1.0))
    b.append(poly([(ax - 14, top), (ax + aw / 2, top - 96), (ax + aw + 14, top)], "Aroof", 3.0, 1.0))
    for f in range(3):
        y = G - fh * (f + 1)
        if f:
            b.append(line((ax, G - fh * f), (ax + aw, G - fh * f), "Af%d" % f, 2.6, 0.8))
        b.append(line((ax + aw / 2, y), (ax + aw / 2, y + fh), "Aw%d" % f, 2.2, 0.6))
        for k in range(2):
            rx = ax + k * aw / 2
            name = floors[f][k]
            if name == "PERSONAL":
                b.append(hatch(rx + 4, y + 4, aw / 2 - 8, fh - 8, "Ahatch", gap=12, width=1.2, opacity=0.8))
                b.append('<rect x="%s" y="%s" width="210" height="62" fill="#1f4a7c" fill-opacity="0.92"/>' % (fmt(rx + 34), fmt(y + 33)))
                b.append(hand(rx + 139, y + 60, "PERSONAL", 22, "Aper", anchor="middle", spacing=2))
                b.append(hand(rx + 139, y + 84, "unticked, it stays here", 16, "Aper2", anchor="middle", color=INK_DIM))
                continue
            b.append(hand(rx + 16, y + 30, name, 20, "Al" + name, spacing=1.5))
            fn = furn[f][k]
            if fn:
                b.append(fn(rx + 150, y + 42, "Afu" + name))
    b.append(hand(ax + aw / 2, G + 52, "BUILDING A", 24, "Acap", anchor="middle", spacing=3))
    b.append(hand(ax + aw / 2, G + 80, "the account you used for a year", 18, "Acap2", anchor="middle", color=INK_DIM))

    # building B, the receiving AI: existing rooms solid, incoming rooms dashed (renovation convention)
    bx, bw = 1010, 500
    btop = G - fh * 3
    b.append(rect(bx, btop, bw, fh * 3, "B", 3.2, 1.0))
    b.append(poly([(bx - 14, btop), (bx + bw / 2, btop - 96), (bx + bw + 14, btop)], "Broof", 3.0, 1.0))
    for f in range(1, 3):
        b.append(line((bx, G - fh * f), (bx + bw, G - fh * f), "Bf%d" % f, 2.6, 0.8))
    b.append(line((bx + bw / 2, btop), (bx + bw / 2, G), "Bw", 2.2, 0.6))
    for f, sub in enumerate(["tools", "projects", "knowledge"]):
        y = G - fh * (f + 1)
        b.append(hand(bx + 18, y + 30, "ITS OWN", 20, "Bown%d" % f, spacing=1.5))
        b.append(hand(bx + 18, y + 56, sub + ", untouched", 16, "Bsub%d" % f, color=INK_DIM))
    # incoming rooms drawn dashed inside B
    for i, (lab, f) in enumerate([("MEMORY", 0), ("SKILLS", 1), ("RULES", 2)]):
        y = G - fh * (f + 1)
        rx = bx + bw / 2 + 22
        for p, q in (((rx, y + 18), (rx + 200, y + 18)), ((rx + 200, y + 18), (rx + 200, y + fh - 18)),
                     ((rx + 200, y + fh - 18), (rx, y + fh - 18)), ((rx, y + fh - 18), (rx, y + 18))):
            b.append(dashed(p, q, "Bd%d%s" % (i, p), 12, 8, 1.8))
        b.append(hand(rx + 100, y + 62, lab, 20, "Bl" + lab, anchor="middle", spacing=1.5))
        b.append(hand(rx + 100, y + 86, "new, added", 15, "Bn" + lab, anchor="middle", color=INK_DIM))
    b.append(hand(bx + bw / 2, G + 52, "BUILDING B", 24, "Bcap", anchor="middle", spacing=3))
    b.append(hand(bx + bw / 2, G + 80, "Claude, ChatGPT, Cursor or your Ollama", 18, "Bcap2", anchor="middle", color=INK_DIM))

    # the sheet that travels between them
    sx, sy, sw, sh = 730, 300, 210, 150
    b.append('<g transform="rotate(-4 %s %s)">' % (sx + sw / 2, sy + sh / 2))
    b.append(rect(sx, sy, sw, sh, "sheet", 2.4, 0.6))
    for i in range(1, 5):
        b.append(line((sx + i * sw / 5, sy + 8), (sx + i * sw / 5, sy + sh - 8), "sg%d" % i, 0.8, 0.3, taper=0, opacity=0.45))
    for i in range(1, 4):
        b.append(line((sx + 8, sy + i * sh / 4), (sx + sw - 8, sy + i * sh / 4), "sgh%d" % i, 0.8, 0.3, taper=0, opacity=0.45))
    nodes = [(sx + 40, sy + 40), (sx + 98, sy + 64), (sx + 60, sy + 108), (sx + 156, sy + 42), (sx + 150, sy + 112)]
    for i, (p, q) in enumerate([(0, 1), (1, 2), (1, 3), (1, 4), (3, 4)]):
        b.append(line(nodes[p], nodes[q], "se%d" % i, 1.4, 0.4))
    for i, (x, y) in enumerate(nodes):
        b.append(arc(x, y, 7, 0, 359, "sn%d" % i, 1.6))
    b.append('</g>')
    b.append(hand(sx + sw / 2, sy + sh + 40, "the blueprint", 24, "bpname", anchor="middle"))
    b.append(hand(sx + sw / 2, sy + sh + 66, "rooms, walls and the log of every change", 15, "bpname2", anchor="middle", color=INK_DIM))

    # route: out of A through the gate, into B
    path_a = [(ax + aw + 18, G - 200), (690, 470), (sx - 14, sy + 110)]
    b.append(poly(path_a, "routeA", 2.4, 2.0))
    b.append(arrowhead(path_a[-2], path_a[-1], "routeAh"))
    path_b = [(sx + sw + 14, sy + 96), (1000, G - fh * 2 - 34), (bx + bw / 2 + 10, G - fh * 2 - 34)]
    b.append(poly(path_b, "routeB", 2.4, 2.0))
    b.append(arrowhead(path_b[-2], path_b[-1], "routeBh"))
    b.append(stamp(838, 590, 58, "VERIFIED", "0 BLOCKED", "stamp", rot=-10))
    b.append(hand(838, 680, "checked at the gate before it enters", 15, "gate2", anchor="middle", color=INK_DIM))

    b.append(title_block(1100, 868, 430, "1 OF 3", "ELEVATION: THE MOVE", "tb1"))
    render("plate-1-the-move", W, H, "\n".join(b))


# ---------------------------------------------------------------- Plate II

def plate_two():
    W, H = 1800, 900
    b = [ground(W, H, 23)]
    b.append(hand(84, 112, "The way through", 54, "t2"))
    b.append(hand(88, 152, "floor plan: five rooms, one command each", 24, "t2s", color=INK_DIM))

    x0, y0, rw, rh = 330, 300, 240, 290
    names = ["HARVEST", "CHECKLIST", "BUILD", "GATE", "EXPORT"]
    cmds = ["harvest", "checklist", "build", "verify", "export"]
    notes = [["reads every AI's", "memory, chats, rules,", "skills and MCP files"],
             ["select boxes; personal", "items start unticked", "and show as counts"],
             ["graph of what was", "learned, plus a log", "of every change"],
             ["secrets, hidden text,", "injections, shell code,", "known CVEs: blocked"],
             ["one sheet, written", "for the AI that", "will receive it"]]
    # outer walls, heavy, with openings for the doors between rooms
    b.append(line((x0, y0), (x0 + rw * 5, y0), "wt", 6.0, 1.0, taper=0.02))
    b.append(line((x0, y0 + rh), (x0 + rw * 5, y0 + rh), "wb", 6.0, 1.0, taper=0.02))
    b.append(line((x0, y0), (x0, y0 + rh), "wl", 6.0, 1.0, taper=0.02))
    b.append(line((x0 + rw * 5, y0), (x0 + rw * 5, y0 + rh), "wr", 6.0, 1.0, taper=0.02))
    for i in range(1, 5):
        x = x0 + rw * i
        b.append(line((x, y0), (x, y0 + 150), "p%da" % i, 3.4, 0.6, taper=0.03))
        b.append(line((x, y0 + 210), (x, y0 + rh), "p%db" % i, 3.4, 0.6, taper=0.03))
        b.append(door(x, y0 + 152, 56, "d%d" % i))
    for i, n in enumerate(names):
        cx = x0 + rw * i + rw / 2
        b.append(hand(cx - 100, y0 + 44, str(i + 1), 26, "num%d" % i, color=INK_DIM))
        b.append(hand(cx, y0 + 46, n, 26, "rn" + n, anchor="middle", spacing=2.5))
        for j, t in enumerate(notes[i]):
            b.append(hand(cx, y0 + rh + 46 + j * 24, t, 17, "nt%d%d" % (i, j), anchor="middle", color=INK_DIM))
        b.append(dimension(x0 + rw * i + 6, x0 + rw * (i + 1) - 6, y0 - 46, cmds[i], "dim%d" % i, 22))
    b.append(hand(x0 + rw * 2.5, y0 - 104, "python3 scripts/handoff.py  . . .", 20, "dimt", anchor="middle", color=INK_DIM))

    # room furniture
    # harvest: an intake of crates
    for i in range(3):
        b.append(rect(x0 + 48 + i * 56, y0 + 150 + (i % 2) * 22, 44, 40, "cr%d" % i, 1.8, 0.4))
        b.append(line((x0 + 48 + i * 56, y0 + 150 + (i % 2) * 22), (x0 + 92 + i * 56, y0 + 190 + (i % 2) * 22), "crx%d" % i, 1.0, 0.3, opacity=0.6))
    # checklist: boxes, one hatched
    cx = x0 + rw + 56
    for i in range(4):
        y = y0 + 96 + i * 42
        b.append(rect(cx, y, 24, 24, "cb%d" % i, 1.8, 0.3))
        if i == 3:
            b.append(hatch(cx + 2, y + 2, 20, 20, "cbh", gap=6, width=1.0))
            b.append(hand(cx + 40, y + 20, "personal", 18, "cbl3", color=INK_DIM))
        else:
            b.append(poly([(cx + 4, y + 12), (cx + 10, y + 20), (cx + 26, y - 4)], "ck%d" % i, 2.4, 0.3, taper=0.3))
            b.append(line((cx + 40, y + 14), (cx + 40 + [110, 80, 96][i], y + 14), "cbl%d" % i, 1.4, 0.6))
    # build: drafting table with a small graph
    gx, gy = x0 + rw * 2 + 50, y0 + 110
    b.append(rect(gx - 14, gy - 20, 168, 120, "table", 2.0, 0.5))
    pts = [(gx + 10, gy + 10), (gx + 64, gy + 34), (gx + 28, gy + 74), (gx + 120, gy + 14), (gx + 118, gy + 80)]
    for i, (p, q) in enumerate([(0, 1), (1, 2), (1, 3), (1, 4), (3, 4)]):
        b.append(line(pts[p], pts[q], "ge%d" % i, 1.4, 0.4))
    for i, (x, y) in enumerate(pts):
        b.append(arc(x, y, 6, 0, 359, "gn%d" % i, 1.6))
    for i in range(3):
        b.append(line((gx, gy + 118 + i * 14), (gx + 100 - i * 20, gy + 118 + i * 14), "lg%d" % i, 1.2, 0.5, opacity=0.8))
    # gate: a barrier and the stamp
    tx = x0 + rw * 3 + rw / 2
    b.append(line((tx - 70, y0 + 232), (tx + 70, y0 + 232), "bar", 3.0, 0.4, taper=0))
    for i in range(7):
        b.append(line((tx - 66 + i * 20, y0 + 226), (tx - 56 + i * 20, y0 + 238), "barh%d" % i, 1.6, 0.2, taper=0))
    b.append(arc(tx - 70, y0 + 232, 8, 0, 359, "post", 2.0))
    b.append(stamp(tx + 10, y0 + 112, 50, "PASSED", "or stopped", "st2", rot=8))
    # export: five bays on the right wall, each with a destination
    ex = x0 + rw * 5
    dests = ["Claude", "ChatGPT", "Cursor", "Ollama", "AGENTS.md"]
    for i, d in enumerate(dests):
        y = y0 + 34 + i * 54
        b.append(line((ex - 26, y), (ex + 70, y), "ex%d" % i, 2.0, 1.0))
        b.append(arrowhead((ex, y), (ex + 70, y), "exh%d" % i, 12))
        b.append(hand(ex + 84, y + 7, d, 22, "exl" + d))
    # export: the finished sheet on its way out
    fx, fy = x0 + rw * 4 + 56, y0 + 110
    b.append(poly([(fx, fy), (fx + 96, fy), (fx + 122, fy + 26), (fx + 122, fy + 130), (fx, fy + 130), (fx, fy)], "fsheet", 2.0, 0.5))
    b.append(poly([(fx + 96, fy), (fx + 96, fy + 26), (fx + 122, fy + 26)], "ffold", 1.4, 0.3))
    for i in range(5):
        b.append(line((fx + 14, fy + 44 + i * 16), (fx + 104 - (i % 3) * 18, fy + 44 + i * 16), "fl%d" % i, 1.2, 0.5, opacity=0.8))
    b.append(hand(fx + 61, fy + 158, ".blueprint.md", 16, "fname", anchor="middle", color=INK_DIM))
    # sources coming in on the left
    srcs = ["Claude memory", "ChatGPT export", "Cursor rules", "MCP configs", "skills", "Modelfiles"]
    for i, s in enumerate(srcs):
        y = y0 + 30 + i * 46
        b.append(hand(x0 - 40, y + 7, s, 20, "src" + s, anchor="end"))
        b.append(line((x0 - 32, y), (x0 + 30, y + (150 - (y - y0)) * 0.25), "sa%d" % i, 1.8, 1.2))
        b.append(arrowhead((x0 - 32, y), (x0 + 30, y + (150 - (y - y0)) * 0.25), "sah%d" % i, 11))

    b.append(hand(x0 + rw * 3.5, y0 + rh + 132, "stopped here: a poisoned skill, a vulnerable mcp-remote pin", 16, "stopnote", anchor="middle", color=STAMP))
    b.append(title_block(1280, 730, 430, "2 OF 3", "PLAN: THE PIPELINE", "tb2"))
    render("plate-2-the-way-through", W, H, "\n".join(b))


# ---------------------------------------------------------------- Plate III

def plate_three():
    W, H = 1800, 860
    b = [ground(W, H, 37)]
    b.append(hand(84, 112, "Renovation, never demolition", 54, "t3"))
    b.append(hand(88, 152, "how a blueprint is merged into the AI that receives it", 24, "t3s", color=INK_DIM))

    # plan of building B
    x0, y0 = 110, 230
    # existing rooms: solid poche walls
    def solid_room(x, y, w, h, s, label, sub):
        out = []
        for (p, q) in (((x, y), (x + w, y)), ((x + w, y), (x + w, y + h)), ((x + w, y + h), (x, y + h)), ((x, y + h), (x, y))):
            out.append(line(p, q, s + str(p), 7.0, 0.6, taper=0.02))
        out.append(hand(x + w / 2, y + h / 2 - 4, label, 22, s + "l", anchor="middle", spacing=1.5))
        out.append(hand(x + w / 2, y + h / 2 + 22, sub, 15, s + "s", anchor="middle", color=INK_DIM))
        return "\n".join(out)

    def new_room(x, y, w, h, s, label, sub):
        out = [rect(x, y, w, h, s, 1.8, 0.6)]
        out.append(hand(x + w / 2, y + h / 2 - 4, label, 22, s + "l", anchor="middle", spacing=1.5))
        out.append(hand(x + w / 2, y + h / 2 + 22, sub, 15, s + "s", anchor="middle", color=INK_DIM))
        return "\n".join(out)

    b.append(solid_room(x0, y0, 280, 200, "e1", "HUBSPOT NOTES", "already known"))
    b.append(solid_room(x0 + 280, y0, 260, 200, "e2", "WORKING RULES", "already known"))
    b.append(new_room(x0 + 540, y0, 260, 200, "n1", "N8N CASEBOOK", "new: added, with its source"))
    b.append(new_room(x0, y0 + 200, 280, 180, "n2", "SKILLS", "new: added"))
    # same id: ghost outline over an existing room
    b.append(solid_room(x0 + 280, y0 + 200, 260, 180, "e3", "DESIGN TASTE", "same id arrived: skipped"))
    for (p, q) in (((x0 + 300, y0 + 216), (x0 + 520, y0 + 216)), ((x0 + 520, y0 + 216), (x0 + 520, y0 + 364)),
                   ((x0 + 520, y0 + 364), (x0 + 300, y0 + 364)), ((x0 + 300, y0 + 364), (x0 + 300, y0 + 216))):
        b.append(dashed(p, q, "gh" + str(p), 5, 6, 1.5, opacity=0.85))
    # conflict: new wall drawn beside the existing room, both kept
    b.append(solid_room(x0 + 540, y0 + 200, 260, 180, "e4", "LANGDOCK LIMITS", "yours, kept current"))
    b.append(new_room(x0 + 820, y0 + 200, 210, 180, "c1", "LANGDOCK", "imported, beside it"))
    b.append(stamp(x0 + 925, y0 + 120, 52, "YOU", "DECIDE", "st3", rot=-8))
    b.append(line((x0 + 925, y0 + 172), (x0 + 925, y0 + 210), "cl", 1.6, 0.4))

    # legend on the right
    lx, ly = 1250, 250
    b.append(hand(lx, ly - 30, "LEGEND", 24, "lg", spacing=3))
    rows = [("solid", "existing", "kept exactly as it is"),
            ("thin", "new", "added, with where it came from"),
            ("ghost", "same id", "already there, skipped"),
            ("beside", "conflict", "both kept, you choose"),
            ("cross", "demolish", "never: nothing is overwritten")]
    for i, (kind, name, what) in enumerate(rows):
        y = ly + i * 74
        sx = lx
        if kind == "solid":
            b.append(line((sx, y + 18), (sx + 70, y + 18), "lgs", 8.0, 0.4, taper=0.02))
        elif kind == "thin":
            b.append(line((sx, y + 18), (sx + 70, y + 18), "lgt", 2.0, 0.6))
        elif kind == "ghost":
            b.append(dashed((sx, y + 18), (sx + 70, y + 18), "lgg", 5, 6, 2.0))
        elif kind == "beside":
            b.append(line((sx, y + 12), (sx + 70, y + 12), "lgb1", 7.0, 0.4, taper=0.02))
            b.append(line((sx, y + 28), (sx + 70, y + 28), "lgb2", 2.0, 0.5))
        else:
            b.append(dashed((sx, y + 18), (sx + 70, y + 18), "lgx", 12, 8, 2.0, opacity=0.7))
            b.append(line((sx + 14, y + 2), (sx + 56, y + 34), "lgx1", 2.4, 0.4, color=STAMP))
            b.append(line((sx + 56, y + 2), (sx + 14, y + 34), "lgx2", 2.4, 0.4, color=STAMP))
        b.append(hand(sx + 96, y + 16, name.upper(), 21, "lgn" + name, spacing=1.5))
        b.append(hand(sx + 96, y + 40, what, 16, "lgw" + name, color=INK_DIM))

    b.append(hand(x0, y0 + 440, "every node has an id made from what it says, so the same knowledge from two accounts", 17, "id1", color=INK_DIM))
    b.append(hand(x0, y0 + 466, "lands on the same spot: merged, not duplicated. the log records each change in order.", 17, "id2", color=INK_DIM))
    b.append(title_block(1280, 690, 430, "3 OF 3", "LEGEND: THE MERGE", "tb3"))
    render("plate-3-renovation", W, H, "\n".join(b))


if __name__ == "__main__":
    plate_one()
    plate_two()
    plate_three()
