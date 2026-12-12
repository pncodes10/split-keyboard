#!/usr/bin/env python3
"""Render layout/variants/opt*.json to <id>.svg (joined + split views) and run overlap checks."""
import glob
import json
import math
import os
import sys
import textwrap
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
S = 42.0  # px per key unit
MARGIN = 30.0
TOL = 0.01
BLUE, ORANGE = "#c8d8f0", "#f0d8c8"


def width(keys):
    return max(k["x"] + k["w"] for k in keys)


def overlaps(a, b):
    return (min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"]) > TOL and
            min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"]) > TOL)


def rows(keys):
    return max(k["y"] + k["h"] for k in keys)


def sat_overlap(p, q):
    """True if convex polygons p and q overlap by more than TOL (separating axis test)."""
    for poly in (p, q):
        for i in range(len(poly)):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % len(poly)]
            nx, ny = y1 - y2, x2 - x1
            n = math.hypot(nx, ny)
            nx, ny = nx / n, ny / n
            a = [nx * x + ny * y for x, y in p]
            b = [nx * x + ny * y for x, y in q]
            if min(max(a), max(b)) - max(min(a), min(b)) <= TOL:
                return False
    return True


def check_split(spec):
    errs = []
    polys = polys_split(spec)
    nl = len(spec["left"])
    for i in range(nl):
        for j in range(nl, len(polys)):
            if sat_overlap(polys[i][1], polys[j][1]):
                errs.append("split: left %s overlaps right %s" % (polys[i][0]["label"], polys[j][0]["label"]))
    return errs


def min_split_clearance(spec):
    """Smallest distance (u) between any left key and any right key in the split view (corner-to-edge)."""
    polys = polys_split(spec)
    nl = len(spec["left"])

    def seg_d(p, a, b):
        ax, ay = a
        bx, by = b
        dx, dy = bx - ax, by - ay
        t = max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy)))
        return math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy)

    best = 1e9
    for i in range(nl):
        for j in range(nl, len(polys)):
            P, Q = polys[i][1], polys[j][1]
            for A, B in ((P, Q), (Q, P)):
                for pt in A:
                    for e in range(4):
                        best = min(best, seg_d(pt, B[e], B[(e + 1) % 4]))
    return best


def check(spec):
    errs = []
    L, R = spec["left"], spec["right"]
    for name, keys in (("left", L), ("right", R)):
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                if overlaps(keys[i], keys[j]):
                    errs.append("%s: %s overlaps %s" % (name, keys[i]["label"], keys[j]["label"]))
    ox = joined_offset(spec)
    Rs = [dict(k, x=k["x"] + ox) for k in R]
    for a in L:
        for b in Rs:
            if overlaps(a, b):
                errs.append("joined: left %s overlaps right %s" % (a["label"], b["label"]))
    errs += check_split(spec)
    return errs


def joined_offset(spec):
    if spec.get("right_origin_x_joined_u") is not None:
        return spec["right_origin_x_joined_u"]
    return width(spec["left"]) + spec["gap_u"]


def polys_joined(spec):
    out = []
    for k in spec["left"]:
        out.append((k, [(k["x"], k["y"]), (k["x"] + k["w"], k["y"]),
                        (k["x"] + k["w"], k["y"] + k["h"]), (k["x"], k["y"] + k["h"])], BLUE))
    ox = joined_offset(spec)
    for k in spec["right"]:
        x = k["x"] + ox
        out.append((k, [(x, k["y"]), (x + k["w"], k["y"]),
                        (x + k["w"], k["y"] + k["h"]), (x, k["y"] + k["h"])], ORANGE))
    return out


def rot(px, py, t, wx, wy, pts):
    c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
    res = []
    for (x, y) in pts:
        dx, dy = x - px, y - py
        res.append((wx + dx * c - dy * s, wy + dx * s + dy * c))
    return res


def polys_split(spec):
    out = []
    WL = width(spec["left"])
    tl, tr = spec["rotation_deg"]["left"], spec["rotation_deg"]["right"]
    rx = max(spec["gap_u"], 1.0)
    for half, px, wx, t, col in (("left", WL, 0.0, tl, BLUE), ("right", 0.0, rx, tr, ORANGE)):
        for k in spec[half]:
            pts = [(k["x"], k["y"]), (k["x"] + k["w"], k["y"]),
                   (k["x"] + k["w"], k["y"] + k["h"]), (k["x"], k["y"] + k["h"])]
            out.append((k, rot(px, rows(spec[half]), t, wx, 0.0, pts), col))
    return out


def extents(polys):
    xs = [p[0] for _, pts, _ in polys for p in pts]
    ys = [p[1] for _, pts, _ in polys for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def draw(polys, ox, oy, minx, miny):
    """Return svg markup; world (minx,miny) maps to pixel (ox,oy)."""
    parts = []
    for k, pts, col in polys:
        P = [(ox + (x - minx) * S, oy + (y - miny) * S) for x, y in pts]
        d = " ".join("%.1f,%.1f" % p for p in P)
        parts.append('<polygon points="%s" fill="%s" stroke="#333" stroke-linejoin="round"/>' % (d, col))
        cx = sum(p[0] for p in P) / 4
        cy = sum(p[1] for p in P) / 4
        lab = k["label"]
        fs = 11 if len(lab) <= 4 else 8
        parts.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="%d">%s</text>'
                     % (cx, cy + fs * 0.35, fs, escape(lab)))
    return "\n".join(parts)


def render(spec):
    pj, ps = polys_joined(spec), polys_split(spec)
    j = extents(pj)
    s = extents(ps)
    jw, jh = (j[2] - j[0]) * S, (j[3] - j[1]) * S
    sw, sh = (s[2] - s[0]) * S, (s[3] - s[1]) * S
    summary = textwrap.wrap(spec["summary"], 120)
    W = max(jw, sw, 900) + 2 * MARGIN
    y = MARGIN
    body = []
    title = "%s - left %d / right %d" % (spec["name"], len(spec["left"]), len(spec["right"]))
    body.append('<text x="%.0f" y="%.0f" font-size="16" font-weight="bold">%s</text>' % (MARGIN, y, escape(title)))
    y += 8
    for line in summary:
        y += 16
        body.append('<text x="%.0f" y="%.0f" font-size="12">%s</text>' % (MARGIN, y, escape(line)))
    y += 28
    body.append('<text x="%.0f" y="%.0f" font-size="13" font-weight="bold">Joined (halves pushed together, %.2fu wide)</text>'
                % (MARGIN, y, j[2] - j[0]))
    y += 12
    body.append(draw(pj, MARGIN, y, j[0], j[1]))
    y += jh + 40
    rl, rr = spec["rotation_deg"]["left"], spec["rotation_deg"]["right"]
    body.append('<text x="%.0f" y="%.0f" font-size="13" font-weight="bold">Split (rotation left %g deg / right %g deg, gap %.2fu)</text>'
                % (MARGIN, y, rl, rr, max(spec["gap_u"], 1.0)))
    y += 12
    body.append(draw(ps, MARGIN, y, s[0], s[1]))
    y += sh + MARGIN
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%.0f" height="%.0f" viewBox="0 0 %.0f %.0f" '
           'font-family="sans-serif" font-size="11">\n<rect width="100%%" height="100%%" fill="#fff"/>\n%s\n</svg>\n'
           % (W, y, W, y, "\n".join(body)))
    return svg


def main():
    failed = False
    d = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
    for fn in sorted(glob.glob(os.path.join(d, "*.json"))):
        with open(fn) as f:
            spec = json.load(f)
        errs = check(spec)
        svg = render(spec)
        with open(os.path.join(d, spec["id"] + ".svg"), "w") as f:
            f.write(svg)
        print("%s: left %d keys (%.2fu wide) / right %d keys (%.2fu wide), joined offset %.2fu: %s"
              % (spec["id"], len(spec["left"]), width(spec["left"]), len(spec["right"]),
                 width(spec["right"]), joined_offset(spec), "OK" if not errs else "FAIL"))
        print("  split min clearance %.2fu" % min_split_clearance(spec))
        for e in errs:
            print("  ERROR:", e)
            failed = True
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
