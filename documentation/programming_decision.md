# Can this JR1630RX run my firmware?

[U1 manufacturer lead and programming risks](U1_support_route.md) | Bilingual photo request (retained locally) | Unsent email with PDF (retained locally)


**There is no verified way to rewrite the fitted U1 yet.** It appears to be the control chip. Its maker, memory type, programming protocol and protection settings remain unknown. Hold off buying a programmer or attaching a debug cable. An erase could permanently lose the vehicle's original behavior, including pairing and motor control.

[Latest photographs and trace evidence](macro_review.md) · [Photo worksheet](U1_bench.html) - [Blank CSV](U1_checks.csv) · [Photo viewer](logic_inspector.html) · [Unsent inquiry](manufacturer_inquiry.txt)

## What the photos settle

IMG_3644 gives a clear pin-one dot on a 14-lead package. No defensible part code is visible. IMG_3656 shows **7530M on U3**, the likely regulator. IMG_3645 shows **XN297LBW on U2**, the radio. Neither code identifies U1. The three lines CSN, SCK and DATA belong to the [radio's runtime interface](../research/XN297L.pdf). Even a complete trace to U1 would establish host wiring only. No documented update header, bootloader, board firmware package or approved programmer has been tied to this revision. J1 includes a battery-labelled contact.

## Why an exact identifier matters

Two real devices illustrate the problem. The [PIC16C505 pin diagram](https://ww1.microchip.com/downloads/en/DeviceDoc/30603b.pdf#page=1) and [PIC16F505 pin diagram](https://ww1.microchip.com/downloads/en/DeviceDoc/41226E.pdf#page=1) have the same power, port and programming positions across all 14 pins. The [C505 has one-time-programmable variants](https://ww1.microchip.com/downloads/en/DeviceDoc/40192D.pdf#page=5) and the [F505 uses Flash](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/41236E.pdf). Even mapping every pad could leave the rewrite question undecided. These are comparisons, with no manufacturer link to this receiver.

| Layout comparison | What would distinguish it on this board |
|---|---|
| [PIC16F1503](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/40001607D.pdf), Flash | Supply 1 and return 14 fit the leading hypothesis. Pin 4 is input-only in normal GPIO use. A direct line requiring it to drive U2 would contradict this example. Pin 13 appears loaded by R8 and pin 12 may reach R2. Neither should be driven on that assumption. |
| [NY8B062BS14](https://www.nyquest.com.tw/upload/2023_03_013/NY8B062B_v1.3.pdf), §§1.3–1.4 | Same supply pair. Pin 4 PA5 can sink current as an open-drain output. Check whether the radio line has a pull-up, including R5. This is a layout example from later documentation. The date and package do not establish that the device was fitted. |
| [PFS154](https://www.padauk.com.tw/upload/doc/PFS154%20datasheet_EN_V106_20230322.pdf), MTP and [PMS154C](https://www.padauk.com.tw/upload/doc/PMS154C%20datasheet_EN_V106_20230629.pdf), OTP | Both use 4 for supply and 11 for ground. A verified 1/14 supply pair would work against both. The R10 path at pin 11 alone could be a bias. PFS154 pin 7 is open drain and would need a high-state path for the inferred FI function. |
| [SN8P2501BS](https://www.sonix.com.tw/files/1/4D9401F488EAA679E050007F01002474) and [NY8A054D](https://www.nyquest.com.tw/upload/2023_02_243/NY8A054D_v1.4_.pdf) | The former's input-only pin 7 conflicts if it actively controls FI. The latter's listed package options exclude SOP14. |

## Shortest path to a decision

1. Seek a factory BOM, service document, or marked twin with the same date, board layout and components. Use the bilingual draft. A manufacturer's explicit identification of the fitted variant carries more weight than package similarity.
2. Have a qualified person inspect the edge damage first. Only if the [bench card](safe_testing_procedure.md) permits it, record the [isolated resistance checks](U1_checks.csv). Start with the supply and return. Follow pin 4 and the possible R5 pull-up next. No response on a resistance range is inconclusive. Do not use a programmer to identify unknown silicon.
3. With an exact part number, verify the memory variant, development tools, programming method, configuration restrictions and any factory recovery image. Check every shared load and supply path. A vendor update facility may accept only signed factory releases, which does not establish support for custom code.

**Flash or multi-time programmable** devices may allow repeated development with documented tools and compatible access. Preserve this board and evaluate on an uninstalled spare with a recovery plan. **Already programmed OTP or mask ROM** cannot support ordinary erase and rewrite cycles. With unsupported or unknown silicon, develop on a separate documented MCU board. Reusing these drivers still requires independent verification of the rails, switching polarity, safe reset states, interlocks and lost-radio behavior. No pin-compatible substitute is established.

