from pathlib import Path
from playwright.sync_api import sync_playwright
import pymupdf as pdf
with sync_playwright() as pw:
 b=pw.chromium.launch(channel="msedge",headless=True)
 t=b.new_page(viewport={'width':1550,'height':1040});errs=[]
 t.on('pageerror',lambda e:errs.append(str(e)))
 t.goto(Path('documentation/logic_inspector.html').resolve().as_uri())
 for i,button in enumerate(t.locator('#buttons button').all()):
  button.click()
  if i in (0,1,3,4):
   t.locator('#mix').evaluate('(el,x)=>{el.value=x;el.dispatchEvent(new Event("input"))}',0 if i==0 else 88)
   t.locator('#pic').screenshot(path=f'research/extracted/logic{i}.jpeg',quality=95)
 for a,b1,c in [(1,14,4),(4,11,1),(3,3,5),(5,6,2)]:
  for f,v in zip(['pos','neg','cs'],[a,b1,c]): t.select_option('#'+f,str(v))
  print(t.inner_text('#note'))
 with t.expect_download() as dl: t.click('#save')
 print(dl.value.path().read_text())
 t.click('#reset');t.click('#toggle');t.click('#flip')
 t.set_viewport_size({'width':390,'height':844});print('mobile',t.evaluate('[document.body.scrollWidth,innerWidth]'))
 print('Errors',errs);b.close()
for i,p in enumerate(pdf.open('documentation/survey.pdf')):
 p.get_pixmap(matrix=pdf.Matrix(.85,.85)).save(f'research/extracted/p2_{i}.jpeg')

