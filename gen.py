import asyncio,sys,json
from playwright.async_api import async_playwright
F='file:///home/claude/labels/node_modules/@fontsource/'
CSS=f"""@font-face{{font-family:IS;src:url({F}instrument-serif/files/instrument-serif-latin-400-normal.woff2)}}
@font-face{{font-family:MR;font-weight:500;src:url({F}manrope/files/manrope-latin-500-normal.woff2)}}
@font-face{{font-family:MR;font-weight:700;src:url({F}manrope/files/manrope-latin-700-normal.woff2)}}
@font-face{{font-family:MR;font-weight:800;src:url({F}manrope/files/manrope-latin-800-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}html,body{{background:transparent}}"""
MARK='<svg viewBox="0 0 120 120" style="width:{s}px;height:{s}px"><circle cx="60" cy="60" r="60" fill="{disc}"/><rect x="34" y="28" width="14" height="64" rx="7" fill="#3A221D"/><rect x="72" y="28" width="14" height="64" rx="7" fill="#3A221D"/><rect x="40" y="57" width="40" height="6" rx="3" fill="#3A221D"/><circle cx="60" cy="40" r="5" fill="#C8202F"/></svg>'
def lockup(p,W,H):
  k=W/1500*p.get('ks',1)
  return f"""<div style="width:{W}px;height:{H}px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#3A221D;text-align:center">
  <div style="display:flex;align-items:center;gap:{18*k}px">{MARK.format(s=int(92*k),disc=p.get('disc','#F2C4CB'))}<span style="font:{int(110*k)}px/1 IS">hundred</span></div>
  <div style="font:800 {int(p.get('big',330)*k)}px/0.95 MR;letter-spacing:.06em;margin:{int(40*k)}px 0 {int(14*k)}px;padding-left:.06em">{p['id']}</div>
  <div style="font:700 {int(62*k)}px/1 MR;letter-spacing:.42em;padding-left:.42em">{p['cat']}</div>
  <div style="width:{int(120*k)}px;height:{max(2,int(5*k))}px;background:#C8202F;border-radius:9px;margin:{int(46*k)}px 0 {int(34*k)}px"></div>
  <div style="font:500 {int(54*k)}px/1.3 MR">{p['sub']}</div>
  <div style="font:600 {int(30*k)}px/1 MR;letter-spacing:.32em;padding-left:.32em;margin-top:{int(30*k)}px;opacity:.6">THE EVERYDAY WELLNESS COLLECTION</div></div>"""
def bg(p,W,H):
  cx=p.get('cx',.5)
  return f"""<div style="width:{W}px;height:{H}px;background:linear-gradient(180deg,{p['bg']},{p.get('bg2',p['bg'])});position:relative;overflow:hidden">
  <div style="position:absolute;left:{cx*100}%;top:50%;width:{H*1.7}px;height:{H*1.7}px;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle at 50% 40%,{p.get('glow','#FFF9F6')},{p.get('glow','#FFF9F6')}00 70%);opacity:.9"></div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:{H*.06}px;background:{p.get('band','#3A221D')};opacity:{p.get('bando',.9)}"></div>
  <div style="position:absolute;left:0;right:0;top:0;height:{H*.06}px;background:{p.get('band','#3A221D')};opacity:{p.get('bando',.9)}"></div></div>"""
async def main():
  P=json.load(open(sys.argv[1]))
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    for p in P:
      W,H=int(p['w']*p.get('dpi',600)),int(p['h']*p.get('dpi',600))
      pg=await b.new_page(viewport={'width':W,'height':H});await pg.goto('file:///home/claude/labels/out/')
      await pg.set_content(f"<style>{CSS}</style>"+bg(p,W,H));await pg.evaluate("document.fonts.ready")
      await pg.screenshot(path=f"out/{p['file']}-bg.png")
      lw=int(p['lw']*p.get('dpi',600));lh=int(p['lh']*p.get('dpi',600))
      await pg.set_viewport_size({'width':lw,'height':lh})
      await pg.set_content(f"<style>{CSS}</style>"+lockup(p,lw,lh));await pg.wait_for_timeout(300);await pg.evaluate("Promise.all([...document.fonts].map(f=>f.load()))")
      await pg.screenshot(path=f"out/{p['file']}-front.png",omit_background=True)
      await pg.close()
    await b.close()
asyncio.run(main())
