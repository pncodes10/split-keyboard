#!/usr/bin/env python3
"""Generates keyboard.pretty/nice_nano_v2.kicad_mod and keyboard.kicad_sym (nice!nano v2, 24 pins)."""
import os
here = os.path.dirname(os.path.abspath(__file__))
LEFT = ["D1", "D0", "GND", "GND", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9"]
RIGHT = ["B+", "GND", "RST", "3V3", "D21", "D20", "D19", "D18", "D15", "D14", "D16", "D10"]
NRF = {"D1": "P0.06", "D0": "P0.08", "D2": "P0.17", "D3": "P0.20", "D4": "P0.22", "D5": "P0.24", "D6": "P1.00",
       "D7": "P0.11", "D8": "P1.04", "D9": "P1.06", "D21": "P0.31", "D20": "P0.29", "D19": "P0.02",
       "D18": "P1.15", "D15": "P1.13", "D14": "P1.11", "D16": "P0.10", "D10": "P0.09"}
# pin number n=1..12 left column top->bottom, 13..24 right column top->bottom
names = {i + 1: n for i, n in enumerate(LEFT + RIGHT)}
P, X, TOP = 2.54, 7.62, -13.97

def fp():
    o = ['(footprint "nice_nano_v2"', '\t(version 20241229)', '\t(generator "pcb-design-scripts")',
         '\t(layer "F.Cu")', '\t(descr "nice!nano v2 (Pro Micro footprint/pinout), 2x12 THT, 15.24 mm row spacing; USB at top")',
         '\t(tags "nice!nano nrf52840 pro micro")', '\t(attr through_hole)']
    def txt(kind, s, x, y, layer, size=1, extra=""):
        return (f'\t({kind} "{s}" (at {x} {y} {extra}) (layer "{layer}") '
                f'(effects (font (size {size} {size}) (thickness 0.15))))')
    o.append('\t(property "Reference" "REF**" (at 0 -19.5 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
    o.append('\t(property "Value" "nice_nano_v2" (at 0 19.5 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))')
    o.append('\t(property "Datasheet" "" (at 0 0 0) (layer "F.Fab") (hide yes) (effects (font (size 1.27 1.27))))')
    o.append('\t(property "Description" "" (at 0 0 0) (layer "F.Fab") (hide yes) (effects (font (size 1.27 1.27))))')
    # silkscreen outline 18 x 33 mm, centered
    o.append('\t(fp_rect (start -9 -16.5) (end 9 16.5) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS"))')
    o.append('\t(fp_rect (start -9 -16.5) (end 9 16.5) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))')
    # USB end marker
    o.append('\t(fp_rect (start -3.6 -16.5) (end 3.6 -13.9) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS"))')
    o.append(txt("fp_text user", "USB", 0, -15.1, "F.SilkS", 0.8).replace('fp_text user "USB"', 'fp_text user "USB"'))
    # pin 1 marker
    o.append('\t(fp_line (start -9 -14.9) (end -8.0 -16.5) (stroke (width 0.12) (type solid)) (layer "F.SilkS"))')
    for n in range(1, 25):
        if n <= 12:
            x, y, side = -X, TOP + (n - 1) * P, "L"
        else:
            x, y, side = X, TOP + (n - 13) * P, "R"
        shape = "rect" if n == 1 else "circle"
        o.append(f'\t(pad "{n}" thru_hole {shape} (at {x} {y:.2f}) (size 1.6 1.6) (drill 1) (layers "*.Cu" "*.Mask"))')
        # label inside the board outline, next to the pad
        lx = -X + 2.6 if side == "L" else X - 2.6
        o.append(f'\t(fp_text user "{names[n]}" (at {lx} {y:.2f} 0) (layer "F.SilkS") '
                 f'(effects (font (size 0.8 0.8) (thickness 0.12)) (justify {"left" if side=="L" else "right"})))')
    o.append(')')
    return "\n".join(o) + "\n"

def sym():
    # pins on the sides: left column pins 1-12 on the left, 13-24 on the right of a box.
    o = ['(kicad_symbol_lib', '\t(version 20241209)', '\t(generator "pcb-design-scripts")', '\t(generator_version "9.0")',
         '\t(symbol "nice_nano_v2"', '\t\t(exclude_from_sim no)', '\t\t(in_bom yes)', '\t\t(on_board yes)']
    def prop(k, v, y, hide=False):
        h = " (hide yes)" if hide else ""
        return (f'\t\t(property "{k}" "{v}" (at 0 {y} 0) (effects (font (size 1.27 1.27)){h}))')
    o += [prop("Reference", "U", 18.5), prop("Value", "nice_nano_v2", -18.5),
          prop("Footprint", "keyboard:nice_nano_v2", -21, True), prop("Datasheet", "", -23, True),
          prop("Description", "nice!nano v2 (nRF52840) Pro Micro footprint controller", -25, True)]
    o.append('\t\t(symbol "nice_nano_v2_0_1"')
    o.append('\t\t\t(rectangle (start -7.62 16.51) (end 7.62 -16.51) (stroke (width 0.254) (type default)) (fill (type background)))')
    o.append('\t\t)')
    o.append('\t\t(symbol "nice_nano_v2_1_1"')
    for n in range(1, 25):
        if n <= 12:
            x, y, ang = -10.16, 13.97 - (n - 1) * 2.54, 0
        else:
            x, y, ang = 10.16, 13.97 - (n - 13) * 2.54, 180
        nm = names[n]
        t = "power_in" if nm in ("B+", "3V3") else ("power_in" if nm == "GND" else "bidirectional")
        if nm == "3V3": t = "power_out"
        if nm == "RST": t = "input"
        o.append(f'\t\t\t(pin {t} line (at {x} {y:.2f} {ang}) (length 2.54) '
                 f'(name "{nm}" (effects (font (size 1.27 1.27)))) (number "{n}" (effects (font (size 1.27 1.27)))))')
    o.append('\t\t)')
    o.append('\t)')
    o.append(')')
    return "\n".join(o) + "\n"

open(os.path.join(here, "keyboard.pretty", "nice_nano_v2.kicad_mod"), "w").write(fp())
open(os.path.join(here, "keyboard.kicad_sym"), "w").write(sym())
print("written")
