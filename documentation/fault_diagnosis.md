# Fault tree and priorities
**New inspection priority.** Compare [IMG_3648](../research/extracted/48.jpeg) and [IMG_3649](../research/extracted/49.jpeg). The edge below Q1 shows exposed reddish material and green deposits. Document its condition under magnification before continuity testing. The nearby Q1 control route may be distinct. No measured fault yet.


No reported symptom, test log or confirmed failed component. Rank reflects information gained and visible condition, not failure probability. Use numbered rows in safe_testing_procedure.md only.
 
Observed history | First branch | Next discriminant
---|---|---
Dead on all controls | P1 tabs, J1 harness, F1 or common rail | 1–4. Open joint versus shared short before U3. Check VDD enable wiring against harness drawing.
One motor function lost | Separate M1 from white outputs | 5–8. Open white route points away from relay contacts. Intact route plus missing input resistor path points upstream.
Clicks but no drive or only one direction | Relay changeover, split tab joint, Q4 or D1 | 7–9. Compare coil resistances and common continuity before considering burnt contacts. A click is no load test.
Drives unexpectedly or fails to stop | Unsafe. Keep isolated | Check J1 switch wiring documentation, welded throws, Q4 short and bridged U1 inputs. A normal static result cannot clear this fault.
Local switches work, wireless fails | Pairing/remote mismatch, antenna joint, U2 supply, Y1, serial interface | 10 then inspect Y1 and C12/C13. FCC model name cannot verify pairing.
Both command sources intermittent | Supply joint, contamination, regulator or reset | 1–4, 10. Inspect U1 and C6 leads under magnification. No proof of firmware fault.

1. Inspect first. Images 27/30/33/38 show dark material, dust or discoloration around connector and sink hardware and near control leads. Lighting and flux can mimic corrosion. Rear 42 has a pale patch by a fine trace near the central via field. Compare 28 before interpreting it as damage.
2. Exclude shared supply and output shorts. Distinguish the two paths before considering component replacement.
3. Follow the matching symptom branch. Distinguishing bad silicon from a parallel path may require professional isolation and subsequent dynamic testing. Controller code is the last hypothesis after supply, interfaces and mechanics.
