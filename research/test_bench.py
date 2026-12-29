from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',headless=True)
 t=b.new_page(viewport={'width':1150,'height':900});errs=[]
 t.on('pageerror',lambda e:errs.append(str(e)))
 t.goto(Path('documentation/U1_bench.html').resolve().as_uri())
 t.wait_for_function('im.naturalWidth>0')
 rows=list(csv.reader(open('documentation/U1_checks.csv')))
 for i,r in enumerate(rows[1:]):
  t.select_option('#pick',str(i))
  assert all(x in t.inner_text('#pair') for x in r[1:3])
 t.select_option('#pick','4')
 t.locator('#pic').screenshot(path='research/extracted/bench.jpeg')
 for k,s in [(3,'OL'),(4,'1.5'),(6,'test, example'),(9,'=test')]:t.fill('#f'+str(k),s)
 t.click('#next');assert not t.input_value('#f3')
 t.click('#prev');assert t.input_value('#f3')=='OL'
 with t.expect_download() as dl:t.click('#save')
 with dl.value.path().open() as f:out=list(csv.reader(f))
 assert len(out)==len(rows) and out[5][3:5]==['OL','1.5'] and out[5][-1]=="'=test" and out[-1][6]=='test, example'
 t.set_viewport_size({'width':390,'height':844})
 print(len(out)-1,'pairs',t.evaluate('[document.body.scrollWidth,innerWidth]'),errs)
 assert not errs
 b.close()
