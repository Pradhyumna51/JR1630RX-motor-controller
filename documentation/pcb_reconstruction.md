# Reading the board
Use [probe map](probe_map.html) with IMG_3642 rear. Front throughout means IMG_3627 rotated 180°, white at upper left, red at lower right. Rear as filed has J1 at left with +BAT at top. The views swap axes and reverse both. Coordinates in the map locate regions, not calibrated test points. Pin numbers inferred from dots, U4 notch and square land. No meter-confirmed board nets.


[Macro update](macro_review.md) covers the new tentative M_LOGIC and M_FILTER groups and the remaining 25 open terminals.

## A • Supply
P1 negative horizontal blade on left, positive vertical on right by printed signs. Each blade has two legs. J1 counted left to right on front. Rear top pad runs to near F1 leg. A clearance separates far leg on broad P1+ region. Test both sides independently, since intact F1 can hide which side is which. J1 VSS appears on a return area, VDD and ROCK have short rear lands. No evidence that VDD is logic level. C2 220 µF and 25 V indications, C3 47/10 V local can. Compare each side of U3 to these, U2.4 and U2.7. No proven regulator pin numbering.
## B/C • Logic and RF
U1 dot upper right. Top row left to right 7…1, bottom 8…14. U2 dot lower left. R5 near bus, C6 by VDD. Two routes in 42 connect U1 end vias to R14/15 region. The adjacent U1 vias fan toward the input resistor row. This distribution plus one standalone transceiver favors a controller over simple logic. No secure assignment of SPI pads at U1. Y1 is closer to U2 oscillator pair. Do not use the RF crystal as evidence of U1 clock.
## D/F • Output channels
U4 lower row 1…4, upper 8…5. On rear the square starts 1, adjacent column bottom up 8,7,6,5. Pairs 8/7 and 6/5 have separate broad routes to populated white contacts. Additional round lands appear unused. M2− M2+ and M3− M3+ are alternative printed rows, not evidence of independent bridges. Check spare lands before treating as parallel. C15 shows 0.33 µF 100 V NP in 31, consistent with suppression near M1. Its two rear pads straddle separate output regions.
## E • Relays
Rear photo 42, three-pad edge of each relay faces bottom. SARM 1c drawing rotated clockwise places NC to right and NO to left on two-pad edge, common below coil line. This is a prediction. Validate with rest continuity, especially as the rear trace on JK1 left throw is narrow. Top copper under relay bodies unavailable. JK2 common pours to M1 horizontal blade region and JK1 common toward vertical blade region. JK2 outer coil pad has long thin route toward Q bank. D2/D4 may clamp coils. Q4 gate-like narrow route and two larger power regions fit a switched return. D1 outer pins appear joined, compatible with dual power diode. No gate, polarity or protection rating assumed.
## G/H • Interfaces
Three R/C channels C7–9 and R2–4 are likely switch conditioning. No established encoder, shunt, speed sensor or service connector. F1 yellow disk could be resettable protection. Empty Q5 via field, Q6, D6, C19 and adjacent passives look like assembly options. No basis to populate them. Debris by U1 and discoloration at P1/sink require inspection. No proof of damage.
