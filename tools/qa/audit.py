"""Site audit: console errors, failed requests, horizontal overflow, broken images, clipped or tiny text,
small tap targets (raw element boxes) and an axe-core scan, for every page at ten widths.
Usage: serve website/ (python3 -m http.server 4600 -d website), then
  npm i axe-core && python3 tools/qa/audit.py http://localhost:4600
QA_FONT=<path to an Archivo woff2> stands in for Google Fonts where they cannot load."""
import json,sys,re,os,collections
from playwright.sync_api import sync_playwright
import os
FONT=open(os.environ['QA_FONT'],'rb').read() if os.environ.get('QA_FONT') else None
CSS="@font-face{font-family:'Archivo';font-weight:100 900;font-stretch:62% 125%;src:url(https://fonts.gstatic.com/a.woff2)}"
AXE=open(os.environ.get('AXE_JS','node_modules/axe-core/axe.min.js')).read()
base=sys.argv[1]
PAGES=['index','about','services','founders','contact']
SIZES=[(320,568),(360,740),(390,844),(430,932),(768,1024),(1024,768),(1280,800),(1440,900),(1920,1080),(2560,1080)]
report=collections.defaultdict(list)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W,H in SIZES:
        mob=W<800
        ctx=b.new_context(viewport={'width':W,'height':H},is_mobile=mob,has_touch=mob)
        if FONT: ctx.route('https://fonts.googleapis.com/**',lambda q:q.fulfill(status=200,content_type='text/css',body=CSS))
        if FONT: ctx.route('https://fonts.gstatic.com/**',lambda q:q.fulfill(status=200,content_type='font/woff2',body=FONT))
        for p in PAGES:
            pg=ctx.new_page(); errs=[]; fails=[]
            pg.on('console',lambda m: m.type in('error','warning') and errs.append(m.type+': '+m.text[:160]))
            pg.on('pageerror',lambda e: errs.append('pageerror: '+str(e)[:160]))
            pg.on('response',lambda r: r.status>=400 and fails.append(f'{r.status} {r.url}'))
            pg.on('requestfailed',lambda r: fails.append('failed '+r.url))
            pg.goto(f'{base}/{p}.html',wait_until='networkidle'); pg.wait_for_timeout(400)
            # scroll through to trigger lazy content
            pg.evaluate("async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,30))}scrollTo(0,0)}"); pg.wait_for_timeout(300)
            r=pg.evaluate("""()=>{const W=innerWidth;const over=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1)){let p=e.parentElement,hid=false;while(p&&p!==document.body){const cs=getComputedStyle(p);if(cs.overflowX!=='visible'){hid=true;break}p=p.parentElement}if(!hid)over.push((e.tagName+'.'+(e.className.baseVal??e.className)).slice(0,60)+' '+Math.round(r.left)+'..'+Math.round(r.right))}});
              const broken=[...document.images].filter(i=>i.complete&&!i.naturalWidth&&!i.closest('[hidden]')).map(i=>i.getAttribute('src'));
              const small=[];document.querySelectorAll('a[href],button,input,select,textarea,[role=tab]').forEach(e=>{const r=e.getBoundingClientRect();if(e.classList.contains('tap'))return;/* hit area comes from .tap::before; keys.py checks it */
              if(!r.width||e.closest('[hidden]')||getComputedStyle(e).visibility==='hidden')return;if((r.height<24||r.width<24))small.push((e.tagName+' '+(e.textContent||e.getAttribute('aria-label')||'').trim()).slice(0,40)+' '+Math.round(r.width)+'x'+Math.round(r.height))});
              const clipped=[];document.querySelectorAll('h1,h2,h3,p,a,button,span,li').forEach(e=>{if(e.children.length)return;const cs=getComputedStyle(e);if(e.scrollWidth>e.clientWidth+2&&cs.overflow!=='visible'&&e.clientWidth)clipped.push(e.textContent.trim().slice(0,40))});
              const tiny=[];document.querySelectorAll('p,li,a,span,label,small,button').forEach(e=>{if(!e.textContent.trim()||e.children.length)return;const r=e.getBoundingClientRect();if(!r.width)return;const fs=parseFloat(getComputedStyle(e).fontSize);if(fs<12.5)tiny.push(fs+'px '+e.textContent.trim().slice(0,30))});
              return {sw:document.documentElement.scrollWidth,W,over:over.slice(0,6),broken,small:small.slice(0,12),clipped:clipped.slice(0,6),tiny:tiny.slice(0,6)}}""")
            key=f'{p}@{W}'
            if r['sw']>r['W']: report['overflow'].append(f"{key} sw={r['sw']} {r['over']}")
            if r['broken']: report['broken_img'].append(f"{key} {r['broken']}")
            if r['small']: report['small_targets'].append(f"{key} {r['small']}")
            if r['clipped']: report['clipped'].append(f"{key} {r['clipped']}")
            if r['tiny']: report['tiny_text'].append(f"{key} {r['tiny']}")
            if errs: report['console'].append(f"{key} {errs[:4]}")
            if fails: report['http'].append(f"{key} {fails[:4]}")
            if W in (390,1440):
                pg.add_script_tag(content=AXE)
                ax=pg.evaluate("async()=>{const r=await axe.run(document,{resultTypes:['violations']});return r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,help:v.help,sample:v.nodes.slice(0,3).map(n=>n.target.join(' ')+' :: '+(n.failureSummary||'').slice(0,140))}))}")
                for v in ax: report['axe'].append(f"{key} [{v['impact']}] {v['id']} x{v['n']}: {v['help']} | {v['sample']}")
            pg.close()
        ctx.close()
    b.close()
for k,v in report.items():
    print('==',k,len(v))
    for x in v[:40]: print('  ',x)
