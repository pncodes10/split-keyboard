# Keys: tally and shopping list for the s1 "Stock 60" split

Layout: `layout/variants/60/s1.json`, key data in `layout/keys.json` (63 keys). Design notes: `docs/DESIGN.md`.

Research date: 2026-12-12. Prices are as shown on that date (shop pages on the phone, or search results), in the currency symbol shown
(`$` or `₹`). Shops often change prices, stock and kit contents; check every listing before buying.

**Verification status.** Shop pages were opened on the owner's Android phone (Chrome, through Phone Pilot) on
2026-12-12, because this container cannot reach shop hosts. Rows in section 2 marked "page-verified via phone" were
opened there. Rows marked "snippet only" come from search results and were not opened.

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

Prices: as shown on 2026-12-12. Rows marked **page-verified via phone** were opened in Chrome on the owner's Android
phone through Phone Pilot on 2026-12-12 (this container cannot reach shop hosts). Rows marked **snippet only** come
from search results and were not opened. Currency is as shown: `$` (USD), `Rs.` or `₹` (INR).

### a. Keycap set with a split spacebar and 1.25u bottom-row keys

| Item | Shop | URL | Price (as shown) | Covers | Stock | Status |
|---|---|---|---|---|---|---|
| Cherry PBT Split Spacebar Keycaps (convex 2.25u + 2.75u, Cherry profile, pair) | Keeb.io | https://keeb.io/products/cherry-pbt-split-spacebar-keycaps | $3.99 | Two split spacebars, 2.25u and 2.75u. Page: "Comes with stabilizer stems so they mount just like standard spacebars." No 1.25u keys. | "ADD TO CART" button shown; no sold-out text | **page-verified via phone, 2026-12-12** |
| Cherry Profile Double-Shot PBT Full Set Keycaps, Grey White and Blue (SKU PBT-12) | Keychron | https://www.keychron.com/collections/all-keycaps/products/double-shot-pbt-cherry-full-set-keycap-set-grey-white-and-blue | $39.99 regular | Only one version offered: "Full Set (218 keys)". The page's layout charts are images. The 2.25u, 2.75u and 1.25u counts could not be read from them. No separate 60% kit. | "Add to Cart" button shown; no sold-out text | **page-verified via phone, 2026-12-12**; kit counts not confirmed |
| NicePBT Noel, Latin legends (Cherry profile) | Cannonkeys | https://cannonkeys.com/products/nicepbt-noel | Rs. 7,600.00 (INR storefront) | Page text: "Keycap Profile - Cherry"; "Spacebars Included - 1.25u, 2u, 2.25u, 2.75u, 6.25u, 7u"; "Shifts Included - 1.25u, 1.75u, 2u, 2x 2.25u, 2.75u"; "Novelties - Esc, ANSI Enter, Bottom Row (1.25u, 1.5u)"; "The kit even includes split spacebars". Quantities per size not stated. | "Add to cart" shown; "Pickup available at RI Warehouse, Usually ready in 2-4 days" | **page-verified via phone, 2026-12-12**; 1.25u count not confirmed |
| Cerakey H set split spacebar (ceramic; 2.25u + 2.75u + extra B) | Cerakey | https://www.cerakey.com/products/h-set-split-spacebar | not shown | profile not confirmed | not shown | snippet only |
| Wooting Double-Shot PBT (includes split-spacebar keys) | Wooting | https://wooting.io/product/wooting-double-shot-pbt-backlit-keycap-set | not shown | snippet says 2.75u, 1.25u, 2.25u split-spacebar keys; compatibility with this board not confirmed | not shown | snippet only |
| Cherry split spacebar kit (Epomaker module) | Epomaker | https://epomaker.com/products/epomaker-split-spacebar-module | not shown | convex 2.25u and 2.75u split spacebars, black or white | not shown | snippet only |

Notes:
- The USD option is Keeb.io ($3.99) plus Keychron ($39.99). The Keychron 1.25u count is still unconfirmed.
- The Cannonkeys NicePBT Noel page text says it includes split spacebars and 1.25u bottom-row keys. Its price is only
  shown in INR (Rs. 7,600.00) and no conversion rate was checked, so it is not put into the USD total.
- On the Keychron page, tapping a layout tab ("100% / TKL / 60%") opened the Keychron home page. No product was
  added or bought.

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
| Budget linear, 5-pin, pre-lubed, 50gf | Gateron Milky Yellow Pro V2 Linear Switches, 72PCS (GUYEKS) | Newegg | https://www.newegg.com/p/pl?d=gateron+milky+yellow+pro+70+pcs (Newegg search results, opened on phone; the product page itself would not open) | $36.99, FREE SHIPPING from United States | 72 | **page-verified via phone (search results), 2026-12-12**; listing page not opened |
| Same search, second seller | Gateron Milky Yellow Pro V2 Pre-lubed 5-Pin 50gf Linear Switches for All MX | Newegg (seller in Hong Kong) | same search URL as above | $50.18, FREE SHIPPING from Hong Kong | not shown | **page-verified via phone (search results)** |
| Budget linear (3-pin) | Gateron Linear Yellow, OEM | Newegg | not captured | $37.09 | 70 | snippet only; 3-pin, check PCB |
| Budget linear | Gateron Oil King (price from Divinikey; not the 70-pack) | Divinikey | https://divinikey.com/collections/staff-pick-switches/products/gateron-oil-king-linear-switches | $11.70 per 18 ($0.65 each) | 18 (70 not offered in snippet) | snippet only |
| Budget linear | Gateron Oil King | Newegg | not captured | not shown | 70 | 70-pack exists; price not seen |
| Tactile | Gateron Jade Series 3.0 Brown | Newegg | not captured | $56.99 | 72 | snippet only; check switch type |
| Tactile | YIMAGUJRX V2 Holy Panda, 3-pin | Newegg (third party) | not captured | $68.99 | 70 | snippet only; check seller |
| Clicky | Kailh Box Jade, plate-mounted | Newegg | not captured | $82.99 | 75 | snippet only; switch type not confirmed in the results |
| Clicky | Kailh x NovelKeys Box Jade | Drop | https://drop.com/buy/kailh-x-novelkeys-box-jade-mx-mechanical-switches | price hidden until login | 70, 90 or 110 | snippet only |

Notes:
- The link https://www.newegg.com/p/3C6-00S7-006Y3, given in the earlier search results, is a dead page on the phone
  ("Sorry, We can't find this Item"). Do not use it.
- Switch type labels (for example "Brown" for Gateron Jade) were taken from listing names, not from the switch
  specs; check the listing.
- Oil King's 55gf and 5-pin pre-lube come from a Newegg/Desertcart listing snippet, not from Divinikey. A 70-pack at
  Divinikey's $0.65 each would be about $45.50, but Divinikey does not show a 70-pack, so that is arithmetic, not a
  listed price.
- kbd.news lists market averages (Box Jade $0.38, Gateron G Pro 3.0 Brown $0.18 per switch from four offers each);
  these were not checked against a shop page.

### d. PCB-mount (screw-in) stabilizers

| Item | Shop | URL | Price (as shown) | Sizes | Status |
|---|---|---|---|---|---|
| Durock V2 Stabilizers Screw-In, 2U variant | Divinikey | https://divinikey.com/products/durock-v2-stabilizers-screw-in | Rs. 400.00 (regular price, 2U variant) | Variants 2U, 6.25U, 7U; colours Smokey Clear, Clear, Black. Page does not say how many units a 2U option contains. | **SOLD OUT** ("Sold out" button, disabled) | **page-verified via phone, 2026-12-12** |
| Durock Clear Screw-In Stabilizers V2 | StackSKB | https://stackskb.com/product-category/stabilizers/?mfr=durock | ₹1,595.00 to ₹2,365.00 (Inc. GST), "Price range" shown on the card | Option list not opened (the Select options control did not open here). Pack contents not confirmed. | "Select options" shown (in stock per listing) | **page-verified via phone (category card)**; variant not confirmed |
| Genuine Cherry MX Plate Mount Stabilizers 2U | StackSKB | (category page above) | ₹100.00 (Inc. GST) | 2U, plate-mount | "Add to basket" shown | **page-verified via phone (category card)**; plate-mount, NOT for this board |
| Durock V2 screw-in, clear, 4 x 2u | Central Computer | https://www.centralcomputer.com/durock-v2-screw-in-stabilizer-clear-4x-2u-stabilizers-1x-6-25u-7u-stabilizer.html | not shown | 4 x 2u + 1 x 6.25u/7u | snippet only |
| Durock V3 screw-in stabilizers | Divinikey | https://divinikey.com/products/durock-v3-stabilizers-screw-in | not shown | 4 x 2u, 1 x 6.25u, 1 x 7u; or single 2u; designed for 1.6 mm PCB | snippet only |
| Everglide PCB-mount screw-in set | Drop | https://drop.com/buy/everglide-pcb-mount-screw-in-stabilizer-set | not shown | sizes not confirmed | snippet only |
| Akko screw-in stabilizer | Akko | https://akkogear.eu/products/akko-screw-in-stabilizer | not shown | sizes not confirmed; no washers included | snippet only |

Notes:
- The Durock sizes found are 2u, 6.25u and 7u. The 2.25u and 2.75u positions use 2u units (see section 1), so the
  2u options are the ones to buy. This is unverified (see caveats).
- The Divinikey Durock V2 2U variant was sold out on 2026-12-12, so the StackSKB listing is the only Durock
  screw-in price found that is in stock.
- Clip-in (plate-mount) stabilizers are not suitable while the design has no plate.

---

## 3. Recommended basket (revised 2026-12-12)

| Part | Item | Shop | Qty | Price (as shown) | Subtotal (USD) | Status |
|---|---|---|---|---|---|---|
| Split spacebar pair, 2.25u + 2.75u | Cherry PBT Split Spacebar Keycaps | Keeb.io | 1 pair | $3.99 | $3.99 | page-verified via phone |
| Base set (Cherry profile, full set) | Cherry Profile Double-Shot PBT Full Set Keycaps, Grey White and Blue | Keychron | 1 | $39.99 | $39.99 | page-verified via phone; 1.25u count not confirmed |
| Switches, linear, 5-pin, pre-lubed, 72 pc | Gateron Milky Yellow Pro V2 Linear Switches, 72PCS (GUYEKS) | Newegg | 1 | $36.99 | $36.99 | price from Newegg search results; listing page not opened |
| Screw-in stabilizers, 6 x 2u | Durock Clear Screw-In Stabilizers V2 | StackSKB | 1 variant (to be chosen) | ₹1,595.00 to ₹2,365.00 (Inc. GST) | not priced in USD | page-verified range; the variant with at least 6 x 2U is not confirmed |
| Optional 1.25u spare, only if the full set has fewer than 8 x 1.25u | not priced | | 0 to 1 | not found | not priced | unconfirmed |

**Known USD total: $80.97** (keycaps $43.98 + switches $36.99), plus the stabilizers (INR, see above), any extra
1.25u keycap, shipping and import duty or tax. Not included: any shipping cost (not shown on the pages checked).

Alternative keycap route (INR): Cannonkeys NicePBT Noel, Latin, Rs. 7,600.00. Its page text lists split spacebars and
1.25u bottom-row keys, and it is in stock. This replaces the Keeb.io and Keychron pair. It is not converted to USD.

Why this basket:
- Keycaps: the Keeb.io pair is the only confirmed 2.25u + 2.75u split-spacebar product with a page price. The Keychron
  set is the only USD full set priced. Its split bar and 1.25u counts are not confirmed.
- Switches: the 72-pack at $36.99 is the lowest USD price on a 70-plus linear pack found on the phone. It is linear;
  tactile or clicky users should use the alternatives in section 2c.
- Stabilizers: 6 x 2u needed. The StackSKB Durock V2 listing is in stock but the variant contents are not confirmed.
  Divinikey's Durock V2 is sold out.

---

## 4. Caveats

- **Prices and stock change.** Every price here is from 2026-12-12. Check each listing before buying.
- **Phone-verified pages.** The rows marked "page-verified via phone" were opened on the owner's phone on
  2026-12-12. Newegg listing pages would not open; their prices are from search results. StackSKB variant options
  would not open.
- **Check kit contents before buying.** For the Keychron set, the 1.25u and split-bar counts are inside images and
  could not be read. For the Cannonkeys set, quantities per size are not stated. If a set has fewer than 8 x 1.25u,
  buy one more 1.25u bottom-row key of the same profile.
- **Row and profile.** Cherry and OEM profile keycaps are row-specific. Bottom-row keys must be bottom-row keycaps.
  A DSA or XDA set avoids the problem but looks different.
- **Stabilizer type.** Confirm the PCB has screw holes for PCB-mount (screw-in) stabilizers before buying. The design
  has no plate, so clip-in stabilizers do not fit. Check the stabilizer footprint in KiCad. StackSKB's
  "Genuine Cherry MX Plate Mount Stabilizers 2U" is plate-mount and must not be bought for this board.
- **2u stabilizers on 2.25u and 2.75u keys are unverified.** This came from the project coordinator, not from any
  page opened. Confirm on a stabilizer product page that the kit has at least 6 x 2u units (housing spacing 23.8 mm).
- **Indian storefronts.** Divinikey and Cannonkeys show INR prices in this session, and StackSKB shows ₹ prices
  including GST. No exchange rate was checked, so INR items are not in the USD total.
- **Shipping and duties.** Not included in any total.
- **Switch types.** Some switch type labels (Box Jade, Gateron Jade "Brown") came from listing names and need
  checking against the spec sheet.
- **Not checked.** Cerakey, Wooting, Epomaker, Central Computer, Drop, Akko and the switch and keycap rows marked
  snippet only were not opened. Meckeys and Rectangles were not opened on the phone.
