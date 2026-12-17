import asyncio,random
from playwright.async_api import async_playwright
import gen2
from gen2 import CSS,ill,lockup
D=300;W,H=13*D,19*D
fx0,fx1,fy0,fy1=6.61*D,10.12*D,5.41*D,14.66*D;fw=fx1-fx0
p={"file":"v3-am","id":"AM","cat":"MUSHROOM COFFEE","tag":"your 7am class cup","badges":["LION'S MANE + CHAGA","MEDIUM ROAST"],"bg":"#F1DCC8","bg2":"#D9B394","glow":"#FFF6EE","accent":"#B5482E"}
items=[('bean',.04,.03,.28,-20),('mush',.54,.01,.34,8),('bean',.38,.15,.2,35),('chaga',.0,.21,.24,-12),('bean',.76,.24,.2,60),('bean',.1,.63,.15,20),('mush',.7,.6,.18,-10)]
h=''
for k,a,b,s,r in items: h+=ill(k,fx0+a*fw,fy0+b*(fy1-fy0),s*fw,r)
html=f'''<div style="width:{W}px;height:{H}px;background:linear-gradient(170deg,{p['bg']},{p['bg2']});position:relative;overflow:hidden">
<div style="position:absolute;left:{fx0-fw*.15}px;top:{fy0+(fy1-fy0)*.28}px;width:{fw*1.3}px;height:{fw*1.3}px;border-radius:50%;background:{p['glow']};opacity:.8"></div>{h}</div>'''
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':W,'height':H});await pg.goto('file:///home/claude/labels/out/')
    await pg.set_content(f"<style>{CSS}</style>"+html);await pg.wait_for_timeout(300)
    await pg.screenshot(path='out/v3-am-bg.png')
    lw,lh=int(3.3*600),int(2.6*600)
    await pg.set_viewport_size({'width':lw,'height':lh})
    await pg.set_content(f"<style>{CSS}</style>"+lockup(p,lw,lh));await pg.wait_for_timeout(300);await pg.evaluate("Promise.all([...document.fonts].map(f=>f.load()))");await pg.wait_for_timeout(200)
    await pg.screenshot(path='out/v3-am-front.png',omit_background=True)
    await b.close()
asyncio.run(main())
