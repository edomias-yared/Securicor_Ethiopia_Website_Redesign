"""Keyboard tests: tab arrow keys, skip link, main landmark, touch areas. Usage: python3 tools/qa/keys.py http://localhost:4600"""
import sys
from playwright.sync_api import sync_playwright
base=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    sel=lambda: pg.evaluate("[...document.querySelectorAll('[role=tab]')].map(t=>t.getAttribute('aria-selected')[0]+t.tabIndex).join(' ')")
    foc=lambda: pg.evaluate("document.activeElement.id")
    vis=lambda: pg.evaluate("[...document.querySelectorAll('[role=tabpanel]')].map(p=>p.id+'<'+p.getAttribute('aria-labelledby')+'>').join(',')")
    for p in ['services','about']:
        pg.goto(f'{base}/{p}.html'); pg.wait_for_timeout(300)
        pg.locator('[role=tab]').first.focus()
        for k in ['ArrowRight','ArrowRight','ArrowLeft','End','Home','ArrowLeft']:
            pg.keyboard.press(k); pg.wait_for_timeout(120)
            print(p,k.ljust(10),sel(),'focus=',foc(),'panel=',vis())
        # Tab from selected tab goes into the panel
        pg.keyboard.press('Tab'); print(p,'Tab ->',pg.evaluate("document.activeElement.getAttribute('role')||document.activeElement.tagName"))
        # controls reference existing panel
        print(p,'aria-controls valid for selected:',pg.evaluate("(()=>{const t=document.querySelector('[role=tab][aria-selected=true]');return !!document.getElementById(t.getAttribute('aria-controls'))})()"))
    # mouse click still works
    pg.goto(f'{base}/services.html'); pg.locator('[role=tab]').nth(1).click(); pg.wait_for_timeout(150); print('click',sel())
    # one-contract cards
    pg.locator('.bnd-card').nth(2).click(); pg.wait_for_timeout(300); print('card',sel())
    # skip link
    pg.goto(f'{base}/contact.html'); pg.wait_for_timeout(200); pg.keyboard.press('Tab')
    print('first tab:',pg.evaluate("[document.activeElement.textContent, getComputedStyle(document.activeElement).top]"))
    pg.keyboard.press('Enter'); pg.wait_for_timeout(200); print('after enter focus:',foc(),'url',pg.url.split('/')[-1])
    print('main count', [pg.goto(f'{base}/{p}.html') and pg.evaluate("document.querySelectorAll('main').length") for p in ['index','about','services','founders','contact']])
    print('errors',errs)
    # tap areas on mobile
    ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); m=ctx.new_page()
    for p in ['index','contact','about']:
        m.goto(f'{base}/{p}.html'); m.wait_for_timeout(300)
        r=m.evaluate("""()=>[...document.querySelectorAll('a.tap')].filter(a=>a.getClientRects().length).map(a=>{const r=a.getBoundingClientRect(),b=getComputedStyle(a,'::before');
          a.scrollIntoView({block:'center'});const q=a.getBoundingClientRect();
          const hit=(x,y)=>{const e=document.elementFromPoint(x,y);return e&&(e===a||a.contains(e))};
          return [a.textContent.trim().slice(0,18),Math.round(q.width+8)+'x'+Math.round(q.height+12),hit(q.left-2,q.top-4)&&hit(q.right+2,q.bottom+4)]})""")
        print('tap',p,r)
    b.close()
