# Keys: tally and shopping list for the s1 "Stock 60" split

Layout: `layout/variants/60/s1.json`, key data in `layout/keys.json` (63 keys). Design notes: `docs/DESIGN.md`.

Research date: 2026-12-12. Prices are as shown in search results on that date, in the currency symbol shown
(`$` or `₹`). Shops often change prices, stock and kit contents; check every listing before buying.

**Verification status.** No shop page was opened in this research. The shop hosts could not be resolved from the
research environment, so every price and product detail below is from a search snippet and is marked "snippet only".
Where a detail could not be confirmed, the text says so.

---

## 1. Keycap tally (from `layout/keys.json`)

Rows: 0 = number row, 1 = QWERTY, 2 = home, 3 = shift, 4 = bottom.

### Per key

| # | Label | Half | Row | Width (u) |
|---|---|---|---|---|
| 1 | Esc | left | 0 | 1 |
| 2 | 1 | left | 0 | 1 |
| 3 | 2 | left | 0 | 1 |
| 4 | 3 | left | 0 | 1 |
| 5 | 4 | left | 0 | 1 |
| 6 | 5 | left | 0 | 1 |
| 7 | 6 | left | 0 | 1 |
| 8 | Tab | left | 1 | 1.5 |
| 9 | Q | left | 1 | 1 |
| 10 | W | left | 1 | 1 |
| 11 | E | left | 1 | 1 |
| 12 | R | left | 1 | 1 |
| 13 | T | left | 1 | 1 |
| 14 | Caps | left | 2 | 1.75 |
| 15 | A | left | 2 | 1 |
| 16 | S | left | 2 | 1 |
| 17 | D | left | 2 | 1 |
| 18 | F | left | 2 | 1 |
| 19 | G | left | 2 | 1 |
| 20 | LShift | left | 3 | 2.25 |
| 21 | Z | left | 3 | 1 |
| 22 | X | left | 3 | 1 |
| 23 | C | left | 3 | 1 |
| 24 | V | left | 3 | 1 |
| 25 | B | left | 3 | 1 |
| 26 | Ctrl | left | 4 | 1.25 |
| 27 | Win | left | 4 | 1.25 |
| 28 | Alt | left | 4 | 1.25 |
| 29 | LFn | left | 4 | 1.25 |
| 30 | Space (left) | left | 4 | 2.25 |
| 31 | Bksp | right | 0 | 2 |
| 32 | 7 | right | 0 | 1 |
| 33 | 8 | right | 0 | 1 |
| 34 | 9 | right | 0 | 1 |
| 35 | 0 | right | 0 | 1 |
| 36 | - | right | 0 | 1 |
| 37 | = | right | 0 | 1 |
| 38 | Y | right | 1 | 1 |
| 39 | U | right | 1 | 1 |
| 40 | I | right | 1 | 1 |
| 41 | O | right | 1 | 1 |
| 42 | P | right | 1 | 1 |
| 43 | [ | right | 1 | 1 |
| 44 | ] | right | 1 | 1 |
| 45 | \ | right | 1 | 1.5 |
| 46 | H | right | 2 | 1 |
| 47 | J | right | 2 | 1 |
| 48 | K | right | 2 | 1 |
| 49 | L | right | 2 | 1 |
| 50 | ; | right | 2 | 1 |
| 51 | ' | right | 2 | 1 |
| 52 | Enter | right | 2 | 2.25 |
| 53 | N | right | 3 | 1 |
| 54 | M | right | 3 | 1 |
| 55 | , | right | 3 | 1 |
| 56 | . | right | 3 | 1 |
| 57 | / | right | 3 | 1 |
| 58 | RShift | right | 3 | 2.75 |
| 59 | RAlt | right | 4 | 1.25 |
| 60 | Fn | right | 4 | 1.25 |
| 61 | Menu | right | 4 | 1.25 |
| 62 | RCtrl | right | 4 | 1.25 |
| 63 | Space (right) | right | 4 | 2.75 |

Note: this list is a hand-written table of the 63 keys. `layout/keys.json` labels both split-bar halves "Space"; the
row and width columns come from that file.

### Summary by size and row

| Keycap size | Row | Count | Keys |
|---|---|---|---|
| 1u | 0 to 3 | 46 | Left 22 (rows 0 to 3), right 24 (rows 0 to 3) |
| 1.25u | 4 (bottom) | 8 | Ctrl, Win, Alt, LFn, RAlt, Fn, Menu, RCtrl |
| 1.5u | 1 | 2 | Tab (left), \ (right) |
| 1.75u | 2 | 1 | Caps |
| 2u | 0 | 1 | Bksp (right) |
| 2.25u | 3 | 1 | LShift (left) |
| 2.25u | 2 | 1 | Enter (right) |
| 2.25u spacebar | 4 (bottom) | 1 | Space, left |
| 2.75u | 3 | 1 | RShift (right) |
| 2.75u spacebar | 4 (bottom) | 1 | Space, right |
| **Total** | | **63** | |

Total check: 46 + 8 + 2 + 1 + 1 + 3 + 2 = 63.

### Unusual points

- **Split spacebar.** The bottom row has a 2.25u left space and a 2.75u right space instead of one 6.25u bar. Most
  kits sell a 6.25u bar; the 2.25u and 2.75u bars are sold as a separate pair or as part of some kits.
- **Extra 1.25u on the bottom row.** A standard 60% bottom row is 7 x 1.25u plus a 6.25u bar (15u). This layout
  has 8 x 1.25u (the LFn key is the extra) plus 2.25u + 2.75u (15u). A set with only 7 x 1.25u is one key short.
- **Row matters for sculpted profiles.** Cherry and OEM profiles are row-specific: a 2.25u LShift on row 3 is not
  the same keycap as a 2.25u bottom-row spacebar. Buy the bottom-row versions for the bottom row.
- **Uniform profiles avoid that.** DSA and XDA keycaps are the same height on every row, so one 1.25u or 2.25u
  keycap works in any row. The trade-off is look and feel, not fit.
- **Two 1.5u keys.** Tab and the right-hand backslash both use 1.5u.

### Switches and stabilizers

- **Switches: 63** (one per key). Buy 70 or more for spares (7 or more).
- **Stabilizers: 6**, in three sizes:

| Size | Count | Positions |
|---|---|---|
| 2u | 1 | Bksp (right, row 0) |
| 2.25u | 3 | LShift (left, row 3), Enter (right, row 2), Space (left, row 4) |
| 2.75u | 2 | RShift (right, row 3), Space (right, row 4) |

  This matches `needs_stabilizer` in `layout/keys.json` and the table in `docs/DESIGN.md`.

- **Mounting type.** Screw-in (PCB-mount) stabilizers need screw holes in the PCB. Clip-in (plate-mount)
  stabilizers need a plate. This layout is PCB-mount soldered with no plate yet ("plate TBD"), so screw-in is the
  only type that fits without a plate. The repository does not show whether the stabilizer footprints have screw
  holes. Check the footprint in KiCad before buying screw-in parts.
- **2.25u and 2.75u use 2u stabilizers (unverified by this research).** The project coordinator's understanding is
  that in MX keyboards every key from 2u up to 2.75u uses the same 2u stabilizer (housing spacing 23.8 mm, about
  0.94 in), and only 6.25u and 7u spacebars use the longer ones. No page in this research confirmed it, so confirm
  it on a stabilizer product page before buying. The 6 positions then need 6 x 2u PCB-mount screw-in stabilizers:
  Bksp 2u, LShift 2.25u, Enter 2.25u, left Space 2.25u, RShift 2.75u, right Space 2.75u.
- **Screw-in kits found sell 2u, 6.25u and 7u units.** Durock V2 is sold as packs of 4 x 2u, plus a 6.25u and a 7u
  unit. The 6.25u and 7u units are not used here. Two 4 x 2u packs give 8 x 2u (6 used, 2 spare). A single kit
  works only if it contains at least 6 x 2u units. Confirm that count on the product page.

---

## 2. Shopping list

Prices: as shown in snippets on 2026-12-12. "Page-verified" means a shop page was opened; none was, so every row
is snippet only. Where a link was seen but the price could not be tied to that exact link, the cell says so.

### a. Keycap set with a split spacebar and 1.25u bottom-row keys

| Item | Shop | URL | Price (as shown) | Covers | Stock | Status |
|---|---|---|---|---|---|---|
| Cherry PBT split spacebar pair (2.25u + 2.75u, convex) | Keeb.io | https://keeb.io/products/cherry-pbt-split-spacebar-keycaps | $3.99 | 2.25u and 2.75u bottom-row spacebars only; no 1.25u | not shown | snippet only |
| Cherry profile double-shot PBT full set (Grey/White/Blue) | Keychron | https://www.keychron.com/collections/all-keycaps/products/double-shot-pbt-cherry-full-set-keycap-set-grey-white-and-blue | $39.99 regular (sale price not shown) | 60% layout; split spacebar and 1.25u count not confirmed; one listing showed "Sold out" | may be out of stock | snippet only |
| NicePBT Noel (Cherry profile set) | Cannonkeys | https://cannonkeys.com/products/nicepbt-noel | not shown | spacebars listed as 1.25u, 2u, 2.25u, 2.75u, 6.25u, 7u; full set coverage not confirmed | not shown | snippet only; price not seen |
| Cherry split spacebar set with extra B key (ceramic) | Cerakey (H set split spacebar) | https://www.cerakey.com/products/h-set-split-spacebar | not shown | two split spacebars (2.25u, 2.75u) plus one extra B key; profile not confirmed | not shown | snippet only; price not seen |
| Double-shot PBT set with split spacebar (ANSI) | Wooting | https://wooting.io/product/wooting-double-shot-pbt-backlit-keycap-set | not shown | snippet says it includes 2.75u, 1.25u and 2.25u split-spacebar keys; compatibility with this board not confirmed | not shown | snippet only; price not seen |
| Cherry split spacebar kit (Epomaker module) | Epomaker | https://epomaker.com/products/epomaker-split-spacebar-module | not shown | convex 2.25u and 2.75u split spacebars in black or white | not shown | snippet only; price not seen |

Notes:
- No single set found was confirmed to include the 1.25u count, the split bar and the 60% layout together.
  The cheapest workable combination found is the Keeb.io split pair plus a 60% Cherry set, and the 1.25u count
  must be checked on the set's page.
- The Newegg 60% Cherry set at $45.99 (with a 6.25u bar) is not useful here because it has no split bar.

### b. Uniform profile (DSA or XDA) or blank packs by size

| Item | Shop | URL | Price (as shown) | Covers | Status |
|---|---|---|---|---|---|
| Blank DSA 1.25u space | Pimp My Keyboard | https://pimpmykeyboard.com/dsa-1-25-space/ | not shown | one 1.25u key | snippet only |
| Blank DSA 2.25u space | Pimp My Keyboard | https://pimpmykeyboard.com/sp-dsa-2-25-space/ | not shown | one 2.25u key | snippet only |
| DSA 2.75u single keycap | SP Keyboards | https://spkeyboards.com/products/sp-dsa-2-75-space | $4.00 | one 2.75u key | snippet only |
| 10 x blank PBT 1.25u DSA | UBB Central | https://ubbcentral.com/store/item/10PCS-PBT-Blank-Keycaps-Mechanical-Keyboard-Installation-1-25U-DSA-Key_394943971292.html | not shown | 10 x 1.25u | snippet only |
| Blank DSA split keyboard set | Mechboards | https://mechboards.co.uk/products/split-keyboard-dsa-blank-keycaps | not shown | sizes not confirmed in snippet | snippet only |

Notes:
- Keychron's XDA set is dye-sub printed, not blank, so it is not a match for a blank pack.
- Printable DSA and XDA keycap files exist (Printables, MakerWorld, a GitHub DSA project). They are not shop
  purchases and are not priced here.
- Indian shops (Meckeys, Stackskb) were checked for keycap sets; no matching set was found in search results.
  Rectangles was not searched.

### c. MX switches, 70 or more (leaving spares)

| Type | Item | Shop | URL | Price (as shown) | Pack | Status |
|---|---|---|---|---|---|---|
| Budget linear | Gateron Milky Yellow Pro, 5-pin, pre-lubed, 50gf | Newegg | https://www.newegg.com/p/3C6-00S7-006Y3 (link seen in search; pairing with this price not confirmed) | $31.99 | 70 | snippet only |
| Budget linear (3-pin) | Gateron Linear Yellow, OEM | Newegg | not captured | $37.09 | 70 | snippet only; 3-pin, check PCB |
| Budget linear | Gateron Oil King (price from Divinikey; not the 70-pack) | Divinikey | https://divinikey.com/collections/staff-pick-switches/products/gateron-oil-king-linear-switches | $11.70 per 18 ($0.65 each) | 18 (70 not offered in snippet) | snippet only |
| Budget linear | Gateron Oil King | Newegg | not captured | not shown | 70 | 70-pack exists; price not seen |
| Tactile | Gateron Jade Series 3.0 Brown | Newegg | not captured | $56.99 | 72 | snippet only; check switch type |
| Tactile | YIMAGUJRX V2 Holy Panda, 3-pin | Newegg (third party) | not captured | $68.99 | 70 | snippet only; check seller |
| Clicky | Kailh Box Jade, plate-mounted | Newegg | not captured | $82.99 | 75 | snippet only; switch type not confirmed in the results |
| Clicky | Kailh x NovelKeys Box Jade | Drop | https://drop.com/buy/kailh-x-novelkeys-box-jade-mx-mechanical-switches | price hidden until login | 70, 90 or 110 | snippet only |

Notes:
- The Newegg 70-pack listings were the only 70-count options found. Their snippets could not be matched to exact
  product URLs for every row, so the link column says "not captured" where the link was not paired with the price.
- Switch type labels (for example "Brown" for Gateron Jade) were taken from listing names, not from the switch
  specs; check the listing.
- Oil King's 55gf and 5-pin pre-lube come from a Newegg/Desertcart listing snippet, not from Divinikey. A 70-pack at
  Divinikey's $0.65 each would be about $45.50, but Divinikey does not show a 70-pack in the snippet, so that is
  arithmetic, not a listed price.
- kbd.news lists market averages (Box Jade $0.38, Gateron G Pro 3.0 Brown $0.18 per switch from four offers each);
  these were not checked against a shop page.

### d. PCB-mount (screw-in) stabilizers

| Item | Shop | URL | Price (as shown) | Sizes | Status |
|---|---|---|---|---|---|
| Durock V2 screw-in stabilizers | Divinikey | https://divinikey.com/products/durock-v2-stabilizers-screw-in | not shown | 2u, 6.25u, 7u (kit: 4 x 2u, 1 x 6.25u, 1 x 7u) | snippet only |
| Durock V2 screw-in, clear, 4 x 2u | Central Computer | https://www.centralcomputer.com/durock-v2-screw-in-stabilizer-clear-4x-2u-stabilizers-1x-6-25u-7u-stabilizer.html | not shown | 4 x 2u + 1 x 6.25u/7u | snippet only |
| Durock V3 screw-in stabilizers | Divinikey | https://divinikey.com/products/durock-v3-stabilizers-screw-in | not shown | 4 x 2u, 1 x 6.25u, 1 x 7u; or single 2u; designed for 1.6 mm PCB | snippet only |
| Durock V2 screw-in stabilizers (India) | StackSKB | https://stackskb.com/product-category/stabilizers/?mfr=durock | ₹1,595 to ₹2,365 incl. GST (range across variants) | 2u sets (kit contents not shown) | snippet only |
| Everglide PCB-mount screw-in set | Drop | https://drop.com/buy/everglide-pcb-mount-screw-in-stabilizer-set | not shown | sizes not confirmed | snippet only |
| Akko screw-in stabilizer | Akko | https://akkogear.eu/products/akko-screw-in-stabilizer | not shown | sizes not confirmed; no washers included | snippet only |

Notes:
- The Durock sizes found are 2u, 6.25u and 7u. The 2.25u and 2.75u positions use 2u units (see section 1), so the
  2u packs are the ones to buy.
- Clip-in (plate-mount) stabilizers are not suitable while the design has no plate.

---

## 3. Recommended basket

The basket covers every key. It uses the Cherry-profile route, which is the cheapest route found for the split bar.
It needs three checks before ordering (see section 4).

| Part | Item | Shop | Qty | Price (as shown) | Subtotal |
|---|---|---|---|---|---|
| Split spacebar pair | Cherry PBT split spacebars, 2.25u + 2.75u | Keeb.io | 1 pair | $3.99 | $3.99 |
| Base set (60%, Cherry profile) | Keychron Cherry profile double-shot PBT full set (Grey/White/Blue) | Keychron | 1 | $39.99 | $39.99 |
| 1.25u bottom-row spare, only if the set has 7 x 1.25u | not priced (see checks) | | 0 to 1 | not found | not priced |
| Switches (linear, budget, spares included) | Gateron Milky Yellow Pro, 5-pin, pre-lubed, 70 pc | Newegg | 1 | $31.99 | $31.99 |
| Screw-in stabilizers, 6 positions (6 x 2u needed) | Durock V2 screw-in, 4 x 2u per pack | Divinikey / Central Computer / StackSKB | 2 packs (8 x 2u, 2 spare) | not shown; StackSKB ₹1,595 to ₹2,365 | not priced |

**Known total: $75.97** (keycaps $43.98 + switches $31.99), plus stabilizers (price not seen), any extra 1.25u
keycap (price not seen), shipping, duties and tax. Not included: the Keychron set's sale price, if any.

Why this basket:
- Keycaps: the split pair is the only confirmed 2.25u + 2.75u source found. The Keychron set is the only Cherry 60%
  full set found with a price. Its split bar and 1.25u count are not confirmed, which is why check 1 below matters.
- Switches: the 70-pack is the lowest price found for a 70-plus count. It is linear, so tactile or clicky users
  should swap in one of the alternatives in section 2c.
- Stabilizers: 6 x 2u units needed. The Durock V2 4 x 2u pack is the most common option found. Whether 2u units fit 2.25u
  and 2.75u keys is unverified (see section 1).

---

## 4. Caveats

- **Prices change.** Every price here is from a search snippet on 2026-12-12. Check each listing before buying.
- **Check kit contents before buying.** For the Keychron set, confirm: (1) 8 x 1.25u or more; (2) the 60% layout
  with a 1.5u backslash and a 1.5u Tab; (3) whether the split bar is included or needs the Keeb.io pair. If it has
  only 7 x 1.25u, buy one more 1.25u bottom-row key of the same profile.
- **Row and profile.** Cherry and OEM profile keycaps are row-specific. Bottom-row keys must be bottom-row keycaps.
  A DSA or XDA set avoids the problem but looks different.
- **Stabilizer type.** Confirm the PCB has screw holes for PCB-mount (screw-in) stabilizers before buying. The design
  has no plate, so clip-in stabilizers do not fit. Check the stabilizer footprint in KiCad.
- **2u stabilizers on 2.25u and 2.75u keys are unverified.** Confirm on a stabilizer product page that the kit has
  at least 6 x 2u units (housing spacing 23.8 mm) before buying.
- **Shipping and duties.** Newegg listings were shown shipping from China (one snippet). Shipping, duties and tax
  are not included in any total.
- **Indian shops.** StackSKB was checked for stabilizers only (one price range found). Meckeys has no stabilizer
  or keycap listing confirmed, and its shipping terms for India were not found. Rectangles was not searched.
- **Not page-verified.** Every row in section 2 is snippet only. A page-verified check of the top three items
  (Keychron set, Keeb.io pair, Durock V2 pack) is the next step.
- **Switch types.** Some switch type labels (Box Jade, Gateron Jade "Brown") came from listing names and need
  checking against the spec sheet.
