#!/usr/bin/env python3
"""Layout data + generator for the 75% split keyboard (82 keys, 83 positions).

Run:  python3 layout/layout.py     (writes keys.json, kle-full.json, preview.svg next to this file)
Python 3 stdlib only.
"""
import json
import os

U = 19.05  # mm per key unit

# (label, x in u, width in u) per row; row index = y in u.
ROWS = [
    [("Esc", 0, 1), ("F1", 1.5, 1), ("F2", 2.5, 1), ("F3", 3.5, 1), ("F4", 4.5, 1),
     ("F5", 6, 1), ("F6", 7, 1), ("F7", 8, 1), ("F8", 9, 1),
     ("F9", 10.5, 1), ("F10", 11.5, 1), ("F11", 12.5, 1), ("F12", 13.5, 1), ("Del", 15, 1)],
    [(c, i, 1) for i, c in enumerate("` 1 2 3 4 5 6 7 8 9 0 - =".split())]
    + [("Backspace", 13, 2), ("PgUp", 15, 1)],
    [("Tab", 0, 1.5)] + [(c, 1.5 + i, 1) for i, c in enumerate("Q W E R T Y U I O P [ ]".split())]
    + [("\\", 13.5, 1.5), ("PgDn", 15, 1)],
    [("Caps", 0, 1.75)] + [(c, 1.75 + i, 1) for i, c in enumerate("A S D F G H J K L ; '".split())]
    + [("Enter", 12.75, 2.25), ("Home", 15, 1)],
    [("LShift", 0, 2.25)] + [(c, 2.25 + i, 1) for i, c in enumerate("Z X C V B N M , . /".split())]
    + [("RShift", 12.25, 1.75), ("Up", 14, 1), ("End", 15, 1)],
    [("LCtrl", 0, 1.25), ("Win", 1.25, 1.25), ("LAlt", 2.5, 1.25),
     ("LeftSpace", 3.75, 3.25), ("RightSpace", 7.0, 3.0),
     ("RAlt", 10, 1), ("Fn", 11, 1), ("RCtrl", 12, 1), ("Left", 13, 1), ("Down", 14, 1), ("Right", 15, 1)],
]

# Labels that belong to the LEFT half (everything else is RIGHT).
LEFT = {
    0: ["Esc", "F1", "F2", "F3", "F4", "F5", "F6"],
    1: ["`", "1", "2", "3", "4", "5", "6"],
    2: ["Tab", "Q", "W", "E", "R", "T"],
    3: ["Caps", "A", "S", "D", "F", "G"],
    4: ["LShift", "Z", "X", "C", "V", "B"],
    5: ["LCtrl", "Win", "LAlt", "LeftSpace"],
}

ROW_PINS = ["D21", "D20", "D19", "D18", "D15", "D14"]
ROW_NRF = ["P0.31", "P0.29", "P0.02", "P1.15", "P1.13", "P1.11"]
COL_PINS = ["D1", "D0", "D2", "D3", "D4", "D5", "D6", "D7", "D8"]
COL_NRF = ["P0.06", "P0.08", "P0.17", "P0.20", "P0.22", "P0.24", "P1.00", "P0.11", "P1.04"]

# KiCad stock footprint names (Button_Switch_Keyboard.pretty). There is no 3u/3.25u footprint in
# the stock library; those use the 1u footprint plus separate stabilizer cutouts/holes.
SWITCH_FP = {1: "SW_Cherry_MX_1.00u_PCB", 1.25: "SW_Cherry_MX_1.25u_PCB", 1.5: "SW_Cherry_MX_1.50u_PCB",
             1.75: "SW_Cherry_MX_1.75u_PCB", 2: "SW_Cherry_MX_2.00u_PCB", 2.25: "SW_Cherry_MX_2.25u_PCB",
             2.75: "SW_Cherry_MX_2.75u_PCB", 3: "SW_Cherry_MX_1.00u_PCB", 3.25: "SW_Cherry_MX_1.00u_PCB",
             6.25: "SW_Cherry_MX_6.25u_PCB"}


def build():
    keys = []
    for r, row in enumerate(ROWS):
        counters = {"left": 0, "right": 0}
        for label, x, w in row:
            half = "left" if label in LEFT[r] else "right"
            c = counters[half]
            counters[half] += 1
            pins = COL_PINS
            keys.append({
                "label": label, "half": half, "row": r, "col": c,
                "x_u": x, "y_u": r, "width_u": w,
                "center_x_mm": round((x + w / 2) * U, 3), "center_y_mm": round((r + 0.5) * U, 3),
                "switch_footprint": SWITCH_FP[w],
                "needs_stabilizer": w >= 2,
                "row_net": f"ROW{r}", "col_net": f"COL{c}",
                "row_pin": ROW_PINS[r], "row_nrf": ROW_NRF[r],
                "col_pin": pins[c], "col_nrf": COL_NRF[c],
            })
    return keys


def check(keys):
    left = [k for k in keys if k["half"] == "left"]
    right = [k for k in keys if k["half"] == "right"]
    assert len(left) == 36, len(left)
    assert len(right) == 47, len(right)
    assert len(keys) == 83
    for r in range(6):
        rk = sorted((k for k in keys if k["row"] == r), key=lambda k: k["x_u"])
        for a, b in zip(rk, rk[1:]):
            assert a["x_u"] + a["width_u"] <= b["x_u"] + 1e-9, ("overlap", a["label"], b["label"])
        assert max(k["x_u"] + k["width_u"] for k in rk) <= 16 + 1e-9, ("row too wide", r)
    # per-half: matrix positions unique, left cols <= 7, right <= 9
    for name, ks, maxc in (("left", left, 7), ("right", right, 9)):
        seen = {(k["row"], k["col"]) for k in ks}
        assert len(seen) == len(ks), name + " matrix collision"
        assert max(k["col"] for k in ks) + 1 <= maxc
    # half boundary must be a single cut per row (all left keys left of all right keys)
    for r in range(6):
        l = [k for k in left if k["row"] == r]
        rr = [k for k in right if k["row"] == r]
        assert max(k["x_u"] + k["width_u"] for k in l) <= min(k["x_u"] for k in rr) + 1e-9
    return {"left": len(left), "right": len(right), "positions": len(keys),
            "left_cols": max(k["col"] for k in left) + 1, "right_cols": max(k["col"] for k in right) + 1,
            "row_widths_u": [max(k["x_u"] + k["width_u"] for k in keys if k["row"] == r) for r in range(6)]}


def kle(keys):
    out = []
    for r in range(6):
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
    # right half is shifted by `gap` units so the halves are shown apart; cut line drawn between.
    cut = {r: max(k["x_u"] + k["width_u"] for k in keys if k["row"] == r and k["half"] == "left")
           for r in range(6)}
    W, H = (16 + gap) * s + 20, 6 * s + 50
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H}" viewBox="0 0 {W:.0f} {H}" '
         f'font-family="sans-serif" font-size="11">',
         f'<rect width="100%" height="100%" fill="#fff"/>',
         '<text x="10" y="16" font-size="13">Split 75% - left (blue, 36 keys) / right (orange, 47 keys); dashed = cut line</text>']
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
    for r in range(6):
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
