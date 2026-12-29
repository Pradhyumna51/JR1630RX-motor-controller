> Historical second pass. See [current results](macro_review.md) and [pin comparison](../research/helium_pin_review.md). All counts below describe the earlier drawing.

# JR1630RX Second-Pass Trace Reconstruction

## Scope and Preservation Constraints

This file records the second-pass image-based trace reconstruction for the original `JR1630RX` board with a red seven-position `J1` connector and possible date marking `20170811`. The second-pass dataset supersedes the first pass, which remains archived in `research/pass1`.

Every connection in this document is inferred from image alignment and visual trace tracking. No electrical continuity readings, resistance measurements, voltage checks, or powered tests have been performed.

- Original board preservation is mandatory.
- No firmware access, firmware extraction, or flashing is permitted or performed.
- No powered testing and no programmer hookups are permitted.
- All test execution, equipment setup, polarity limits, and stop conditions must follow [safe_testing_procedure.md](safe_testing_procedure.md).
- No new assumed wiring is introduced beyond what the supplied second-pass connection table and documented landmark observations support.
- Unknowns stay explicitly open until verified at accessible component pads.

## Second-Pass Baseline and Metrics

Cross-checking the reported second-pass summary against the supplied connection table yields exact numeric agreement across every tracked metric.

| Metric | Reported Second-Pass Value | Cross-Check Against Supplied CSV |
| --- | --- | --- |
| Schematic symbols | 39 | 39 unique designators across inferred and untraced rows |
| Net groups | 35 | 35 distinct `Net` values across the 51 inferred rows |
| Inferred connection rows | Not stated separately | 51 total (`8` `HIGH`, `43` `MEDIUM`) |
| ERC open errors | 32 | 32 rows with status `untraced` and note `open in drawing only` |
| ERC warnings | 0 | See archived ERC report |
| Old pins tentatively mapped | 14 of 40 | 26 original terminals remain (`40 - 26 = 14`) |
| Newly unresolved pins | 6 | C7.1, C8.1, C9.1, R2.2, R3.2 and R4.2 |
| Total open pin arithmetic | 32 | 26 remaining original pins plus 6 newly drawn terminals equals 32 |
| Schematic pages | 7 (root and 6 sheets) | Summary figure from project state, not encoded inside CSV |
| Measured ohm values | 0 (no actual continuity) | Every `Measured ohms` cell in all 83 data rows is empty |

Individual identities of the 14 pins from the earlier 40-pin pool that were tentatively mapped reside in the historical backup at `research/pass1` and are not separately itemized in the supplied second-pass CSV.

## Sources, File Layout, and Registration Geometry

Project documentation files live in `documentation`, except the registration script and control-point table located in `research`.

| Artifact or Source | Path or Identifier | Role and Evidence Boundary |
| --- | --- | --- |
| This reconstruction report | `documentation/second_pass.md` | Technical reconstruction, CSV cross-check, open pin inventory, pad-only resolution plan |
| Interactive logic inspector | `documentation/logic_inspector.html` | Aligns traces with 18 landmarks and outputs observations, no firmware content |
| Safe testing reference | `safe_testing_procedure.md` | Governing reference for all unpowered pad-level verification tests |
| Historical first-pass backup | `research/pass1` | Archived predecessor superseded by second-pass data |
| Registration script | `research/register.py` | Computes front-to-rear coordinate projection from control points |
| Registration control points | `research/registration.csv` | Holds the 18 landmark pairs used for geometric registration |
| Front photographs | `27`, `36`, `40`, `41` | Upright orientation reference uses photo `27` |
| Rear photographs | `28`, `42` | Native rear coordinate baseline uses photo `42` |

### Image Registration Parameters and Accuracy

Geometric registration projects rear features onto the front frame using the logic field only and 18 control-point landmarks.

| Parameter | Recorded Value |
| --- | --- |
| Control points | 18 landmarks (logic field only) |
| Leave-one-out median error | 1.53 pixels |
| Leave-one-out maximum error | 3.28 pixels |
| Rear working frame | Half size relative to native photo `42`, origin `480,45` |
| Front working frame | Photo `27`, crop `1080,290,2300,2420`, rotated 180 degrees |
| Validation status | Geometric aid only, not electrical validation |

A sub-4-pixel maximum leave-one-out residual helps pair visible rear tracks with front pads and vias, yet it cannot prove copper continuity, detect hidden internal breaks, confirm solder-joint integrity, or distinguish overlapping tracks beneath opaque packages.

### Component Identification and Evidence Gaps

| Item | Current Evidence | Unverified or Missing Data |
| --- | --- | --- |
| Board identity | `JR1630RX`, red 7-position `J1`, possible date `20170811` | Date marking not confirmed as build or revision code |
| `U1` | Unmarked 14-lead SOP-like package, dot upper right on upright photo `27` | Exact part number and markings missing, host role unknown |
| `U2` | Verified `XN297LBW` SOP8 (`1` `CSN`, `2` `SCK`, `3` bidirectional `DATA`, `4` `VDD` 2.3–3.3 V, `7` `VSS`) | Host controller unknown, PanChip defines 5 XC1, 6 XC2 and 8 ANT. Their external links are inferred |
| `R11`, `R12` | Likely marked `511` | Marking certainty and actual ohmic resistance unmeasured |
| `JK1`, `JK2` | Relay contact names predicted per `SARM` bottom view | Internal contact mapping not continuity-verified |
| `U3`, `U4`, `Q1`–`Q4` | Designators and pad labels present in supplied CSV | Part numbers, internal types, and datasheet pinouts not supplied |
| Programming and recovery | No clear programmer header | No verified board supply, no recovery image, no firmware access |

## Technical Trace Reconstruction and CSV Cross-Check

### U1 Pin-by-Pin Reconstruction

Eight `U1` pins carry `MEDIUM` inferred links in the supplied second-pass CSV. Six `U1` pins (`1`, `4`, `5`, `6`, `12`, `14`) remain `untraced`.

| `U1` Pin | Status in CSV | Net | Direct CSV Destination(s) | Downstream CSV Chain | Visual Description and Cross-Check |
| --- | --- | --- | --- | --- | --- |
| 1 | `untraced` | Open | None | None | Unresolved, part of conditional 5-pin budget |
| 2 | `inferred` (`MEDIUM`) | `M_IN4` | `R4.1`, `C9.2` | `R4.2` and `C9.1` remain open | Matches note `U1.2` to `R4` left and `C9` right |
| 3 | `inferred` (`MEDIUM`) | `M_IN3` | `R3.1`, `C8.2` | `R3.2` and `C8.1` remain open | Matches note `U1.3` to `R3` left and `C8` right |
| 4 | `untraced` | Open | None | None | Unresolved, part of conditional 5-pin budget |
| 5 | `untraced` | Open | None | None | Unresolved, part of conditional 5-pin budget |
| 6 | `untraced` | Open | None | None | Unresolved, part of conditional 5-pin budget |
| 7 | `inferred` (`MEDIUM`) | `M_FI_SRC` | `R15.1` | `R15.2` to `U4.2` (`H_FI`, `HIGH`) | Matches note `U1.7` to `R15` to `U4` `FI` |
| 8 | `inferred` (`MEDIUM`) | `M_BI_SRC` | `R14.1` | `R14.2` to `U4.1` (`H_BI`, `HIGH`) | Matches note `U1.8` to `R14` to `BI` |
| 9 | `inferred` (`MEDIUM`) | `M_DR12` | `R12.2` | `R12.1` to `Q2.1` (`M_BASE2`, `MEDIUM`) | Matches note `U1.9` to `R12` right |
| 10 | `inferred` (`MEDIUM`) | `M_DR11` | `R11.2` | `R11.1` to `Q3.1` (`M_BASE3`, `MEDIUM`) | Matches note `U1.10` to `R11` right |
| 11 | `inferred` (`MEDIUM`) | `M_R10` | `R10.1` | `R10.2` to `Q1.1` (`M_Q1_IN`, `MEDIUM`) | Matches note `U1.11` to `R10` left to `Q1` |
| 12 | `untraced` | Open | None | Candidate target `R2.1` (`M_IN2` with `C7.2`) | Rear `(244,984)` projects to front `(746,2058)`, hidden under package, intentionally kept `untraced` |
| 13 | `inferred` (`MEDIUM`) | `M_R8` | `R8.1` | `R8.2` to `JK1.4` (`M_T1`, `MEDIUM`) | Matches note `U1.13` to `R8` left from `JK1` throw |
| 14 | `untraced` | Open | None | None | Unresolved, part of conditional 5-pin budget |

### Conditional U1 Pin Budget Analysis

Six `U1` pins remain open in the CSV (`1`, `4`, `5`, `6`, `12`, `14`).

- Rear coordinate `(244,984)` projects to front coordinate `(746,2058)` beneath the `U1` package and forms a candidate hidden via for `U1.12` toward `R2.1` (which is already paired with `C7.2` on `M_IN2`).
- If `U1.12` actually connects to `R2.1`, and if no pin multiplexing is present, only 5 unresolved pins remain (`1`, `4`, `5`, `6`, `14`).
- Those 5 pins would conditionally have to carry 2 power pins (supply and return) plus the 3 untraced `U2` bus lines (`CSN`, `SCK`, and bidirectional `DATA`).
- This budget is strictly conditional and uncertain. Neither the identity of each pin among `1`, `4`, `5`, `6`, `14` nor the absence of multiplexing or alternative routing is proven, and `U1.12` itself remains `untraced` in the CSV.

### Revised Relay, Transistor, and Power-Region Cross-Check

Front photo `27` places `Q3` on the left and `Q2` on the right. Registration of a thin rear track from the `JK2` right coil pad to rear `(434,741)` projects to front `(1124,1766)` beside `Q3` rather than `Q2`, driving the revision summarized below.

| Visual Observation | Supplied CSV Mapping | Cross-Check Assessment |
| --- | --- | --- |
| `JK2` right coil thin rear track at `(434,741)` projects to `(1124,1766)` by `Q3` (left) | `JK2.2` to `Q3.3` (`M_K2`, `MEDIUM`) | Consistent with the revision from `Q2` to `Q3`, still unmeasured |
| `JK1` assigned to `Q2` (right) by elimination | `JK1.1` to `Q2.3` (`M_K1`, `MEDIUM`) | Consistent with CSV, weaker evidence than `JK2`–`Q3` because it relies on elimination |
| `JK1` `NO` via to `R8` right | `R8.2` to `JK1.4` (`M_T1`, `MEDIUM`) and `JK1.5` (`NC`) `untraced` | Consistent only if `SARM` bottom-view naming correctly maps pin `4` to `NO` and pin `5` to `NC` |
| `JK2` `NC` appears on positive region | `P1.1` to `JK2.5` (`H_RAW`, `MEDIUM`) and `JK2.4` (`NO`) `untraced` | Consistent only if `SARM` bottom-view naming maps pin `5` to `NC` and pin `4` to `NO`, CSV does not print `NC` on the `JK2.5` row |
| `D1` `B` appears on positive region | `P1.1` to `D1.2` (`H_RAW`, `MEDIUM`), `D1.1` to `D1.3` (`M_DPAIR`, `MEDIUM`) | Confirm physically that pad label `B` corresponds to pin `2` before equating the labels |
| `Q4` `C` via to `Q1` single right | `Q4.3` to `TP1.1` and `Q1.3` (`M_Q4_CTL`, `MEDIUM`) | Consistent with CSV grouping, pad letter `C` vs pin `3` and `Q1` single right vs pin `3` require visual-to-pad confirmation |
| `Q4` `A` on return | `P1.2` to `Q4.1` and `J1.4` (`M_RET`, `MEDIUM`) | Consistent with CSV grouping, pad letter `A` vs pin `1` requires confirmation |
| `R11` and `R12` likely `511` | `U1.10`–`R11.2`–`R11.1`–`Q3.1` and `U1.9`–`R12.2`–`R12.1`–`Q2.1` | Consistent series paths from `U1` to `Q3`/`Q2`, ohmic values unmeasured |

### Complete Inventory of All 35 Inferred Net Groups

Every net group in the supplied CSV is listed below with its row count, confidence breakdown, and member connections. Separate net names must not be merged without measured continuity (for example, `M_RF_G`, `M_U4_G`, and `M_RET` remain distinct net groups, and `M_RF_V`, `M_U4_V`, `H_RAW`, and `H_BAT` remain distinct).

| Domain | Net | Rows | Confidence | Connected Pins in Supplied CSV |
| --- | --- | --- | --- | --- |
| Raw power and return | `H_RAW` | 3 | 1 `HIGH`, 2 `MEDIUM` | `P1.1` to `F1.2` (`HIGH`), `P1.1` to `D1.2` (`MEDIUM`), `P1.1` to `JK2.5` (`MEDIUM`) |
| Raw power and return | `H_BAT` | 1 | `HIGH` | `F1.1` to `J1.7` |
| Raw power and return | `M_RET` | 2 | `MEDIUM` | `P1.2` to `Q4.1`, `P1.2` to `J1.4` |
| Diode and control | `M_DPAIR` | 1 | `MEDIUM` | `D1.1` to `D1.3` |
| Diode and control | `M_Q4_CTL` | 2 | `MEDIUM` | `Q4.3` to `TP1.1`, `Q4.3` to `Q1.3` |
| `U1` input networks | `M_IN2` | 1 | `MEDIUM` | `R2.1` to `C7.2` (no `U1` link recorded in CSV) |
| `U1` input networks | `M_IN3` | 2 | `MEDIUM` | `U1.3` to `R3.1`, `U1.3` to `C8.2` |
| `U1` input networks | `M_IN4` | 2 | `MEDIUM` | `U1.2` to `R4.1`, `U1.2` to `C9.2` |
| `U1` to `U4` links | `M_FI_SRC` | 1 | `MEDIUM` | `U1.7` to `R15.1` |
| `U1` to `U4` links | `M_BI_SRC` | 1 | `MEDIUM` | `U1.8` to `R14.1` |
| `U1` to `U4` links | `H_FI` | 1 | `HIGH` | `U4.2` to `R15.2` |
| `U1` to `U4` links | `H_BI` | 1 | `HIGH` | `U4.1` to `R14.2` |
| Relay drive paths | `M_DR12` | 1 | `MEDIUM` | `U1.9` to `R12.2` |
| Relay drive paths | `M_DR11` | 1 | `MEDIUM` | `U1.10` to `R11.2` |
| Relay drive paths | `M_BASE2` | 1 | `MEDIUM` | `Q2.1` to `R12.1` |
| Relay drive paths | `M_BASE3` | 1 | `MEDIUM` | `Q3.1` to `R11.1` |
| `Q1` drive path | `M_R10` | 1 | `MEDIUM` | `U1.11` to `R10.1` |
| `Q1` drive path | `M_Q1_IN` | 1 | `MEDIUM` | `Q1.1` to `R10.2` |
| Relay feedback or throw | `M_R8` | 1 | `MEDIUM` | `U1.13` to `R8.1` |
| Relay feedback or throw | `M_T1` | 1 | `MEDIUM` | `R8.2` to `JK1.4` |
| Relay coils and motor | `M_K1` | 1 | `MEDIUM` | `JK1.1` to `Q2.3` |
| Relay coils and motor | `M_K2` | 1 | `MEDIUM` | `JK2.2` to `Q3.3` |
| Relay coils and motor | `M_COIL` | 1 | `MEDIUM` | `JK1.2` to `JK2.1` |
| Relay coils and motor | `M_M1_V` | 2 | `MEDIUM` | `JK1.3` to `M1.1`, `JK1.3` to `C15.2` |
| Relay coils and motor | `M_M1_H` | 2 | `MEDIUM` | `JK2.3` to `M1.2`, `JK2.3` to `C15.1` |
| `U2` RF and crystal | `M_RF_V` | 1 | `MEDIUM` | `U2.4` to `C6.1` |
| `U2` RF and crystal | `M_X1` | 2 | `MEDIUM` | `U2.5` to `Y1.1`, `U2.5` to `C12.1` |
| `U2` RF and crystal | `M_X2` | 1 | `MEDIUM` | `U2.6` to `R6.2` |
| `U2` RF and crystal | `M_RF_G` | 3 | `MEDIUM` | `U2.7` to `C6.2`, `U2.7` to `C12.2`, `U2.7` to `C13.2` |
| `U2` RF and crystal | `M_ANT` | 1 | `MEDIUM` | `U2.8` to `AE1.1` |
| `U2` RF and crystal | `M_YL` | 2 | `MEDIUM` | `Y1.2` to `R6.1`, `Y1.2` to `C13.1` |
| `U4` local and `J2` | `M_U4_G` | 1 | `MEDIUM` | `U4.3` to `C16.1` |
| `U4` local and `J2` | `M_U4_V` | 1 | `MEDIUM` | `U4.4` to `C16.2` |
| `U4` local and `J2` | `H_WHITE_R` | 3 | 2 `HIGH`, 1 `MEDIUM` | `U4.5` to `U4.6` (`HIGH`), `U4.5` to `J2.2` (`HIGH`), `U4.5` to `C17.2` (`MEDIUM`) |
| `U4` local and `J2` | `H_WHITE_L` | 3 | 2 `HIGH`, 1 `MEDIUM` | `U4.7` to `U4.8` (`HIGH`), `U4.7` to `J2.1` (`HIGH`), `U4.7` to `C17.1` (`MEDIUM`) |

Totals across the 35 net groups equal `51` inferred rows (`8` `HIGH`, `43` `MEDIUM`).

### Discrepancy and Ambiguity Log

1. `U1.12` hidden via (`rear (244,984)` to `front (746,2058)`) is visually proposed toward `R2.1`, yet remains `untraced` in the CSV because the via is hidden under `U1`.
2. `JK1` to `Q2` (`M_K1`) relies on elimination after revising `JK2` to `Q3` (`M_K2`) and carries weaker visual support than `JK2`–`Q3`.
3. Relay contact names (`NO`, `NC`, throw) depend on `SARM` bottom-view predictions rather than verified continuity. The CSV labels `JK1.5` as `NC` and `JK2.4` as `NO`, while the visual description matches `JK1.4` (`R8.2` net `M_T1`) as `NO` and `JK2.5` (`H_RAW`) as `NC`.
4. Pad letters in visual notes (`D1 B`, `Q4 C`, `Q4 A`, `Q1` single right) differ in naming style from numeric CSV pins (`D1.2`, `Q4.3`, `Q4.1`, `Q1.3`) and must be matched directly on the board footprint.
5. Note wording `U1.7 to R15 to U4 FI` and `U1.8 to R14 to BI` spans two series nets each in the CSV (`M_FI_SRC` plus `H_FI`, and `M_BI_SRC` plus `H_BI`). `R14` and `R15` sit between `U1` and `U4` rather than shorting directly.
6. Local power and return nets (`M_RF_V`, `M_U4_V`, `H_RAW`, `H_BAT`, `M_RF_G`, `M_U4_G`, `M_RET`) are separate net groups in the CSV and must stay unmerged until continuity confirms any bridge.
7. `R11` and `R12` are noted as likely `511`, which is unverified visually and unmeasured electrically.
8. `U1` pin `1`–`14` count relies on the dot sitting at the upper right on upright photo `27`, so pin-1 orientation must be re-confirmed before logging pad measurements.

## Remaining Open Pin Groups (32 ERC Open Errors)

All 32 `untraced` rows from the supplied second-pass CSV are grouped below by component family. Sum check gives `6 + 3 + 4 + 5 + 2 + 3 + 3 + 4 + 2 = 32`.

| Open Group | Count | CSV Pins and Labels | Context From Supplied CSV |
| --- | --- | --- | --- |
| `U1` unresolved pins | 6 | `U1.1` (`1`), `U1.4` (`4`), `U1.5` (`5`), `U1.6` (`6`), `U1.12` (`12`), `U1.14` (`14`) | Remaining 8 pins (`2`, `3`, `7`, `8`, `9`, `10`, `11`, `13`) have inferred CSV links, `U1.12` has hidden candidate via `(746,2058)` |
| `U2` bus pins | 3 | `U2.1` (`CSN`), `U2.2` (`SCK`), `U2.3` (`DATA`) | Verified `XN297LBW` host-interface pins, pins `4`–`8` carry inferred CSV links |
| `U3` all pads | 4 | `U3.1` (`Left`), `U3.2` (`Center`), `U3.3` (`Right`), `U3.4` (`Tab`) | No inferred links anywhere in the supplied second-pass CSV |
| `J1` untraced positions | 5 | `J1.1` (`H/L`), `J1.2` (`S/F`), `J1.3` (`S/B`), `J1.5` (`ROCK`), `J1.6` (`VDD`) | Only `J1.4` (`M_RET`) and `J1.7` (`H_BAT`) carry inferred CSV links |
| `C3` both pads | 2 | `C3.1` (`Pad_A`), `C3.2` (`Pad_B`) | Completely isolated in the supplied CSV |
| `C7`, `C8`, `C9` left pads | 3 | `C7.1` (`L`), `C8.1` (`L`), `C9.1` (`L`) | Opposite pads connect to `R2.1` (`M_IN2`), `U1.3`/`R3.1` (`M_IN3`), and `U1.2`/`R4.1` (`M_IN4`) |
| `R2`, `R3`, `R4` right pads | 3 | `R2.2` (`R`), `R3.2` (`R`), `R4.2` (`R`) | Opposite pads connect to `C7.2` (`M_IN2`), `U1.3`/`C8.2` (`M_IN3`), and `U1.2`/`C9.2` (`M_IN4`) |
| `Q1`–`Q4` middle or pin-2 pads | 4 | `Q1.2` (`Lower_L`), `Q2.2` (`Pair_R`), `Q3.2` (`Pair_R`), `Q4.2` (`Rear_B`) | Pins `1` and `3` of all four devices already appear in inferred nets |
| Relay untraced contacts | 2 | `JK1.5` (`NC`), `JK2.4` (`NO`) | Predicted per `SARM` bottom view, `JK1.4` is on `M_T1` and `JK2.5` is on `H_RAW` |

## Safe Pad-Only Resolution Plan

All measurements must follow [safe_testing_procedure.md](safe_testing_procedure.md) strictly, keeping the board unpowered, un-flashed, unmodified, and intact with no programmer hookups and no invasive work beneath packages. Record actual measured resistance for every checked pair in both probe polarities before updating any status from `inferred` or `untraced`.

Nothing in the sequence below assumes a connection exists. Every listed pair is an open-versus-continuous question to record strictly as observed.

### Priority 1 — Confirm `U1` Orientation and Validate Existing Inferred Links

1. Confirm `U1` pin-1 corner visually against the upper-right dot on upright photo `27` and map visual pad labels (`D1 B`, `Q4 C`, `Q4 A`, `Q1` single right, `JK1` and `JK2` pin numbers) to physical pads before logging readings.
2. Following [safe_testing_procedure.md](safe_testing_procedure.md), probe each of the 51 inferred CSV rows at accessible component pads in both polarities and populate `Measured ohms`. Give early attention to `U1.2`–`R4.1`–`C9.2`, `U1.3`–`R3.1`–`C8.2`, `U1.7`–`R15.1`–`R15.2`–`U4.2`, `U1.8`–`R14.1`–`R14.2`–`U4.1`, `U1.9`–`R12.2`–`R12.1`–`Q2.1`, `U1.10`–`R11.2`–`R11.1`–`Q3.1`, `U1.11`–`R10.1`–`R10.2`–`Q1.1`, `U1.13`–`R8.1`–`R8.2`–`JK1.4`, `JK2.2`–`Q3.3`, `JK1.1`–`Q2.3`, `Q4.3`–`Q1.3`–`TP1.1`, and `P1.2`–`Q4.1`–`J1.4`.
3. Measure `R11` and `R12` pad-to-pad resistance in both polarities (per [safe_testing_procedure.md](safe_testing_procedure.md)) to test the likely `511` marking hypothesis without assuming the value.

### Priority 2 — Resolve Hidden `U1.12` Candidate Path Indirectly at Pads

1. Do not lift or probe beneath `U1`. Keep board preservation intact.
2. Check accessible `U1.12` lead pad against `R2.1` and `C7.2` pads in both polarities following [safe_testing_procedure.md](safe_testing_procedure.md).
3. Also record whether `U1.12` shows direct low-resistance continuity to any other open group pad only after testing `R2.1`/`C7.2`, without inferring a net before recording ohmic readings in both polarities.

### Priority 3 — Resolve `U1` Open Pins (`1`, `4`, `5`, `6`, `14`) Against `U2` Bus and Power Rails

1. Test accessible pads of `U1.1`, `U1.4`, `U1.5`, `U1.6`, and `U1.14` (plus `U1.12` if still open) against `U2.1` (`CSN`), `U2.2` (`SCK`), and `U2.3` (`DATA`) in both polarities per [safe_testing_procedure.md](safe_testing_procedure.md).
2. Test those same open `U1` pads against the existing separate rail and return reference pads (`U2.4`/`C6.1`, `U2.7`/`C6.2`, `U4.3`/`C16.1`, `U4.4`/`C16.2`, `P1.1`/`F1.2`, `P1.2`/`J1.4`, and `U3.1`–`U3.4`) in both polarities per [safe_testing_procedure.md](safe_testing_procedure.md).
3. Keep the conditional 5-pin budget strictly unverified until actual both-polarity readings show which pins connect to power, return, bus lines, or other destinations.

### Priority 4 — Resolve `U3`, `C3`, `J1`, `R2`–`R4`, `C7`–`C9`, `Q1`–`Q4`, and Relay Contacts

1. Probe `U3.1`–`U3.4` (`Left`, `Center`, `Right`, `Tab`) and `C3.1`–`C3.2` (`Pad_A`, `Pad_B`) against the separate rail/return pads listed above (`H_RAW`, `H_BAT`, `M_RET`, `M_RF_V`, `M_RF_G`, `M_U4_V`, `M_U4_G`) and against each other in both polarities per [safe_testing_procedure.md](safe_testing_procedure.md).
2. Probe `J1.1` (`H/L`), `J1.2` (`S/F`), `J1.3` (`S/B`), `J1.5` (`ROCK`), and `J1.6` (`VDD`) against `R2.2`, `R3.2`, `R4.2`, `C7.1`, `C8.1`, `C9.1`, `U3` pads, `C3` pads, and the separate rail/return reference pads in both polarities per [safe_testing_procedure.md](safe_testing_procedure.md). Record open results as open rather than forcing matches to `J1` labels.
3. Probe `R2.2`, `R3.2`, `R4.2` and `C7.1`, `C8.1`, `C9.1` against the separate rail/return reference pads and against each other in both polarities per [safe_testing_procedure.md](safe_testing_procedure.md).
4. Probe `Q1.2` (`Lower_L`), `Q2.2` (`Pair_R`), `Q3.2` (`Pair_R`), and `Q4.2` (`Rear_B`) against `M_RET`, `H_RAW`, `H_BAT`, `M_RF_G`, `M_U4_G`, `D1.1`/`D1.3`, and each other in both polarities per [safe_testing_procedure.md](safe_testing_procedure.md).
5. Probe `JK1.5` (`NC`) and `JK2.4` (`NO`) against `H_RAW` (`P1.1`/`F1.2`/`JK2.5`), `M_RET` (`P1.2`/`J1.4`), `M_T1` (`R8.2`/`JK1.4`), `M_M1_V`, `M_M1_H`, and each other in both polarities per [safe_testing_procedure.md](safe_testing_procedure.md) to verify the `SARM` bottom-view contact predictions independently.

### Stop and Escalation Criteria

- Stop immediately and defer to [safe_testing_procedure.md](safe_testing_procedure.md) whenever readings disagree with inferred copper, vary unexpectedly with polarity, or cannot be explained by passive paths visible on the photographs.
- Do not power the board, connect a programmer, remove solder mask, lift leads, or modify `research/pass1` to force agreement.
- Promote a connection out of `inferred` or `untraced` only after pad-level both-polarity readings and any required photo cross-check are recorded cleanly.


[Source connection table](../research/pass2/interconnection_map.csv) - [Aligned viewer](logic_inspector.html)
