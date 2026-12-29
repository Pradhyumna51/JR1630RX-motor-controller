# JR1630RX · Macro evidence and open pins

[Programming decision](programming_decision.md) · [Test order](U1_checks.csv) · [Drawing](survey.pdf) · [Interconnection map](interconnection_map.csv) · [Original file hashes](../research/new_photos.tsv)

## Component face

Use the orientation below. The upper row is **7 6 5 4 3 2 1**. Lower row is **8 9 10 11 12 13 14**. The dot is above pin 14, next to pin 1. No readable logo or part number. Texture and reflections do not establish deliberate removal of a marking.

![U1 from IMG_3644](../research/extracted/44.jpeg)

IMG_3645 shows roughly 45 pixels between adjacent U2 lower leads and 45 between the first three visible U1 lower leads at a 577-pixel display width. The [PanChip outline, printed p36](../research/XN297L.pdf) specifies 1.27 mm pitch. This supports an SOP14-class U1. Perspective and the short span limit precision. No footprint was assigned.

## Two revisions to the schematic

| Group | Physical observation | Explicit limit |
|---|---|---|
| M_LOGIC | [43](../research/extracted/43.jpeg), [44](../research/extracted/44.jpeg), [56](../research/extracted/56.jpeg) show a wide diagonal copper area from U3 right toward the dot-end upper lead U1.1 and upper C3 land. C3's stripe faces the opposite land. | Medium confidence. Shadow, deposits and the can hide sections. Check all three independently. This group remains separate from U2.4. |
| M_FILTER | [47](../research/extracted/47.jpeg) and [48](../research/extracted/48.jpeg) show the lower C3 area continuing toward the left pads of C9, C8 and C7. Their right pads have distinct tracks to three vias. | Medium confidence. Silkscreen crosses the apparent shared copper. Check each left pad against C3 lower and its neighbors. No merge with U1.14, U2.7, U3 left or battery negative. |

U3 reads **7530M** with an S-like logo. A [marking index](https://smdmark.com/en/manufacturer/~84dd_~7bad_?p=2) lists BRCO7530MT. The [PTAP27530MT / BRCO7530MT sheet, pp1–2](https://download.wanwang.xin/contents/sitefiles2071/10356524/files/913179..pdf?auth_key=1774862432-63906221a522435191a8c3b784e79c94-0-6c7cc4b1d2ab83fccd96822eda825d6a&response-content-disposition=inline%3Bfilename%3DPTAP27530MT.pdf) gives GND, VIN, VOUT in that order and 3.00 V nominal. This is a comparator. The logo and lot code have no established manufacturer match. The supplier link may expire. The left-hand pair of vias projects to front (620,1767) and (623,1722) near U3 left. A rear plane is visible, with its exact extent unresolved. A 3 V logic domain fits the radio's 2.3–3.3 V range. No supply or programming voltage has been measured or authorized.

## What remains open

[Pin history](pin_history.csv) tracks all 40 original and six additional open terminals across the three passes.

The previous 32 ERC findings comprised 26 original terminals plus six new ones. Four original terminals gained assignments here (U3 right, U1.1 and both C3 ends), along with the three new capacitor left ends. **22 original plus 3 new remain open**. The 25 findings are all unconnected survey pins. No no-connect markers were added.

| Count | Terminals | Most informative comparison |
|---|---|---|
| 5 | U1.4–6, 12, 14 | Test 14 against return first. Compare 12 with R2 left. If both fit, 4–6 are candidates for three radio signals under a one-function-per-pin assumption. |
| 3 | U2.1–3 | Matrix against U1.4–6 and then other U1 pins if unresolved. The visible trace at 6 curves toward U2 and disappears under its body. No ordering follows from this. |
| 3 | U3 left, center, tab | Test left against U2.7, center against tab and the adjacent reservoir. Keep tab separate until checked. |
| 8 | J1.1,2,3,5,6 and R2–4 right | Three parallel tracks approach the header. The housing hides the final bends. Compare all three resistor ends with H/L, S/F, S/B and ROCK before assigning switches. |
| 3 | Q1 lower left, Q2/Q3 paired right | Check returns separately, especially the damaged edge. |
| 3 | JK1.5, JK2.4 and Q4 center | Check the unpowered contact network and power buses independently. Survey relay positions remain provisional. |

## Markings and condition

[45](../research/extracted/45.jpeg) and [46](../research/extracted/46.jpeg) show XN297LBW, R5 marked 472 and inverted R6 marked 511. [50](../research/extracted/50.jpeg) is consistent with 16.000 on Y1 and 102 on R14/15. This supports PanChip figure 9-2. The crystal is associated with the radio. [51](../research/extracted/51.jpeg) confirms TA6586. [52](../research/extracted/52.jpeg) shows JR1630RX and 20170811. [55](../research/extracted/55.jpeg) shows M4 STC on D2/D4. Q1 and Q2 display Y1, a nonunique marking. D3 appears marked T4. R8, R2 and R4 read 103, R3 is partially obscured, R11 and R12 read 511. Code values are nominal only.

**Inspect before probing.** [48](../research/extracted/48.jpeg) and [49](../research/extracted/49.jpeg) show reddish exposed material and green deposits below Q1 toward J1. The edge strip and the adjacent Q1 single-pad route must be checked separately. Bright material near U1 pins 5/6 and 2/3 and between the first two rear D1 joints in [42](../research/extracted/42.jpeg) deserves magnification. No short, open or corrosion depth is established. Stop for loose metal, lifted tracks or damp residue. No scraping, power or rework.

