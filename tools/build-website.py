"""Builds website/ from design-canvas/project/*.dc.html. Needs: pip install playwright pillow (with Chromium)."""
import re, pathlib, http.server, threading, functools, hashlib
from PIL import Image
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

# ---- Performance: images, fonts and caching for a fast first visit ----
IMG = OUT/'img'
PHOTOS = ['p9923', 'p9929', 'p9800', 'p9918', 'security-shoulder-patch', 'cctv-camera']
def prepare_images():
    """Photos keep their full size and gain an 800px copy; the shield gets a full and a small copy."""
    for n in PHOTOS:
        full, small = IMG/f'{n}.webp', IMG/f'{n}-800.webp'
        if not full.exists(): full.write_bytes((R/'assets/photos'/f'{n}.webp').read_bytes())
        if not small.exists():
            im = Image.open(full); im.resize((800, round(im.height*800/im.width)), Image.LANCZOS).save(small, 'WEBP', quality=78, method=6)
    logo = Image.open(R/'assets/brand/securicor-shield-logo.png')
    if not (IMG/'shield.webp').exists(): logo.save(IMG/'shield.webp', 'WEBP', quality=90, method=6)
    if not (IMG/'shield-sm.webp').exists(): logo.resize((200, round(logo.height*200/logo.width)), Image.LANCZOS).save(IMG/'shield-sm.webp', 'WEBP', quality=90, method=6)
    if not (IMG/'favicon.png').exists(): logo.resize((192, 217), Image.LANCZOS).quantize(256, method=Image.Quantize.FASTOCTREE).save(IMG/'favicon.png', optimize=True)
prepare_images()
# How wide each photo is drawn (object-fit: cover), so the browser can pick the 800px copy when it is enough.
SIZES = {('index','p9923'):'(max-width:600px) 660px, (max-width:1200px) 960px, 905px',
         ('index','security-shoulder-patch'):'(max-width:1200px) 610px, 460px',
         ('index','cctv-camera'):'(max-width:1200px) 515px, 390px',
         ('index','p9929'):'(max-width:600px) 395px, (max-width:1200px) 1060px, 390px',
         ('index','p9800'):'(max-width:600px) 565px, (max-width:1200px) 900px, 825px'}
FONTS = """<link rel="preload" href="fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>
/* Archivo (SIL Open Font License, fonts/OFL.txt), served from this site: no extra connections to Google Fonts on a first visit. */
@font-face{font-family:'Archivo';font-style:normal;font-display:swap;font-weight:100 900;font-stretch:62% 125%;src:url(fonts/archivo-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:'Archivo';font-style:normal;font-display:swap;font-weight:100 900;font-stretch:62% 125%;src:url(fonts/archivo-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
</style>"""
SITE_JS = 'site.js?v=' + hashlib.sha1((OUT/'site.js').read_bytes()).hexdigest()[:10]
def finish(slug, html):
    html, n = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]*">', lambda m: FONTS, html)
    assert n == 1, (slug, 'font link', n)
    def photo(m):
        tag, name = m[0], m[1]
        if 'srcset=' in tag: return tag
        w = Image.open(IMG/f'{name}.webp').width
        extra = f' srcset="img/{name}-800.webp 800w, img/{name}.webp {w}w" sizes="{SIZES.get((slug, name), "(max-width:600px) 365px, 1000px")}"'
        if 'loading=' not in tag: extra += ' loading="lazy"'
        return tag.replace(f'<img src="img/{name}.webp"', f'<img src="img/{name}.webp"{extra} decoding="async"', 1)
    html = re.sub(r'<img src="img/(' + '|'.join(PHOTOS) + r')\.webp"[^>]*>', photo, html)
    # small logo file wherever the shield is drawn at 66px or less
    html = re.sub(r'<img src="img/shield\.webp"(?= width="(?:44|52)")', '<img src="img/shield-sm.webp"', html)
    html = html.replace('<img src="img/shield.webp" alt="Securicor shield logo">', '<img src="img/shield-sm.webp" width="66" height="75" alt="Securicor shield logo">')
    return html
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
<script src="{SITE_JS}"></script>
<script>
{code}
startPage(Component);
</script>
</body>
</html>
'''
for p,(slug,*_) in PAGES.items(): (OUT/f'{slug}.html').write_text(finish(slug, page(p,'')))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(H, directory=str(OUT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page()
    pg.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    for p,(slug,*_) in PAGES.items():
        pg.goto(f'http://127.0.0.1:{srv.server_port}/{slug}.html', wait_until='domcontentloaded')
        (OUT/f'{slug}.html').write_text(finish(slug, page(p, pg.inner_html('#page'))))
    b.close()
print('built', len(PAGES), 'pages')
