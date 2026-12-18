"""Builds website/ from design-canvas/project/*.dc.html. Needs: pip install playwright (with Chromium)."""
import re, pathlib, http.server, threading, functools
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT = R/'design-canvas/project', R/'website'
PAGES = {'Main':('index','Securicor Ethiopia | Security guards, CCTV and facility services','Trained security guards, CCTV systems and facility services for embassies, international agencies and businesses across Ethiopia.'),
 'About':('about','About | Securicor Ethiopia','About Securicor Ethiopia P.L.C, its locations and its clients.'),
 'Services':('services','Services | Securicor Ethiopia','Security guarding, CCTV and technical security, cleaning and operational support in Ethiopia.'),
 'Founders':('founders','Founders | Securicor Ethiopia','The founder of Securicor Ethiopia P.L.C.'),
 'Contact':('contact','Contact | Securicor Ethiopia','Contact Securicor Ethiopia in Addis Ababa.')}
NAMES = {'The World Bank':'worldbank','UNOPS':'unops','World Food Programme':'wfp','IFRC':'ifrc','Food and Agriculture Organization of the United Nations':'fao','JICA':'jica','JSI Research & Training Institute':'jsi','Catholic Relief Services':'crs','Equip Ministries International':'equip','Peace Corps':'peacecorps','Horn of Africa Evangelical Mission Engagers':'unknownB','Client organisation':'unknownA','Royal Embassy of Saudi Arabia':'saudi','Embassy of the State of Libya':'libya','Bolivarian Republic of Venezuela':'venezuela','Republic of Kenya':'kenya','Republic of Namibia':'namibia','Republic of Malawi':'malawi','Kenya Airways':'kenyaairways','Safaricom':'safaricom','Dangote Cement':'dangote','National Cement':'nationalcement','SBI Holdings':'sbi','Wingu Africa':'wingu','Raxio':'raxio','Nunhems':'nunhems','Tide':'tide','NK Design':'nk','Puls Trading':'puls','Beker':'beker','ABH':'abh','Freighters International (Pabome) PLC':'freighters','Komari Beverage':'komari','ICS Addis':'ics','Tuba Media Productions':'media'}
BLOB = {'1db01ceb61acb5d83c11e3f30c866c18':'shield.webp','6a7a305723533f266c251308f0581e98':'p9923.webp','a478de463fb85e6c692335f33e4b7caa':'security-shoulder-patch.webp','4f4ef27f65c3063298cfa424f4659ac9':'cctv-camera.webp','3b3d4d8ac2260f226713cbb4e322dc37':'p9929.webp','9e17c3c36505cdbff19cde51b91e384f':'p9800.webp','771aceb3f42271b329162504616d849b':'p9918.webp'}
src = {p:(SRC/f'{p}.dc.html').read_text() for p in PAGES}
for s in src.values():
    for n,b in re.findall(r'"name": "([^"]*)", "src": "/_blob/(\w+)"', s): BLOB[b] = f'logos/{NAMES[n]}.webp'
def page(p, pre):
    s = re.sub(r'/_blob/(\w+)', lambda m:'img/'+BLOB[m[1]], src[p])
    for q,(slug,*_) in PAGES.items(): s = s.replace(f'{q}.dc.html', './' if slug=='index' else f'{slug}.html')
    head = re.search(r'<helmet>(.*?)</helmet>', s, re.S)[1].strip()
    body = re.search(r'</helmet>(.*?)</x-dc>', s, re.S)[1].strip()
    code = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', s, re.S)[1].strip()
    _,title,desc = PAGES[p]
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/favicon.png">
<meta name="theme-color" content="#0D1238">
{head}
</head>
<body>
<div id="page">{pre}</div>
<template id="page-template">{body}</template>
<script src="site.js"></script>
<script>
{code}
startPage(Component);
</script>
</body>
</html>
'''
for p,(slug,*_) in PAGES.items(): (OUT/f'{slug}.html').write_text(page(p,''))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(H, directory=str(OUT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page()
    pg.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    for p,(slug,*_) in PAGES.items():
        pg.goto(f'http://127.0.0.1:{srv.server_port}/{slug}.html', wait_until='domcontentloaded')
        (OUT/f'{slug}.html').write_text(page(p, pg.inner_html('#page')))
    b.close()
print('built', len(PAGES), 'pages')
