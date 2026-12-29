# Programmability Comparison Review Checklist

**Context:** Unknown board SOP14 IC vs. documented reference parts `PFS154-S14` (MTP) and `PMS154C-S14` (OTP), both with pin 4 `VDD` and pin 11 `GND`.

## Unsupported Conclusions to Avoid

- [ ] **Part identity from package and power pins:** Do not conclude the unknown SOP14 IC is `PFS154-S14`, `PMS154C-S14`, or even the same MCU family based solely on SOP14 footprint and 4=`VDD` / 11=`GND` (many parts share this layout, including other variants, clones, or mask-ROM/ASIC devices).
- [ ] **MTP vs. OTP memory type assumption:** Do not assume the installed part is reprogrammable (MTP) rather than one-time programmable (OTP), or vice versa, without confirmed identification.
- [ ] **Identical programming method across variants:** Do not assume `PFS154-S14` and `PMS154C-S14` share the same programming protocol, voltages, timing, command sequence, or erase/rewrite capability just because they share package and power pins.
- [ ] **Equivalent programmer/toolchain support:** Do not assume support for one part (or one silicon revision) in a given programmer or toolchain implies support for the other or for the unknown IC.
- [ ] **Unprotected or readable state:** Do not assume the device is unprogrammed, unlocked, free of security/read-protection fuses, or that any stored code/configuration is readable or modifiable.
- [ ] **Safe or viable in-circuit programmability:** Do not assume the board's schematic leaves programming pins accessible, isolated from surrounding circuitry, or tolerant of programming conditions.
- [ ] **Drop-in hardware/firmware equivalence:** Do not assume identical pin functions beyond power/ground, memory layout, option/configuration bits, peripherals, calibration data, or operating limits across the two reference parts and the unknown IC.
- [ ] **Availability of spare OTP capacity:** Do not assume an OTP part can accept incremental or partial updates after factory programming.

## Verification Gate (Evidence Required Before Concluding)

- [ ] Exact device marking/datasheet match (or documented BOM) confirming part number and revision.
- [ ] Explicit vendor documentation comparing `PFS154-S14` and `PMS154C-S14` memory type, programming specs, and supported tools.
- [ ] Board-level documentation (schematic/design notes) establishing pin assignments, isolation, and whether the part is factory-locked or meant to be field-updated.
