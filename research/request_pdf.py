from pathlib import Path
import pymupdf as pdf
from playwright.sync_api import sync_playwright
out=Path('documentation/JR1630RX_U1_request.pdf')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel="msedge",headless=True)
 t=b.new_page()
 t.goto(Path('research/request.html').resolve().as_uri())
 t.evaluate('document.fonts.ready')
 assert t.evaluate('Array.from(document.images).every(i=>i.naturalWidth>0)')
 t.pdf(path=str(out),prefer_css_page_size=True,print_background=True,display_header_footer=False)
 b.close()
with pdf.open(out) as d:
 print(len(d),out.stat().st_size)
 for i,p in enumerate(d):
  p.get_pixmap(matrix=pdf.Matrix(1.15,1.15)).save(f'research/extracted/request{i}.jpeg')
 assert len(d)==1 and '20170811' in d[0].get_text() and 'Flash' in d[0].get_text()

