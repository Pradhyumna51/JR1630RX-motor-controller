# U1 identification worksheet

[U1 manufacturer lead and programming risks](../documentation/U1_support_route.md) | Bilingual photo request (retained locally) | Unsent email with PDF (retained locally)

IMG_3633, 3636, 3641, 3643, 3644 and 3656 show seven leads per side, a dot and no reliable top code. No calibrated scale. The nearby U2 SOP8 provides a rough pitch comparison, insufficient to assign a JEDEC outline. Use 27 upright as in pcb_reconstruction.md. A bright fleck between top-row leads around 5/6 deserves a microscope check. It may be glare or debris.

See the [macro assessment](../documentation/macro_review.md) and [programming decision](../documentation/programming_decision.md). Check the revised assignments first.

Top from left | Bottom under it | Visual clue to test
---|---|---
7 | 8 | End vias. Long pair toward U4 through R15 and R14
6 | 9 | Top route from radio side, lower via toward R12
5 | 10 | Lower via toward R11, upper trace partly occluded
4 | 11 | Compare 4 to RF supply and 11 to return. Short track near R10
3 | 12 | Upper via by U3 and C3, no signal name
2 | 13 | Upper via by U3, lower trace bends toward R8 left
1 | 14 | Pin 1 dot and likely U3 right path. Test 14 against return

## Two falsifiable layout comparisons
These are reference patterns only. No marking or manufacturer tie. Apply only the low-energy restrictions and isolation checks in ../documentation/safe_testing_procedure.md. Measure all pins against U2.7, U2.4 and both pads of C3. A split supply or series element can hide VDD continuity. A direct short to the wrong verified rail is stronger evidence than absence of a beep.

- [Microchip PIC16(L)F1503 DS40001607D p3 and table 1](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/40001607D.pdf) uses 1 supply, 14 ground, 7 RC3, 8 RC2. Pin 8 also supports SDO. A dedicated bridge connection there would complicate simultaneous hardware serial output, though software serial remains possible. No ICSP pin should be driven.
- [Padauk PFS154 SOP14 p11](https://www.padauk.com.tw/upload/doc/PFS154%20datasheet_EN_V106_20230322.pdf) uses 4 supply, 11 ground, 7 PA5 and 8 PA3. PA5 output is open drain only. A confirmed pin 7 control path requires an external high-state mechanism for that example. R15 in series alone would not supply it. Check 11 to ground before interpreting R10 as a driven signal. A GND pin can feed a bias resistor.

Neither layout is an identification. Even a full match on supply pins leaves numerous ASIC and OTP alternatives. U2 SPI lines meeting three U1 pads would support host role, while termination elsewhere would reopen the simple logic theory. Do not use pin 1 as a supply based on a dot. No supported firmware source identified.

The latest [photo worksheet](../documentation/U1_bench.html) checks candidate rails then U1.12 and U2 functions. See the [comparison of identical 14-pin layouts](../documentation/programming_decision.md) before inferring memory type.
