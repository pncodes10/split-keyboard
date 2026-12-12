# Layout variants

Four split-75% options. Regenerate the SVGs with `python3 render.py` (stdlib only; also checks for overlapping keys).
Each SVG shows a joined view (halves pushed together) and a split view (with rotation, if any).

| Option | Keys L/R | Half widths | Joined shape | What changes vs a normal 75% |
|---|---|---|---|---|
| [opt1 Balanced Classic](opt1.svg) | 41 / 48 | 8.25u / 9.5u | 17u rectangle | Adds a left macro column (PrtSc, Ins, Vol+, Vol-, Mute, Fn); equal 2.75u + 2.75u spacebars |
| [opt2 Alice/Arisu-style](opt2.svg) | 40 / 43 | 8.25u / 9.75u | Does not look like one keyboard when pushed together | Halves tilted 10 deg; duplicate B; Home/PgUp/PgDn/End on the left edge; no RCtrl |
| [opt3 Mirrored Boots](opt3.svg) | 41 / 43 | 9.5u / 9.5u | Body with bottom row sticking out 1u on each side (18.25u) | Both halves 9.5u; nav column moved to the left; bottom row sticks out 1u on each side |
| [opt4 Mirrored Bookends](opt4.svg) (recommended by the planner) | 46 / 48 | 9.5u / 9.5u | 18.25u (348 mm) rectangle | Two identical 9.5u x 6u rectangles; left 2-column media/utility block (Mute, Play, Vol-, Vol+, Prev, Next, BT, Lock) plus PrtSc and LFn; right side is a stock 75% |

All four fit the nice!nano pin budget (<= 15 matrix pins per half).

The split view of every option (including the 10 deg tilt of opt2) is checked for left/right overlap by `render.py`; opt2 keeps its 1.5u gap (minimum clearance between halves 0.41u). Split-60% options are in [60/](60/README.md).
