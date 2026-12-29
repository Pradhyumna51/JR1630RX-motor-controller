# Reference limits and board comparison
## U2 • CONFIRMED marking
[PanChip XN297L](https://www.panchip.com/static/upload/file/20220915/1663227068200329.pdf) saved as XN297L.pdf. Printed pp 3–5, 34, 36. IMG_3633 shows XN297LBW. SOP8 pins 1 CSN, 2 SCK, 3 bidirectional DATA, 4 VDD, 5 XC1 input, 6 XC2 output, 7 VSS, 8 ANT. Supply 2.3–3.3 V, absolute VDD and input ceilings 3.6 V. GFSK, 250 kb/s, 1 or 2 Mb/s capabilities. Three host wires, no separate CE or IRQ pad on this package. Figure 9-2 shows 16 MHz resonator, two load caps, series resistor on XC2 and 1 µF bypass. IMG_3636 C13/R6/C12 and C6 fit these roles. R6 looks like 511 read from opposite side (510 ohm hypothesis). No confirmation of installed cap values or crystal frequency. Never transfer QFN numbering.
## U4 • HIGH
[TA6586, Wuxi, July 2011, mirrored sheet](https://components101.com/sites/default/files/component_datasheet/ta6586-datasheet.pdf) saved as TA6586.pdf. Use pp 1–2. Marking consistent in 31/36/37, DIP8 notch and copper agree. No proof of die source. BI 1, FI 2, GND 3, supply 4, FO 5/6, BO 7/8. Recommended feature range 3–14 V. Absolute 15 V and 9 A. Thermal copper required, no board current rating derivable. Sheet lists thermal shutdown, current limit, short protection and clamps. At 6 V test condition VIH min 2.2 V and VIL max 0.7 V. No verified PWM rate for this assembly. Ignore unrelated circuitry later in mirrored document.
 
FI BI | FO BO | Effect on external load
---|---|---
00 | Z Z | coast
10 | H L | polarity A
01 | L H | polarity B
11 | L L | dynamic braking

C16 near supply and C17 spanning output region fit bypass and suppression. Paired output copper is stronger evidence than connector names alone. Input duty cycling may alternate drive/coast or drive/brake. Neither PWM nor vehicle motion direction established.
## JK1 and JK2
[Sanyou SARM v1.4](https://www.sanyourelay.ca/public/products/pdf/SARM.pdf) saved as SARM.pdf pp 1–2. JK1 SARM-S-112D4 clear in 40, JK2 same family and apparently same code in 27/38. S = flux proof, 1 pole, 12 V nominal, D 0.8 W, no M/B means Form C changeover, 4 contact material option. 180 Ω ±10% at 20 °C, 66.7 mA nominal. 15 A at 14 VDC resistive, 210 W maximum in this edition. Do not apply as inductive breaking or stall rating. Bottom view 1c shows common centered beyond coil pads. Outer pair opposite coil are throws. Measure before using. S is not the washable SH option.

IMG_3651 clearly shows TA6586. The 16.000 reading in IMG_3650 and 511 code on R6 support the radio application circuit. See [macro review](../documentation/macro_review.md) for sources.

## U3 • LOW part match
IMG_3656 resolves 7530M. The [reference comparison](../documentation/macro_review.md) suggests a 3 V part. A 75xx-style LDO is plausible from package, neighboring C2/C3 and RF rail requirements. Manufacturer and pin order remain open. A three-lead transistor or other pass element remains possible. Determine by tracing tab and all three legs. Do not substitute a generic regulator.
