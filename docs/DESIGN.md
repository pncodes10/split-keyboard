# Design notes: split 60% wireless keyboard

## Decisions
- Layout: split 60%, variant "s1 Stock 60" (positions in `layout/variants/60/s1.json`, the single source of truth read by
  `layout/layout.py`). 63 keys: LEFT 30 (7.25u wide), RIGHT 33 (8.5u wide), 5 rows, no F-row. Joined it is a 15u x 5u
  rectangle; the right half's origin is at x = 6.5u when joined.
- It is a stock ANSI 60% cut along the stagger (6|7, T|Y, G|H, B|N), so the halves rejoin to look like one keyboard.
  Only differences from stock 60%: the 6.25u spacebar is split into 2.25u (left) + 2.75u (right), and a 1.25u LFn key is
  added left of the left space. In firmware, ` is Fn+Esc and arrows/F-keys live on the Fn layer. See `layout/preview.svg`.
- The earlier 75% layout (82 keys, 83 positions, with an F-row and arrow cluster) was superseded; it is in git history
  (commit a367b79) and is not part of the main files. Other candidates are in `layout/variants/`.
- Controller: nice!nano v2 (nRF52840, Bluetooth, Pro Micro footprint/pinout, built-in LiPo charger, charges over its own
  USB-C). No separate charging socket or charger IC. Firmware: ZMK, left half = central. Two separate PCBs.
- Switches: MX-style, PCB-mount soldered. Hot-swap Kailh MX sockets are an option (not in KiCad's stock libraries, see
  below). Diodes 1N4148W (SOD-123), one per key, ZMK `diode-direction = "col2row"`. Stabilizer footprints for 2u+ keys.
- Per half: one LiPo (100-300 mAh) on a JST-PH 2.0 mm 2-pin connector; PCM12-style SPDT slide switch in series
  between battery + and the nice!nano B+ pin (Pro Micro RAW position); battery - to GND.

## Footprints (verified in `kicad/kicad:9.0`, KiCad 9.0.9, `/usr/share/kicad/footprints`)
| Part | Footprint |
|---|---|
| MX 1u | `Button_Switch_Keyboard:SW_Cherry_MX_1.00u_PCB` |
| MX 1.25u / 1.5u / 1.75u | `SW_Cherry_MX_1.25u_PCB`, `SW_Cherry_MX_1.50u_PCB`, `SW_Cherry_MX_1.75u_PCB` |
| MX 2u / 2.25u / 2.75u | `SW_Cherry_MX_2.00u_PCB`, `SW_Cherry_MX_2.25u_PCB`, `SW_Cherry_MX_2.75u_PCB` |
| Kailh MX hot-swap | none in the stock library (a custom footprint or a third-party library is needed) |
| JST PH 2-pin vertical THT | `Connector_JST:JST_PH_B2B-PH-K_1x02_P2.00mm_Vertical` |
| JST PH 2-pin horizontal THT | `JST_PH_S2B-PH-K_1x02_P2.00mm_Horizontal` |
| JST PH 2-pin SMD | `JST_PH_B2B-PH-SM4-TB_1x02-1MP_P2.00mm_Vertical`, `JST_PH_S2B-PH-SM4-TB_1x02-1MP_P2.00mm_Horizontal` |
| PCM12 SPDT slide switch | `Button_Switch_SMD:SW_SPDT_PCM12` |
| SOD-123 diode | `Diode_SMD:D_SOD-123` (also `D_SOD-123F`) |
| nice!nano v2 | `keyboard:nice_nano_v2` (custom, `kicad/lib`) |

Stock `Button_Switch_Keyboard.pretty` also has `_Plate` variants, `SW_Cherry_MX_2.00u_Vertical_PCB` and ISO enter.

Every key size in s1 (1, 1.25, 1.5, 1.75, 2, 2.25, 2.75u) has a stock footprint, so the 3u/3.25u spacebar problem of
the old 75% layout no longer applies (the 6.25u, 3u and 3.25u footprints are not used). `layout/keys.json` lists the
footprint per key and flags `needs_stabilizer` for keys 2u and wider.

## Bill of materials (per half)
| Item | Left | Right |
|---|---|---|
| MX-style switch | 30 | 33 |
| 1N4148W diode (SOD-123) | 30 | 33 |
| nice!nano v2 | 1 | 1 |
| 2x12 female headers or pin headers (as chosen) | 2 | 2 |
| JST-PH 2-pin connector | 1 | 1 |
| PCM12 SPDT slide switch | 1 | 1 |
| LiPo 3.7 V, 100-300 mAh, with protection circuit, JST-PH lead | 1 | 1 |
| Stabilizer 2u (Backspace) | 0 | 1 |
| Stabilizer 2.25u (LShift, left Space; Enter) | 2 | 1 |
| Stabilizer 2.75u (RShift, right Space) | 0 | 2 |
| Hot-swap sockets (optional, instead of soldering) | 30 | 33 |
| Keycaps | 30 | 33 |
| Mounting hardware (standoffs/screws, size per case design) | as needed | as needed |

Stabilizers are needed for exactly the keys 2u and wider, confirmed from `layout/keys.json`: left LShift 2.25u and Space
2.25u; right Bksp 2u, Enter 2.25u, RShift 2.75u and Space 2.75u. The keycap set must have a 2.25u + 2.75u split space
(or equivalent) plus a 1.25u LFn.

## Matrix and pins (ZMK, col2row)
Row = physical row 0..4. Column = order of the key within its row on that half. Left is 5 rows x 7 columns (12 pins),
right is 5 x 8 (13 pins); the widest rows (left row 0, right row 1) fit exactly.

| Net | Pro Micro label | nRF pin | Halves |
|---|---|---|---|
| ROW0 | D21 | P0.31 | both |
| ROW1 | D20 | P0.29 | both |
| ROW2 | D19 | P0.02 | both |
| ROW3 | D18 | P1.15 | both |
| ROW4 | D15 | P1.13 | both |
| COL0 | D1 | P0.06 | both |
| COL1 | D0 | P0.08 | both |
| COL2 | D2 | P0.17 | both |
| COL3 | D3 | P0.20 | both |
| COL4 | D4 | P0.22 | both |
| COL5 | D5 | P0.24 | both |
| COL6 | D6 | P1.00 | both |
| COL7 | D7 | P0.11 | right only |

D10/D16 (P0.09/P0.10) are NFC pins and are avoided. Per-key assignments are in `layout/keys.json`.

nice!nano header (USB end at top), 2.54 mm pitch, 15.24 mm between columns. Footprint pad numbers: 1-12 left column
top to bottom (D1, D0, GND, GND, D2, D3, D4, D5, D6, D7, D8, D9), 13-24 right column top to bottom (B+, GND, RST, 3V3,
D21, D20, D19, D18, D15, D14, D16, D10). Pin 1 is the square pad. Pad numbering is this project's convention; it
matches the symbol, not any vendor numbering.

## Power path
LiPo + -> JST-PH -> PCM12 slide switch (common to throw 1) -> nice!nano B+ (RAW position). LiPo - -> GND.
Charging happens on the nice!nano through its own USB-C port; switching the slide switch off isolates the battery
(USB charging with the switch off may not charge, depending on the nice!nano's circuit; test it). The battery must
have a protection circuit, and JST-PH polarity varies between vendors: check the battery lead against the connector
(pin 1 = +) and re-pin the lead if needed before first connection. A reversed battery can destroy the controller.

## Next steps
1. KiCad schematic per half: nice!nano, matrix with diodes, JST-PH, PCM12.
2. PCB placement from `layout/keys.json` (centers in mm in joined coordinates, 19.05 mm pitch), board outlines following the cut line.
3. Autoroute with Freerouting, then clean up by hand.
4. DRC with the chosen fab's rules (e.g. JLCPCB), then Gerbers and BOM/CPL.
5. ZMK config (shield for each half, left = central, matrix transform, Fn layer with arrows/F-keys, Fn+Esc for `), flash and test.
6. Case CAD, including a method to join the halves (magnets, pins, a bridge plate or a screwed-on joiner).
