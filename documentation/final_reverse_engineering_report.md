# JR1630RX • Engineering findings

[U1 manufacturer lead and programming risks](U1_support_route.md) | Bilingual photo request (retained locally) | Unsent email with PDF (retained locally)

28 December 2026 · Photograph-based survey · No energized testing

[Third pass](macro_review.md) - [Photo-guided test record](U1_bench.html) - [25 current open pins listed by circuit](macro_review.md#what-remains-open)

## Reprogramming the original controller
U1 is the likely host. Its memory technology and programming interface remain unidentified. A programmer cannot be selected safely. The three radio signals on U2 are runtime communications. The [programming assessment](programming_decision.md) explains which observations could change this conclusion. Use the [aligned photo viewer](logic_inspector.html) and [historical open-pin review](../research/helium_pin_review.md) to follow the traces. A [bilingual manufacturer inquiry](manufacturer_inquiry.txt) is drafted and unsent.

## Troubleshooting
**The most useful split for troubleshooting is between the white connector driven by U4 and the M1 blades near the two relays.** A failure confined to one output warrants tracing that branch before replacing the radio or controller. The actual loads remain unidentified. There is no failure history or resistance log to identify a failed part.

## What the evidence establishes
The board says JR1630RX. IMG_3652 supports date code 20170811. IMG_3627 shows the component layout, IMG_3628 and IMG_3642 show the rear. IMG_3645 confirms the radio. The first thirteen photos and [twelve additional photos](../research/new_photos.tsv) are preserved in [photo inventory](../research/pcb_photo_inventory.md) and [hash list](../research/photos.tsv).

Area | Conclusion | Confidence and boundary
---|---|---
Power | P1 carries polarity marks. J1 has seven positions. A branch likely runs through F1 to +BAT. | CONFIRMED markings, HIGH branch. Supply voltage, harness function and allowable current unknown.
U1 | 14 leads with a dot. Likely serial host, switch interpreter and motor control logic. | CONFIRMED lead count, MEDIUM function. Exact silicon remains unidentified.
U2 | XN297LBW, SOP8, three host signals. | CONFIRMED marking. 16 MHz is PanChip’s reference, Y1 appears marked 16.000 in IMG_3650. No evidence for a 10 MHz substitution.
U3 | 7530M, possible 3 V regulator. U3 right may feed U1.1 and C3 upper. | MEDIUM regulator function, LOW exact identification. No known replacement.
U4 | TA6586 confirmed in IMG_3651. Pins 5/6 and 7/8 appear routed to different white terminals. | HIGH visual evidence. Check both pairs before assuming steering duty.
JK1 and JK2 | Sanyou SARM-S-112D4 on JK1. JK2 appears similar. Two changeovers could reverse M1. | CONFIRMED first marking, HIGH second match, MEDIUM M1 model. Coil rating cannot determine board voltage.
Q4 and D1 | Heatsink devices consistent with a switched power stage and clamp. | MEDIUM function. No verified MOSFET code, pin order, PWM or protection limits.

The [FCC comparison](../research/fcc_analysis.md) resolves an important discrepancy. The family statement includes JR1630RX, yet the photographed item is a JR1806TX handheld transmitter. The two boards differ visibly. Its 3 V rating, reference designators and firmware version are unusable as receiver specifications.

## What to check next
First obtain the rating label, harness diagram and historical symptom. With the board isolated and verified discharged, follow the [bench card](safe_testing_procedure.md) and [interactive pad map](probe_map.html). Prioritize shared shorts and F1. Then verify U4 output pairs, the two JK commons and the U3 supply paths. The [U1 comparison](../research/U1_analysis.md) specifies which pads discriminate among common package layouts. No board power, coil stimulation, firmware access, destructive marking recovery or ESP32 wiring is justified here.

IMG_3648 shows exposed material and green deposits along the edge below Q1. Inspect before probing. If one channel is intermittent, inspect blade joints and contamination before rework. No photo alone proves corrosion or a burnt device. Follow the [fault tree](fault_diagnosis.md) and [repair decisions](repair_recommendations.md). The [ESP32 assessment](esp32_integration_feasibility.md) favors retaining the original controls and deferring any command injection.

## Scope of the drawing
[KiCad export](survey.pdf) contains a root and six sections with 39 survey symbols. [Interconnection map](interconnection_map.csv) contains 56 inferred links in 37 groups plus 25 open pins. All groups match the exported XML. ERC flags 22 of the original 40 unassigned pins and three later terminals. No physical net has been checked with a meter. Passive survey pins do not model electrical drive conflicts. No SPICE model or simulated load result is claimed.

H_ marks a strongly supported visual group. M_ marks an inferred group. Secondary components on strong routes can have lower confidence in the CSV. Bare pins are unresolved. J2, AE1 and TP1 are local identifiers. Q and D pad letters are physical positions only. See [second pass](second_pass.md), [reconstruction notes](pcb_reconstruction.md), [block diagram](system_architecture.md), [interfaces](communication_interfaces.md), [component sheets](../research/component_datasheets.md), [evidence ledger](evidence_ledger.csv) and [open questions](unresolved_questions.md).
