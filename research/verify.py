from pathlib import Path
import json,csv,xml.etree.ElementTree as et
D=Path("documentation")
nets=json.loads(Path('research/expected.json').read_text())
r=et.parse('research/survey.xml')
actual={n.get('name'):sorted(p.get('ref')+'.'+p.get('pin') for p in n) for n in r.findall('.//net') if len(n)>1}
expected={k:sorted(v) for k,v in nets.items()}
assert actual==expected,(actual.keys()^expected.keys())
assert len(r.findall('.//comp'))==39
import io
old=D/'interconnection_map.csv'
if old.exists() and any(row['Measured ohms'] for row in csv.DictReader(old.open())):raise SystemExit("Preserve measured CSV before regenerating")
with open(D/'interconnection_map.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Source','Source Pin','Destination','Destination Pin','Net','Confidence','Status','Measured ohms','Notes'])
 for net,nodes in nets.items():
  for b in nodes[1:]:
   w.writerow([*nodes[0].split('.'),*b.split('.'),net,'HIGH' if net.startswith('H') and not b.startswith(('C','JK','D1')) else 'MEDIUM','inferred','','check both polarities'])

 count=0
 for n in r.findall('.//net'):
  if len(n)==1:
   node=n[0]
   w.writerow([node.get('ref'),node.get('pin'),'?','?',node.get('pinfunction').rsplit('_',1)[0],'UNKNOWN','untraced','','open in drawing only'])
   count+=1
assert count==Path('research/erc.txt').read_text().count('[pin_not_connected]')
assert not any(n.get('name').startswith('Net-') for n in r.findall('.//net') if len(n)>1)
print('Verified',len(actual),'net groups and',count,'open ends')
