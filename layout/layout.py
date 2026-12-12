#!/usr/bin/env python3
"""Generator for the split 60% keyboard ("s1 Stock 60"; positions come from variants/60/s1.json).

Run:  python3 layout/layout.py     (writes keys.json, kle-full.json, preview.svg next to this file)
Python 3 stdlib only.
"""
import json
import os

U = 19.05  # mm per key unit

SPEC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "variants", "60", "s1.json")  # single source of truth

# nice!nano rows R0..R4 and columns C0..C7 (D10/D16 are NFC pins and are avoided).
ROW_PINS = ["D21", "D20", "D19", "D18", "D15"]
ROW_NRF = ["P0.31", "P0.29", "P0.02", "P1.15", "P1.13"]
COL_PINS = ["D1", "D0", "D2", "D3", "D4", "D5", "D6", "D7"]
COL_NRF = ["P0.06", "P0.08", "P0.17", "P0.20", "P0.22", "P0.24", "P1.00", "P0.11"]
NROWS = 5

# KiCad stock footprints (Button_Switch_Keyboard.pretty); every size in s1 exists there.
SWITCH_FP = {1: "SW_Cherry_MX_1.00u_PCB", 1.25: "SW_Cherry_MX_1.25u_PCB", 1.5: "SW_Cherry_MX_1.50u_PCB",
             1.75: "SW_Cherry_MX_1.75u_PCB", 2: "SW_Cherry_MX_2.00u_PCB", 2.25: "SW_Cherry_MX_2.25u_PCB",
             2.75: "SW_Cherry_MX_2.75u_PCB"}


def load_spec():
    with open(SPEC) as f:
        return json.load(f)


def build():
    spec = load_spec()
    ox = spec["right_origin_x_joined_u"]
    keys = []
    for half in ("left", "right"):
        off = 0 if half == "left" else ox
        counters = {}
        for k in sorted(spec[half], key=lambda k: (k["y"], k["x"])):
            r, w = int(k["y"]), k["w"]
            c = counters.get(r, 0)
            counters[r] = c + 1
            x = k["x"] + off  # joined coordinates
            keys.append({
                "label": k["label"], "half": half, "row": r, "col": c,
                "x_u": x, "y_u": r, "width_u": w, "local_x_u": k["x"],
                "center_x_mm": round((x + w / 2) * U, 3), "center_y_mm": round((r + 0.5) * U, 3),
                "switch_footprint": SWITCH_FP[w],
                "needs_stabilizer": w >= 2,
                "row_net": f"ROW{r}", "col_net": f"COL{c}",
                "row_pin": ROW_PINS[r], "row_nrf": ROW_NRF[r],
                "col_pin": COL_PINS[c], "col_nrf": COL_NRF[c],
            })
    return keys


def check(keys):
    left = [k for k in keys if k["half"] == "left"]
    right = [k for k in keys if k["half"] == "right"]
    assert len(left) == 30, len(left)
    assert len(right) == 33, len(right)
    for r in range(NROWS):
        rk = sorted((k for k in keys if k["row"] == r), key=lambda k: k["x_u"])
        for a, b in zip(rk, rk[1:]):
            assert a["x_u"] + a["width_u"] <= b["x_u"] + 1e-9, ("overlap", a["label"], b["label"])
        assert abs(max(k["x_u"] + k["width_u"] for k in rk) - 15) < 1e-9, ("row not 15u", r)
        l = [k for k in left if k["row"] == r]
        rr = [k for k in right if k["row"] == r]
        # halves must butt together exactly at the cut
        assert abs(max(k["x_u"] + k["width_u"] for k in l) - min(k["x_u"] for k in rr)) < 1e-9, ("cut gap", r)
    for name, ks, maxc in (("left", left, 7), ("right", right, 8)):
        seen = {(k["row"], k["col"]) for k in ks}
        assert len(seen) == len(ks), name + " matrix collision"
        assert max(k["col"] for k in ks) + 1 <= maxc, name + " too many columns"
    return {"left": len(left), "right": len(right),
            "left_cols": max(k["col"] for k in left) + 1, "right_cols": max(k["col"] for k in right) + 1,
            "left_width_u": max(k["x_u"] + k["width_u"] for k in left),
            "right_width_u": 15 - min(k["x_u"] for k in right),
            "stabilizers": sorted((k["half"], k["label"], k["width_u"]) for k in keys if k["needs_stabilizer"])}


def kle(keys):
    out = []
    for r in range(NROWS):
        row, cur = [], 0.0
        for k in sorted((k for k in keys if k["row"] == r), key=lambda k: k["x_u"]):
            props = {}
            if abs(k["x_u"] - cur) > 1e-9:
                props["x"] = round(k["x_u"] - cur, 4)
            if k["width_u"] != 1:
                props["w"] = k["width_u"]
            props["c"] = "#c8d8f0" if k["half"] == "left" else "#f0d8c8"
            row.append(props)
            row.append(k["label"])
            cur = k["x_u"] + k["width_u"]
        out.append(row)
    return out


def svg(keys, s=44, gap=1.2):
    # right half is shifted by `gap` units so the halves are shown apart; the dashed line is the cut.
    cut = {r: max(k["x_u"] + k["width_u"] for k in keys if k["row"] == r and k["half"] == "left")
           for r in range(NROWS)}
    W, H = (15 + gap) * s + 20, NROWS * s + 50
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H}" viewBox="0 0 {W:.0f} {H}" '
         f'font-family="sans-serif" font-size="11">',
         '<rect width="100%" height="100%" fill="#fff"/>',
         '<text x="10" y="16" font-size="13">Split 60% (s1) - left (blue, 30 keys) / right (orange, 33 keys); dashed = cut line</text>']
    ox, oy = 10, 30
    for k in keys:
        sx = k["x_u"] + (gap if k["half"] == "right" else 0)
        x, y, w = ox + sx * s + 1, oy + k["row"] * s + 1, k["width_u"] * s - 2
        fill = "#c8d8f0" if k["half"] == "left" else "#f0d8c8"
        o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{s - 2}" rx="4" fill="{fill}" stroke="#333"/>')
        lab = k["label"].replace("&", "&amp;").replace("<", "&lt;")
        fs = 11 if len(lab) < 6 else 8
        o.append(f'<text x="{x + w / 2:.1f}" y="{y + s / 2 + 3:.1f}" text-anchor="middle" font-size="{fs}">{lab}</text>')
    pts = []
    for r in range(NROWS):
        xl = ox + (cut[r] + gap / 2) * s
        pts += [(xl, oy + r * s), (xl, oy + (r + 1) * s)]
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    o.append(f'<path d="{d}" fill="none" stroke="#c00" stroke-width="1.5" stroke-dasharray="5,3"/>')
    o.append('</svg>')
    return "\n".join(o)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    keys = build()
    summary = check(keys)
    with open(os.path.join(here, "keys.json"), "w") as f:
        json.dump({"unit_mm": U, "keys": keys}, f, indent=1)
    with open(os.path.join(here, "kle-full.json"), "w") as f:
        json.dump(kle(keys), f)
    with open(os.path.join(here, "preview.svg"), "w") as f:
        f.write(svg(keys))
    print("OK", json.dumps(summary))


if __name__ == "__main__":
    main()
