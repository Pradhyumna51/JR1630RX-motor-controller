# Interface register
Front J1 positions are local numbers counted from the nearest end to U1. Use the atlas to avoid mirror errors.

Pin | Legend | Interpretation and evidence needed
---|---|---
1 | H/L | probable speed choice, map to R2–4 network
2 | S/F | possible forward switch, confirm harness
3 | S/B | possible backward switch, confirm harness
4 | VSS | return candidate, check P1 negative
5 | ROCK | meaning unknown, optional function possible
6 | VDD | unknown power or enable, no logic voltage claim
7 | +BAT | likely F1 branch, verify both ends

U2 CSN selects transactions, SCK is host clock and DATA changes direction. No independent MOSI/MISO pair on SOP8. Trace continuity to U1 before any capture. Packet format, address, coding, command priority, acknowledgement and failsafe timeout are unknown. The supplied transmitter report p9 tests 2407, 2440 and 2473 MHz. These are reference frequencies only. Pairing instructions in its manual do not imply BLE.
 
Public model and firmware searches for JR1630RX, U1, MCU, schematic and GitHub found no authenticated matching image, debug pinout or source. A [retail guide, figure 4](https://manuals.plus/asin/B09GXK4FSW.pdf#page=5) references a 20201216 board, a reason to check revisions. No transfer of pin assignments. No debug header verified. Do not attach programming equipment, write registers, dump or flash firmware. Search outcome does not establish absence.
