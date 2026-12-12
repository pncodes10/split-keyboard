# Split 60% layout variants

Regenerate the SVGs with `python3 ../render.py .` from this directory (or `python3 layout/variants/render.py layout/variants/60` from the repo root).
Each SVG shows a joined view and a split view (with rotation, if any).

| Option | Keys L/R | Half widths | Joined shape | Notes |
|---|---|---|---|---|
| [s1 Stock 60 split along the stagger](s1.svg) | 30 / 33 | 7.25u / 8.5u | 15u x 5u | Spacebar 2.25u + 2.75u plus a left Fn; ` on Fn+Esc; arrows on Fn layer; halves unequal |
| [s2 Balanced 60](s2.svg) (recommended by the planner) | 34 / 34 | 8.25u / 8.5u | 16u x 5u | Left outer column Esc/Vol+/Vol-/Mute; ` has its own key; RShift 1.75u + Del; identical mirrored mod rows (Ctrl 1.5, Win 1.25, Alt 1.25, Fn 1.25, Space 2.75); arrows on Fn layer |
| [s3 Balanced 60 with arrows](s3.svg) | 34 / 35 | 8.25u / 8.5u | 16u x 5u | Left column Esc/Del/PgUp/PgDn; inverted-T arrows bottom right; / moved right of Up; no RAlt/Menu |
| [s4 Alice-style 60](s4.svg) | 30 / 34 | 7.25u / 8.75u | Not meant to be pushed together | Halves tilted 10 deg; duplicate B; matching 2.75u spacebars each with a thumb Fn; ` on Fn+Esc |

All four fit <= 13 matrix pins per half. The 75% options are in [../README.md](../README.md).
