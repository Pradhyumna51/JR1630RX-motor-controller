# JR1630RX • Finding the right engineering team

**Best lead** — Ask 南阳市智创源科技有限公司 (Nanyang Zhichuangyuan Technology) to route the one-page request (retained locally) to the team responsible for legacy ride-on vehicle controllers at 东莞市景然电子科技有限公司 (Dongguan Jingran Electronics). The company [contact page](https://zcysmart.com/CONTACT-US.html) lists **zcyhr@zcysmart.com** and **+86 377 6834 8888** for general contact. These are routing options. A direct technical support address and the builder of this exact receiver are unconfirmed.

## Evidence for this lead

1. The supplied FCC family declaration for [2AWOB-JR1806TX](https://fccid.io/2AWOB-JR1806TX) names JR1630RX. The physical evidence in that filing shows a handset. Its schematic cannot identify this board's U1.
2. The [grantee record](https://fccid.io/2AWOB) places DONGGUAN HOGNYUANWEI at 155 East Central Road, Xiansha Second Industrial Zone, Gaobu. A [Jingran job listing](https://www.job5156.com/dongguan/job_v_CwM4FZ3dhVumnq9hkyXQ) gives the corresponding Chinese address, including building number 155. The transliteration alone would be weak evidence.
3. The [company history](https://zcysmart.com/source.html) places Jingran's controller business in August 2014, before this board's apparent 2017 date. It links Jingran and 东莞市鸿缘微科技有限公司 to the Nanyang operation from 2020. It describes both microcontroller design and ride-on electronics. This allows for customer-specific silicon but establishes no particular U1 memory technology.
4. The company's [JR1806TX page](https://zcysmart.com/diandongwanjuyaokongqi/226.html) gives a matching model and frequency span. That independently connects the company to the radio family. No exact JR1630RX 20170811 BOM, firmware release, programmer, or SDK surfaced in the indexed company material. Some Chinese pages were available through indexed excerpts only. The company may route inquiries to a different OEM.

The [repair discussion](https://electrotransport.ru/index.php?topic=35617.1512) concerns a different board and a JR1630RX replacement. Its steering driver identification cannot be assigned to this U1.

## How to interpret a reply

- Ask for the receiver revision and full chip suffix. A transmitter part, generic JR-RX model, or pairing guide leaves the question open.
- Ask separately whether the **already programmed chip** can be rewritten and whether the vendor supports **user-built firmware**. A blank OTP part can be programmable at manufacture. An update tool can be limited to approved files.
- If the vendor offers a factory programmed replacement, confirm the radio and output configuration. A spare preprogrammed part would be a repair option with no demonstrated custom-code path.
- If they provide a development path, verify the documented interface against the [photo worksheet](U1_bench.html), including all shared loads, reset behavior and recovery before planning any hardware work.

## Why the comparison programmer is unsafe here

[PanChip XN297LBW tables 2-2 and 3-1](../research/XN297L.pdf) give 2.3–3.3 V supply and **3.6 V absolute maximum** for both supply and input. Absolute maximum is a damage boundary. The [PIC16F505 programming specification, page 1](https://ww1.microchip.com/downloads/en/DeviceDoc/41226E.pdf#page=1) illustrates two conflicts for this *comparison device only*.

| Unverified board path | Consequence if the path is direct |
|---|---|
| U1.1 shares U2.4 | The example's 5 V programming supply exceeds the radio limit by 1.4 V. |
| U1.4 shares any U2 digital input | The example's 12 V entry signal exceeds the radio input limit by 8.4 V. |
| U1.12 or U1.13 is connected to R2 or R8 | Programming clock or data could couple to the control circuitry. Verify the network and any connected load. |

These are independent reasons to leave a generic PIC programmer disconnected. Other chips have different requirements. Even a low-voltage tool needs a verified IC, supported mode, safe isolation and recovery path. No active identification, programming or firmware changes were performed.

