# Control model
Solid links below are component capabilities or strong visual routes. Dashed links are working hypotheses. No live signal observations.

```mermaid
flowchart LR
 P[P1 and F1] -.-> V[Switched supply unknown]
 V -.-> L[U3 rail candidate]
 L -.-> R[U2 XN297LBW]
 L -.-> C[U1 14 leads]
 T[Handset] -. GFSK .-> R
 R -. CSN SCK DATA .-> C
 J[J1 switches] -. RC inputs .-> C
 C -.-> B[R14 R15]
 B --> H[U4 bridge]
 H --> W[White pair]
 C -.-> D[Q2 Q3 and clamps]
 D -.-> K[JK1 JK2]
 C -.-> G[Q1 and Q4]
 G -.-> K
 K -.-> M[M1 blades]
 V -.-> H
 V -.-> K
```

## Why U1 is the leading controller candidate
**MEDIUM** MCU or OTP controller. Three paired observations matter. U2 needs a serial host, U1 sits between the RF and switch networks, and opposite ends of U1 appear to reach the two bridge input resistors. A mask-programmed ASIC with an SPI state machine could do the same work. **LOW** simple logic or an analog part alone would leave radio configuration and command state unexplained. No other clearly populated digital host is visible. U2 is a transceiver with packet logic, not evidence for a second programmable CPU.

**Identification sequence.** Establish actual supply and return on all 14 pins first, then check which three meet U2.1–3. Map U1.7/.8 against R15/R14, U1.9/.10 against R12/R11, U1.2/.3 against R4/R3, and U1.13 against R8. These assignments arise from registered vias and visible tracks. All require continuity. A conventional 14-pin part with power at 1/14 would conflict if either proved a dedicated signal. Compare variant-specific data only after this fingerprint. No defensible vendor or firmware assignment from the blank top. One unpopulated hole near U1 is insufficient to identify a programming interface.

## Traction hypothesis
If the commons feed opposite motor ends and both NC contacts share rail A while both NO contacts share B, states 00 and 11 put both ends on one rail. 10 and 01 produce opposite differential polarities. A floating rail, switched Q4 or different contact wiring changes braking. Confirm both throw buses first. Q4 is a candidate electronic speed switch, JK1/2 candidates for slow direction selection. Do not PWM mechanical relays. U4 could serve steering but no harness confirms it. No proven speed feedback, current regulation, brownout threshold, watchdog, safe boot state or RF timeout.

