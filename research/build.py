from pathlib import Path
from uuid import uuid5,NAMESPACE_URL
import csv,json
D=Path("documentation")
S=Path("schematics")
def uid(s):return str(uuid5(NAMESPACE_URL,"jr1630/"+s))
# reference, value, pin name = net. H and M denote visual hypotheses, X single open test ends
pages={
'power_supply':('01   Input and rail survey','P1 signs only. Supply rating unknown. U3 right to C3 upper and U1.1 inferred. Rail voltage unknown.',[
('P1','Input blades','PLUS=H_RAW MINUS=M_RET'),
('F1','Disk / unknown','near_J1=H_BAT far_J1=H_RAW'),
('U3','7530M / LDO?','Left Center Right=M_LOGIC Tab'),
('D1','Sink device','Rear_A=M_DPAIR Rear_B=H_RAW Rear_C=M_DPAIR'),
('Q4','Power device','Rear_A=M_RET Rear_B Rear_C=M_Q4_CTL'),
('C3','47 / 10V','Upper=M_LOGIC Lower=M_FILTER'),('TP1','Via 716 x 1161','Via=M_Q4_CTL')]),
'control_logic':('02   Control and switch inputs','J1 left to right on upright front. U1 dot upper right. SPI assignment open. No GPIO connections.',[
('U1','Unknown SOP14','1=M_LOGIC 2=M_IN4 3=M_IN3 4 5 6 7=M_FI_SRC 8=M_BI_SRC 9=M_DR12 10=M_DR11 11=M_R10 12 13=M_R8 14'),
('J1','Red harness','H/L S/F S/B VSS=M_RET ROCK VDD +BAT=H_BAT'),
('Q1','Y1 marking','Upper_L=M_Q1_IN Lower_L Single=M_Q4_CTL'),
('R8','103','Left=M_R8 Right=M_T1'),('R10','102','Left=M_R10 Right=M_Q1_IN')]),
'rf_section':('03   PanChip XN297LBW','U2 bus ends open at host. Y1 network inferred from Fig 9-2. RF ground not merged with P1.',[
('U2','XN297LBW','CSN SCK DATA VDD=M_RF_V XC1=M_X1 XC2=M_X2 VSS=M_RF_G ANT=M_ANT'),
('Y1','16.000 probable','Right=M_X1 Left=M_YL'),
('R6','511','A=M_YL B=M_X2'),
('C6','Bypass candidate','A=M_RF_V B=M_RF_G'),
('C12','Load candidate','A=M_X1 B=M_RF_G'),
('C13','Load candidate','A=M_YL B=M_RF_G'),
('AE1','Edge wire candidate','Feed=M_ANT')]),
'motor_driver':('04   Second motor channel','FI BI    00 coast    10 FO high    01 BO high    11 brake. Direction relative to vehicle unknown.',[
('U4','TA6586','BI=H_BI FI=H_FI GND VCC FO=H_WHITE_R FO=H_WHITE_R BO=H_WHITE_L BO=H_WHITE_L'),
('R14','102','Via=M_BI_SRC IC=H_BI'),('R15','102','Via=M_FI_SRC IC=H_FI'),
('J2','White / field ID','Left=H_WHITE_L Right=H_WHITE_R'),
('C17','Suppression candidate','L=H_WHITE_L R=H_WHITE_R'),
('C16','Bypass candidate','L=M_U4_G R=M_U4_V')]),
'relay_section':('05   Traction candidates','Relay pins are local survey IDs. Verify Form C at rest. Transistor and clamp polarities unresolved.',[
('JK1','SARM-S-112D4','Coil_L=M_K1 Coil_R=M_COIL COM=M_M1_V NO=M_T1 NC'),
('JK2','SARM-S-112D4 probable','Coil_L=M_COIL Coil_R=M_K2 COM=M_M1_H NO NC=H_RAW'),
('M1','Blade pair','Vertical=M_M1_V Horizontal=M_M1_H'),
('Q2','SOT23','Pair_L=M_BASE2 Pair_R Single=M_K1'),
('Q3','SOT23','Pair_L=M_BASE3 Pair_R Single=M_K2'),
('C15','0.33u NP','A=M_M1_H B=M_M1_V')]),
'input_network':('06   Switch and relay resistors','Left / right refer to upright component face. J1 order and center via beneath U1 need measurement.',[
('R11','511','L=M_BASE3 R=M_DR11'),
('R12','511','L=M_BASE2 R=M_DR12'),
('R2','103','L=M_IN2 R'),
('R3','Code unclear','L=M_IN3 R'),
('R4','103','L=M_IN4 R'),
('C7','Ceramic','L=M_FILTER R=M_IN2'),
('C8','Ceramic','L=M_FILTER R=M_IN3'),
('C9','Ceramic','L=M_FILTER R=M_IN4')])}
pages['motor_driver'][2][0]=('U4','TA6586',pages['motor_driver'][2][0][2].replace('GND VCC','GND=M_U4_G VCC=M_U4_V'))
def fx(size=1.27,j='') :return f'(effects (font (size {size} {size})) {j})'
def txt(t,x,y,k):return f'(text "{t}" (at {x} {y} 0) {fx(k,"(justify left)")} (uuid {uid(t+str(x))}))'
root='JR1630RX'
header='(kicad_sch (version 20231120) (generator eeschema) '
library=""
main=header+f'(uuid {uid(root)}) (paper "A4") (lib_symbols)'+txt("JR1630RX   /   Visual reconstruction",20,19,3)+txt("Survey only    |    No power-up or fabrication    |    Open pins are unknown",20,30,1.6)
nets={}
for idx,(name,(title,note,parts)) in enumerate(pages.items()):
 x=20+85*(idx%3);y=55+52*(idx//3)
 main+=txt(title[5:],x+4,y+9,1.6)+txt(['Check F1 and return','Host pins unresolved','16 MHz reference design','Check paired outputs','Confirm coils first','Check shared capacitor rail'][idx],x+4,y+18,1.3)
 main+=f'(sheet (at {x} {y}) (size 70 27) (stroke (width 0.3) (type default)) (fill (color 0 0 0 0)) (uuid {uid(name+"sheet")}) (property "Sheetname" "{name}" (at {x} {y-1} 0) {fx(1.6,"(justify left bottom)")}) (property "Sheetfile" "{name}.kicad_sch" (at {x} {y+28} 0) {fx(1.27,"(justify left top)")}) (instances (project "{root}" (path "/{uid(root)}" (page "{idx+2}")))))'
 lib='';body=txt(title,16,17,2.6)+txt(note,16,27,1.4)+txt('H_  visual bus (see CSV)      M_  inferred circuit      Bare pin  unresolved      /      NO POWER OR FABRICATION',16,161,1.45)
 for i,(ref,v,pins) in enumerate(parts):
  x=38+91*(i%3);y=48+(i//3)*40 if i%3 else 48+(i//3)*66
  if ref=='R10':y=114
  if ref=='R8':y=136
  if i==6:x=223;y=129
  if name=='input_network':x=38+91*(i%3);y=48+41*(i//3)
  x=round(round(x/1.27)*1.27,2);y=round(round(y/1.27)*1.27,2)
  ps=pins.split(); h=5.08*len(ps)
  def prop(a,b,X,Y):return f'(property "{a}" "{b}" (at {X} {Y} 0) {fx(1.45)})'
  lib+=f'(symbol "Survey:{ref}" (pin_names (offset 1.27)) (in_bom no) (on_board no) '+prop('Reference',ref.rstrip('0123456789'),0,6)+prop('Value',v,0,3)+f'(symbol "{ref}_0_1" (rectangle (start -13.97 2.54) (end 13.97 {2.54-h}) (stroke (width 0.25) (type default)) (fill (type background)))) (symbol "{ref}_1_1" '
  body+=f'(symbol (lib_id "Survey:{ref}") (at {x} {y} 0) (unit 1) (in_bom no) (on_board no) (uuid {uid(ref)}) '+prop('Reference',ref,x,y-9)+prop('Value',v,x,y-5.6)
  lines=''
  for p,s in enumerate(ps,1):
   lab,_,net=s.partition('=');dy=round((p-1)*5.08,2);key=ref+'.'+str(p)
   lib+=f'(pin passive line (at 19.05 {-dy} 180) (length 5.08) (name "{lab}" {fx()}) (number "{p}" {fx()}))'
   body+=f'(pin "{p}" (uuid {uid(key)}))'
   if net:
    nets.setdefault(net,[]).append(key)
    Y=round(y+dy,2)
    lines+=f'(wire (pts (xy {x+19.05} {Y}) (xy {x+25.4} {Y})) (stroke (width 0) (type default)) (uuid {uid(key+"w")})) (global_label "{net}" (shape bidirectional) (at {x+25.4} {Y} 0) {fx(1.27,"(justify left)")} (uuid {uid(key+"g")}))'
  lib+='))'
  body+=f'(instances (project "{root}" (path "/{uid(root)}/{uid(name+"sheet")}" (reference "{ref}") (unit 1)))))'+lines
 library+=lib.replace("Survey:","")
 (S/(name+'.kicad_sch')).write_text(header+f'(uuid {uid(name)}) (paper "A4") (lib_symbols '+lib+')'+body+')')
(S/(root+'.kicad_sch')).write_text(main+'(sheet_instances (path "/" (page "1"))))')
(S/(root+'.kicad_pro')).write_text(json.dumps(dict(meta=dict(filename=root+'.kicad_pro',version=1),sheets=[[uid(root),'Root']]+[[uid(n),n] for n in pages]),indent=2))
Path('research/expected.json').write_text(json.dumps(nets,indent=2))


(S/'Survey.kicad_sym').write_text('(kicad_symbol_lib (version 20231120) (generator eeschema) '+library+')')
(S/'sym-lib-table').write_text('(sym_lib_table (version 7) (lib (name "Survey")(type "KiCad")(uri "${KIPRJMOD}/Survey.kicad_sym")(options "")(descr "JR1630RX survey only")))')

