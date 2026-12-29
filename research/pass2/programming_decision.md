# Programming Decision for JR1630RX

## Short Answer

No. On current evidence, the owner cannot reprogram the original `U1` MCU on the `JR1630RX` board like a normal MCU.

`U1` is an unmarked 14-lead SOP-like device with no exact part markings, the board has no clear programmer header, no verified board supply, no verified electrical continuity, and no recovery image. Original board preservation is mandatory, and firmware access, flashing, powered testing, and programmer hookups are prohibited. Every schematic connection cited here is inferred from the second pass, which supersedes the historical first pass backed up in [research/pass1](../research/pass1).

This decision document records evidence-based constraints, falsifiers, stock firmware preservation limits, practical routes to rewritable development without modifying the original board, and ordered observations referencing [safe_testing_procedure.md](safe_testing_procedure.md).

## Evidence Baseline

| Item | Current Status | Evidence Basis |
| --- | --- | --- |
| Project and board | Identified visually with tentative date | `JR1630RX`, red seven-position `J1` board, possible date `20170811` |
| `U1` package and markings | Unmarked and unidentified | Unmarked 14-lead SOP-like package, dot upper right on upright `27`, no exact markings |
| `U2` device | Verified IC identity, host unknown | Verified `XN297LBW` SOP8 with `1` `CSN`, `2` `SCK`, `3` bidirectional `DATA`, `4` `VDD` `2.3–3.3 V`, `7` `VSS`, host unknown |
| Programmer header | Missing | No clear programmer header identified |
| Board supply | Unverified | No verified board supply |
| Recovery image | Missing | No recovery image exists |
| Schematic baseline | Second pass supersedes first | Seven pages covering root and six sheets, `39` symbols, `35` net groups, `32` ERC open errors, `0` warnings |
| Pin mapping and continuity | All links inferred, unverified | `14` of `40` old pins tentatively mapped, `6` new unresolved `U1` pins, no actual continuity |
| Trace alignment tool | Observations only | [logic_inspector.html](logic_inspector.html) aligns traces using `18` landmarks and outputs observations, no firmware |
| Historical archive | Preserved backup | First-pass material backed up in [research/pass1](../research/pass1) |
| Preservation and test rules | Active hard boundary | Original board preservation required, no firmware access or flashing, no powered test or programmer hookups |

## Second-Pass Inferred U1 Pinout and Conditional Pin Budget

All entries below come from the second pass and remain inferred with no verified continuity.

| U1 Pin | Second-Pass Inferred Link | Current State | Continuity Verified |
| --- | --- | --- | --- |
| `1` | None resolved | Unresolved | No |
| `2` | `R4` left and `C9` right | Inferred | No |
| `3` | `R3` left and `C8` right | Inferred | No |
| `4` | None resolved | Unresolved | No |
| `5` | None resolved | Unresolved | No |
| `6` | None resolved | Unresolved | No |
| `7` | `R15` to `U4` `FI` | Inferred bridge control | No |
| `8` | `R14` to `BI` | Inferred | No |
| `9` | `R12` right | Inferred | No |
| `10` | `R11` right | Inferred | No |
| `11` | `R10` left to `Q1` | Inferred | No |
| `12` | Possible `R2` left via under package | Unresolved and uncertain | No |
| `13` | `R8` left from `JK1` throw | Inferred | No |
| `14` | None resolved | Unresolved | No |

Eight `U1` pins (`2`, `3`, `7`, `8`, `9`, `10`, `11`, `13`) have inferred links, and six pins (`1`, `4`, `5`, `6`, `12`, `14`) stay unresolved.

If there is no pin multiplexing and pin `12` is actually used by the possible `R2` left via under the package, the remaining pin budget is conditionally `1`, `4`, `5`, `6`, and `14` for two power pins plus three bus lines. If `U1` turns out to host `U2` (`XN297LBW`), those three bus lines could align with `U2` pin `1` `CSN`, pin `2` `SCK`, and pin `3` bidirectional `DATA`. That entire pin budget is uncertain because `U2` host identity is unknown, multiplexing is unchecked, `U1.12` is uncertain, and zero continuity has been measured.

## Constraints Blocking Normal Reprogramming

- **Unknown silicon and memory type.** Because `U1` carries no exact markings, it is impossible to verify its manufacturer, part number, pinout, memory technology, programming protocol, or required toolchain.
- **No clear programmer header.** No exposed programming header is identified on the board, and candidate programming pins cannot be treated as dedicated or conflict-free.
- **No verified board supply.** Although verified `U2` (`XN297LBW`) specifies `VDD` `2.3–3.3 V` on pin `4`, the board supply itself is unverified, leaving safe operating and programming voltage conditions unknown.
- **Unverified schematic topology.** The second pass still contains `32` ERC open errors and `0` warnings across seven pages, with `14` of `40` old pins tentatively mapped, `6` unresolved `U1` pins, and no actual continuity.
- **No firmware recovery image.** No stock binary exists, so there is no fallback path to restore original board behavior.
- **Preservation and safety rules.** Original board preservation is mandatory, ruling out firmware access, flashing, powered tests, programmer hookups, and destructive inspection on the original unit.
- **Observation-only tooling.** [logic_inspector.html](logic_inspector.html) aligns traces using `18` landmarks and outputs observations only. It provides no firmware readout or programming capability.

## Comparison Devices Only

The parts below are **comparison devices only**. There is **no confidence** that `U1` matches any specific part listed here. Each comparison uses the observed dot upper right on upright `27` orientation and unverified second-pass inferred links.

| Device | Package and Memory Facts | Cited Pin and Interface Facts | Comparison Against Current U1 Evidence |
| --- | --- | --- | --- |
| Microchip `PIC16F1503` | Flash, `XC8`, [product page](https://www.microchip.com/en-us/product/PIC16F1503) and [datasheet PDF](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/40001607D.pdf) | `1` `VDD`, `14` `VSS`, `4` `RA3` input-only (`p97`) and `MCLR/VPP`, `12` and `13` ICSP clock/data | Pins `1`, `4`, and `14` are unresolved, `12` has an uncertain possible `R2` left link, and `13` has an inferred `R8` left link from `JK1` throw. Even under this comparison, no clear programmer header and no verified continuity exist. |
| Padauk `PFS154` | SOP14, MTP, [product page](https://www.padauk.com.tw/en/product/show.aspx?kind=42&num=66) and [datasheet PDF](https://www.padauk.com.tw/upload/doc/PFS154%20datasheet_EN_V106_20230322.pdf) | `VDD` pin `4`, `GND` pin `11`, pin `7` `PA5` open drain only | Inferred `U1.11` to `R10` left to `Q1` conflicts conditionally with `GND` on pin `11`. Pin `7` open drain only would also need checking against the inferred `U1.7` to `R15` to `U4` `FI` path once continuity and `U4` needs are known. |
| Padauk `PMS154C` | SOP14, OTP, [datasheet PDF](https://www.padauk.com.tw/upload/doc/PMS154C%20datasheet_EN_V106_20230629.pdf) | Same supply pair as `PFS154` (`VDD` pin `4`, `GND` pin `11`) | Shares the conditional conflict between inferred `U1.11` to `R10` left to `Q1` and `GND` on pin `11`. As an OTP device, a matching part would not support normal erase-and-reprogram iteration. |
| Sonix `SN8P2501BS` | Memory not asserted here, [datasheet](https://www.sonix.com.tw/files/1/4D9401F488EAA679E050007F01002474) | `p7/9` lists pin `7` `P1.1` as input only | Conflicts with inferred bridge control on `U1.7` (`R15` to `U4` `FI`) if continuity confirms that link under the current orientation. |
| Nyquest `NY8A054D` | Memory not asserted here, [datasheet PDF](https://www.nyquest.com.tw/upload/2023_02_243/NY8A054D_v1.4_.pdf) | Datasheet `1.3` lists `SOP16` or `SOP8` only | Package mismatch against the observed 14-lead SOP-like `U1` package. |

Taken together, the comparison devices show why normal reprogramming cannot be assumed. Even among common comparison parts, package options exclude `NY8A054D` under datasheet `1.3`, input-only pin `7` conflicts with inferred bridge control on `SN8P2501BS`, supply-pin placement (`GND` pin `11`) conflicts conditionally with inferred `U1.11` on `PFS154` and `PMS154C`, `PMS154C` is OTP rather than rewritable, and `PIC16F1503` ICSP pins (`12`, `13`, and `4` `MCLR/VPP`) lack a clear programmer header and overlap with unresolved or inferred board traces.

## Falsifiers

Because no continuity is verified and `U1` is unmarked, both the current "not reprogrammable like a normal MCU" posture and every comparison hypothesis remain testable through explicit falsifiers.

| Falsifier | What It Would Falsify | Current Evidence Status |
| --- | --- | --- |
| Verified exact `U1` marking matching a documented rewritable MCU with published programming interface | The unknown-silicon blocker for considering reprogramming | Not met, `U1` is unmarked |
| Verified `U1` orientation differing from dot upper right on upright `27` | All current pin-number alignments and comparison conflicts | Not shown, dot upper right on upright `27` is the working visual reference |
| Confirmed continuity from `U1.11` to `R10` left and `Q1` rather than ground | `PFS154` and `PMS154C` supply-pair fit (`VDD` `4`, `GND` `11`) | Inferred only, no actual continuity |
| Confirmed output bridge-control continuity from `U1.7` through `R15` to `U4` `FI` | `SN8P2501BS` pin `7` `P1.1` input-only fit, and triggers review of `PFS154` pin `7` `PA5` open drain only | Inferred only, no actual continuity |
| Confirmed 14-lead SOP-like `U1` package identity | `NY8A054D` under datasheet `1.3` (`SOP16` or `SOP8` only) | Visually SOP-like 14-lead, exact part still unverified |
| Evidence that `U1.12` does not connect to `R2` left, that pins are multiplexed, or that `U1` does not host `U2` | The conditional five-pin budget on `1`, `4`, `5`, `6`, and `14` | Uncertain, `U1.12` and `U2` host stay unresolved |
| Confirmed `U1` pins `1`, `4`, `5`, `6`, and `14` failing to carry two power pins plus `U2` `CSN`, `SCK`, and bidirectional `DATA` | The assumption that `U1` hosts `U2` without multiplexing | Unverified, all five pins unresolved and `U2` host unknown |
| Verified `U1` identity matching an OTP part such as `PMS154C` | Any expectation of normal erase-and-reprogram use of original `U1` | Unknown, no exact markings |
| Verified clear programming header wired to documented ICSP-like pins (for example `12`, `13`, and `4` `MCLR/VPP` only if `U1` were proven `PIC16F1503`) plus verified supply compatibility | The missing-interface and supply blockers for that silicon | Not met, no clear programmer header and no verified board supply |

## Stock Firmware Preservation

Stock firmware preservation is a hard constraint rather than an optional safeguard.

- No recovery image exists for the original `U1` device.
- No firmware access, readout attempt, or flashing is permitted on the preserved board.
- Without a verified recovery image, any erase or write attempt against an original MCU risks permanently losing stock behavior.
- If `U1` were an OTP part such as [PMS154C](https://www.padauk.com.tw/upload/doc/PMS154C%20datasheet_EN_V106_20230629.pdf), normal reprogramming would not be possible at all even without preservation limits.
- Neither the archived first pass in [research/pass1](../research/pass1), the current seven-page second-pass schematic, nor [logic_inspector.html](logic_inspector.html) stores, extracts, or reconstructs firmware.

## Practical Routes to Rewritable Development Without Modifying the Original Board

### Route 1 Build a Separate Rewritable Development Board

Keep the original `JR1630RX` board unmodified as a physical reference and develop firmware on a separate board built around a known, documented, Flash-based MCU with an exposed programming header and standard toolchain. As an example of a documented comparison part rather than an identification claim, [Microchip PIC16F1503](https://www.microchip.com/en-us/product/PIC16F1503) ([datasheet PDF](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/40001607D.pdf)) provides Flash memory, `XC8` support, and documented ICSP pins (`12`, `13`, and `4` `MCLR/VPP`). Pairing a known Flash MCU with a known `XN297LBW` wiring plan based on verified `U2` pins (`1` `CSN`, `2` `SCK`, `3` bidirectional `DATA`, `4` `VDD` `2.3–3.3 V`, `7` `VSS`) enables normal rewrite-and-test cycles while protecting the original unit. Full functional replication still requires resolving the board supply, `U2` host behavior, `J1` interface, and inferred peripheral nets.

### Route 2 Source a Separate Donor JR1630RX Board

If invasive inspection or destructive part identification ever becomes necessary, perform it only on a separately acquired donor board of the same `JR1630RX` red seven-position `J1` revision (`20170811` if matched) while keeping the original unit intact. Even on a donor board, normal reprogramming of original `U1` still depends on discovering its true part identity, confirming Flash versus MTP versus OTP memory, verifying supply rails, and resolving whether a programming interface exists.

### Route 3 Complete Non-Invasive Schematic Convergence First

Before locking a replacement board design, finish resolving the open visual evidence on the current seven-page second-pass schematic (`39` symbols, `35` net groups, `32` ERC open errors, `0` warnings, `14` of `40` old pins tentatively mapped, `6` unresolved `U1` pins) using [logic_inspector.html](logic_inspector.html) and its `18` landmarks. Keep [research/pass1](../research/pass1) strictly as historical backup rather than mixing old and new mappings.

### Route 4 Keep Original U1 Reprogramming Gated Off

Treat direct reprogramming of original `U1` as blocked unless every gate is simultaneously satisfied in writing and permitted by preservation policy. Those gates are exact verified `U1` identity confirming rewritable memory, verified board supply, verified pinout and continuity free of conflicts, accessible programmer interface, and a verified stock recovery image. None of those gates are met today.

## Ordered Observations Referencing safe_testing_procedure.md

All steps below respect the current bans on firmware access, flashing, powered tests, and programmer hookups. Any physical handling or later electrical check must follow [safe_testing_procedure.md](safe_testing_procedure.md).

1. **Verify working baseline and backup separation.** Confirm [research/pass1](../research/pass1) remains untouched as the historical backup and confirm active review uses only the second-pass seven-page schematic (`39` symbols, `35` net groups, `32` ERC open errors, `0` warnings, `14` of `40` old pins tentatively mapped, `6` unresolved `U1` pins).
2. **Audit U1 orientation and markings non-invasively.** Re-examine existing optical records of the unmarked 14-lead SOP-like `U1` package to confirm the dot upper right on upright `27` orientation and check for faint or angled surface markings, following the handling guidance in [safe_testing_procedure.md](safe_testing_procedure.md).
3. **Reconcile trace alignment landmarks.** Use [logic_inspector.html](logic_inspector.html) with its `18` landmarks to double-check every inferred `U1` link (`U1.2` to `R4` left and `C9` right, `U1.3` to `R3` left and `C8` right, `U1.7` to `R15` to `U4` `FI`, `U1.8` to `R14` to `BI`, `U1.9` to `R12` right, `U1.10` to `R11` right, `U1.11` to `R10` left to `Q1`, `U1.13` to `R8` left from `JK1` throw) and record the uncertain `U1.12` possible `R2` left via under the package strictly as observations, with no firmware claims.
4. **Trace unresolved U1 pins and verified U2 signals visually.** Follow `U1` unresolved pins `1`, `4`, `5`, `6`, `12`, and `14`, verified `U2` (`XN297LBW`) pins `1` `CSN`, `2` `SCK`, `3` bidirectional `DATA`, `4` `VDD`, and `7` `VSS`, and the red seven-position `J1` area to test visually whether `U1` hosts `U2`, whether multiplexing could apply, and whether any overlooked pads resemble a programmer header.
5. **Re-run the comparison-device falsifier check.** Compare the refreshed visual observations against `PIC16F1503`, `PFS154`, `PMS154C`, `SN8P2501BS`, and `NY8A054D` without assigning confidence to any specific part.
6. **Close ERC open errors on paper.** Update the seven-page second-pass schematic with verified visual observations under [safe_testing_procedure.md](safe_testing_procedure.md) to reduce the `32` ERC open errors and document remaining unknowns explicitly.
7. **Evaluate procedure-gated non-powered continuity only if approved.** Only when explicitly permitted under [safe_testing_procedure.md](safe_testing_procedure.md) and consistent with preserving the original board, target the highest-impact falsifiers first. Those targets are `U1.11` to `R10` left and `Q1`, `U1.7` to `R15` and `U4` `FI`, `U1.12` to `R2` left, the conditional power-and-bus group (`U1.1`, `U1.4`, `U1.5`, `U1.6`, `U1.14`), and verified `U2` pins `1`, `2`, `3`, `4`, and `7`. Keep powered tests, programmer hookups, firmware access, and flashing off limits.
8. **Select the rewritable development path.** Once visual and approved non-powered observations plateau, move forward with Route 1 (separate rewritable development board) or Route 2 (separate donor board) while leaving the original `JR1630RX` board unmodified.

## Decision Summary

- **Can the owner reprogram original `U1` like a normal MCU today?** No.
- **Is any comparison part identified as `U1`?** No. All five cited devices (`PIC16F1503`, `PFS154`, `PMS154C`, `SN8P2501BS`, `NY8A054D`) serve as comparison devices only with no confidence on any specific part.
- **What protects the original board?** Keeping it intact, refusing firmware access, flashing, powered tests, and programmer hookups, and maintaining separate historical ([research/pass1](../research/pass1)) and observation-only ([logic_inspector.html](logic_inspector.html)) records.
- **How should rewritable development proceed?** Use a separate rewritable development board or a separate donor unit, guided by ordered observations under [safe_testing_procedure.md](safe_testing_procedure.md).
