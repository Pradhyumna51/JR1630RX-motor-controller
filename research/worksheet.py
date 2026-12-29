from pathlib import Path
import csv,json
d=Path('documentation')
pts={'U3 right':[582,161],'U3 left':[479,159],'U3 center':[531,155],'U3 tab':[525,30],'R2 left':[1013,530],'R8 left':[678,554],'R10 left':[487,595],'R5 left':[187,460],'R5 right':[253,460],'C9 left':[864,413],'C8 left':[864,469],'C7 left':[862,529],'C3 lower':[748,366]}
for i,x in enumerate([638,595,553,509,467,424,381,371,412,455,500,545,586,630],1):
 pts['U1.'+str(i)]=[x,292 if i<8 else 507]
for i,x in enumerate([127,170,215,258,266,224,181,134],1):
 pts['U2.'+str(i)]=[x,401 if i<5 else 203]
rows=[]
def check(group,a,bs):
 for b in bs.split('|'):
  assert a in pts and b in pts
  rows.append([group,a,b])
check('Rail separation','U2.4','U2.7')
check('Reference','U3 left','U2.7')
check('Reference','U3 right','U2.4|U3 left')
check('Supply candidate','U1.1','U3 right|U2.4|U2.7')
check('Return candidate','U1.14','U2.7|U3 left|U2.4')
for i in [4,11]: check('Alternative rails','U1.'+str(i),'U2.4|U2.7')
check('Control','U1.11','R10 left')
check('Hidden via','U1.12','R2 left')
check('Sense','U1.13','R8 left')
for i in [4,5,6]:check('Radio host','U1.'+str(i),'U2.1|U2.2|U2.3')
for side in ['left','right']:check('Bias','R5 '+side,'U2.4|U2.7|U2.1|U2.2|U2.3')
check('Filter common','C3 lower','C9 left|C8 left|C7 left|U2.7')
check('Regulator','U3 center','U3 tab')
header=['Purpose','A','B','Red A ohms','Red B ohms','Shorted leads ohms','Meter and range','Open circuit V','Test uA','Notes']
if not (d/'U1_checks.csv').exists():
 with (d/'U1_checks.csv').open('x',newline='') as f:
  w=csv.writer(f);w.writerow(header)
  for row in rows:w.writerow(row+['']*7)
(d/'U1_bench.html').write_text(Path('research/worksheet.template').read_text(encoding='utf-8-sig').replace('DATASET',json.dumps([pts,rows,header])),encoding='utf-8')

