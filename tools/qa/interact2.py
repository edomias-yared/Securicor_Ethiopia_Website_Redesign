"""Interaction tests: mobile menu, Services and About tabs, Contact form validation, keyboard focus. Usage: python3 tools/qa/interact2.py http://localhost:4600"""
import json,sys
from playwright.sync_api import sync_playwright
base=sys.argv[1]
out=[]
def log(*a): print(*a); 
with sync_playwright() as pw:
    b=pw.chromium.launch()
    ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    # mobile menu on each page
    for p in ['index','about','services','founders','contact']:
        pg.goto(f'{base}/{p}.html'); pg.wait_for_timeout(300)
        btn=pg.locator('header button[aria-expanded]')
        btn.tap(); pg.wait_for_timeout(250)
        o=(btn.get_attribute('aria-expanded'),btn.get_attribute('aria-label'),pg.locator('header nav.mob').is_visible())
        btn.tap(); pg.wait_for_timeout(250)
        c=(btn.get_attribute('aria-expanded'),pg.locator('header nav.mob').count())
        log('menu',p,'open',o,'closed',c)
    # services tabs
    pg.goto(f'{base}/services.html'); pg.wait_for_timeout(300)
    tabs=pg.locator('[role=tab]'); n=tabs.count(); log('services tabs',n,[tabs.nth(i).inner_text()[:20] for i in range(n)])
    for i in range(n):
        tabs.nth(i).tap(); pg.wait_for_timeout(250)
        sel=[tabs.nth(j).get_attribute('aria-selected') for j in range(n)]
        vis=pg.evaluate("[...document.querySelectorAll('[role=tabpanel]')].filter(e=>e.offsetParent).map(e=>(e.querySelector('h2,h3')||e).textContent.trim().slice(0,30))")
        log(' tab',i,sel,vis)
    # keyboard on tabs
    tabs.nth(0).focus(); pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(200)
    log(' arrowright focus ->',pg.evaluate("document.activeElement.textContent.trim().slice(0,30)"),[tabs.nth(j).get_attribute('aria-selected') for j in range(n)])
    # one-contract cards jump to tabs
    cards=pg.locator('.bnd-card'); log(' bnd cards',cards.count())
    if cards.count():
        cards.nth(2).tap(); pg.wait_for_timeout(500)
        log(' after card3',[tabs.nth(j).get_attribute('aria-selected') for j in range(n)],'url',pg.url.split('/')[-1])
    # about client tabs
    pg.goto(f'{base}/about.html'); pg.wait_for_timeout(300)
    t=pg.locator('[role=tab]'); n=t.count()
    for i in range(n):
        t.nth(i).tap(); pg.wait_for_timeout(200)
        log(' about tab',i,t.nth(i).inner_text()[:24],'logos visible',pg.evaluate("[...document.querySelectorAll('.logo-grid img')].filter(i=>i.offsetParent).length"))
    # contact form
    pg.goto(f'{base}/contact.html'); pg.wait_for_timeout(300)
    send=pg.locator('form a.btn-red')
    send.tap(); pg.wait_for_timeout(300)
    log('form empty: errors',pg.locator('.ferr:visible').all_inner_texts(),'url',pg.url.split('/')[-1],'status',pg.locator('form [role=status]').inner_text()[:80])
    pg.fill('#f-name','Abebe'); pg.fill('#f-email','abebe@'); pg.fill('#f-msg','Need guards'); pg.wait_for_timeout(200)
    log('bad email: errors',pg.locator('.ferr:visible').all_inner_texts(),'href',send.get_attribute('href')[:30])
    pg.fill('#f-email','abebe@example.com'); pg.select_option('#f-svc',index=1); pg.wait_for_timeout(200)
    log('valid: errors',pg.locator('.ferr:visible').all_inner_texts(),'href',send.get_attribute('href')[:120])
    log('focus kept on input after typing:',pg.evaluate("document.activeElement.id"))
    log('page errors',errs)
    ctx.close()
    # keyboard focus visibility on desktop
    ctx=b.new_context(viewport={'width':1440,'height':900}); pg=ctx.new_page()
    for p in ['index','contact']:
        pg.goto(f'{base}/{p}.html'); pg.wait_for_timeout(300)
        bad=[];seen=0
        for k in range(40):
            pg.keyboard.press('Tab')
            r=pg.evaluate("""()=>{const e=document.activeElement;if(!e||e===document.body)return null;const cs=getComputedStyle(e);const vis=(cs.outlineStyle!=='none'&&parseFloat(cs.outlineWidth)>0)||cs.boxShadow!=='none';return [e.tagName+' '+(e.textContent||e.id||'').trim().slice(0,24),vis]}""")
            if not r: continue
            seen+=1
            if not r[1]: bad.append(r[0])
        log('focus',p,'tabbed',seen,'no visible indicator:',sorted(set(bad))[:12])
    b.close()
