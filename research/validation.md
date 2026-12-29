# Reproduction and limitations
KiCad CLI 10.0.3 opened the root and exported seven pages and a KiCad XML netlist. Compared full multi-node membership to expected.json. A preliminary overlap between R8 and U1.14 was caught by this check and removed. Final report erc.txt contains only 25 pin_not_connected errors, no warnings. These represent gaps. No no-connect flags were used to silence them. All custom pins are passive. This check covers drawing consistency only.
 
Use a copy of the tree before regenerating. build.py writes the schematic, symbol library, project, table and expected.json. verify.py writes a fresh interconnection_map.csv. Preserve readings separately. From root in PowerShell run

```powershell
$k = 'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe'
$s = 'schematics\JR1630RX.kicad_sch'
python research/build.py
& $k sch export netlist --format kicadxml -o research/survey.xml $s
& $k sch export pdf -o documentation/survey.pdf $s
& $k sch erc -o research/erc.txt $s
python research/verify.py
```

The front orientation is 27 rotated half a turn. The HTML atlas uses native coordinates of decoded 42 with a 480,45 pixel origin and 2 native pixels per drawing unit. Rear rings were manually placed using solder joints, vias and the white connector footprint. Approximate registration only. Browser check selected seven views and toggled region zoom. The atlas must be kept with the decoded images.

Run python research/worksheet.py to rebuild the HTML from worksheet.template. The blank CSV is only created if absent. test_bench.py exercises all 41 selectors, entry, switching, quoted CSV export, formula escaping and 390px layout using a temporary browser session. No hardware readings are supplied.

The bilingual request uses local IMG_3644 and IMG_3652 derivatives, research/request.html, request_pdf.py then prepare_inquiry.py. The last script writes a local unsent draft and checks its decoded attachment against the compact PDF. Both renders reviewed for CJK text and board identifiers. Preserve edited drafts before regeneration.
