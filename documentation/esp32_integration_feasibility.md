# ESP32 decision
**Defer actuation.** Keep U1 and the original safety logic in circuit. First useful addition would be isolated observation of verified low-speed switch states. A 3.3 V MCU is not a vehicle input. See [Espressif hardware guidance](https://docs.espressif.com/projects/esp-faq/en/latest/hardware-related/hardware-design.html). Check the exact module and buffer ratings at actual voltage and during power-off. Do not use the RF rail to power an ESP32.

Approach | Complexity and reversibility | Reliability and safety constraints
---|---|---
Removable read-only J1 monitor | Low to medium, reversible harness adapter | Determine levels, pull currents, polarity and transient range first. High impedance sensing, isolated input stage with appropriate current limiting, separately protected supply. No control authority.
Isolated switch emulation at J1.1–3 | Medium, removable if dry switches proven | Potentially retains MCU, radio, U4 and relays. Use normally open isolated contacts rated for measured circuit, local priority and hardware inhibition on reset, missing heartbeat or contradictory directions. Parallel contacts alone cannot guarantee stop.
Observe U2 bus | Medium to high, removable test fixture | Input-only high impedance buffers matched to actual levels and timing, no pull-ups or driven data. Loading can break communication. No confirmed host pad map.
Supplement radio | High, protocol unknown | ESP32 Wi-Fi/BLE does not imply XN297LBW compatibility. A separate matching transceiver would still require authorized protocol documentation and independent fail-safe validation. Never add a second SPI master to active U1.
Take over bridge or coils | Very high, intrusive | Reject at this stage. Requires electrical arbitration, verified dead states, independent stop, protected drivers and loss-of-control testing. Original safeguards could be lost.

No connection to ROCK, VDD, +BAT, motor blades, gate or coil from GPIO. Any future prototype needs a fused, transient-protected converter matched to verified supply, galvanic isolation where appropriate, physical disconnect, independent motor inhibit and guarded off-vehicle validation. Component values cannot be sized until the harness is characterized.
