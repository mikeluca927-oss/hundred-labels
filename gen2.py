import argparse,asyncio,json,math,os,random,shutil
from pathlib import Path
from playwright.async_api import async_playwright
ROOT = Path(__file__).resolve().parent
F = (ROOT / 'fonts').as_uri() + '/'
CSS=f"""@font-face{{font-family:IS;src:url({F}InstrumentSerif-Regular.ttf)}}
@font-face{{font-family:IS;font-style:italic;src:url({F}InstrumentSerif-Italic.ttf)}}
@font-face{{font-family:MR;font-weight:200 800;src:url({F}Manrope.ttf)}}
*{{margin:0;box-sizing:border-box}}html,body{{background:transparent}}"""
MARK='<svg viewBox="0 0 120 120" style="width:{s}px;height:{s}px;flex:none"><circle cx="60" cy="60" r="60" fill="{disc}"/><rect x="34" y="28" width="14" height="64" rx="7" fill="#3A221D"/><rect x="72" y="28" width="14" height="64" rx="7" fill="#3A221D"/><rect x="40" y="57" width="40" height="6" rx="3" fill="#3A221D"/><circle cx="60" cy="40" r="5" fill="#C8202F"/></svg>'
# ---- illustrations (100x100) ----
I={
'peach':'<defs><radialGradient id="pe" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#FFD3A8"/><stop offset=".6" stop-color="#FF9F7A"/><stop offset="1" stop-color="#F0686B"/></radialGradient></defs><path d="M50 18C24 18 10 38 12 58c2 22 20 36 38 36s36-14 38-36C90 38 76 18 50 18z" fill="url(#pe)"/><path d="M50 22c-6 18-6 50 2 70" stroke="#E8676B" stroke-width="2.5" fill="none" opacity=".6"/><path d="M52 20c4-10 12-16 24-14-4 10-12 16-24 14z" fill="#5E9B4A"/><rect x="48" y="8" width="4" height="14" rx="2" fill="#6B4A2E"/>',
'mango':'<defs><linearGradient id="ma" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE07A"/><stop offset=".55" stop-color="#FFB547"/><stop offset="1" stop-color="#FF7E4F"/></linearGradient></defs><path d="M30 14c30-8 58 16 58 44 0 24-20 38-40 36C24 92 8 72 12 50c3-18 6-32 18-36z" fill="url(#ma)"/><path d="M28 30c12-6 30-2 40 10" stroke="#fff" stroke-opacity=".5" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M30 14c-2-6 2-10 8-10" stroke="#5E9B4A" stroke-width="4" fill="none" stroke-linecap="round"/>',
'vanilla':'<g><path d="M50 50 C40 30 30 26 22 30 C30 38 40 44 50 50Z M50 50 C70 40 76 30 74 22 C64 26 56 36 50 50Z M50 50 C60 66 72 72 80 70 C76 60 64 54 50 50Z M50 50 C34 60 28 72 30 80 C40 76 46 64 50 50Z M50 50 C30 52 20 46 16 40 C26 38 40 42 50 50Z" fill="#FFF7E2" stroke="#F1D58A" stroke-width="1.5"/><circle cx="50" cy="50" r="7" fill="#F4C24E"/></g><path d="M14 92 C40 70 66 54 92 40" stroke="#4A2C1C" stroke-width="5" fill="none" stroke-linecap="round"/>',
'cacao':'<g transform="rotate(-18 50 50)"><path d="M18 30h64v40H18z" fill="#5A3324" rx="6"/><rect x="18" y="30" width="64" height="40" rx="6" fill="#6B3E2B"/>'+''.join(f'<rect x="{22+i*20}" y="{34+j*18}" width="16" height="14" rx="3" fill="#8A5639"/>' for i in range(3) for j in range(2))+'</g>',
'bean':'<g transform="rotate(30 50 50)"><ellipse cx="50" cy="50" rx="26" ry="36" fill="#6B3E2B"/><ellipse cx="44" cy="40" rx="8" ry="14" fill="#8A5639" opacity=".7"/><path d="M50 16c-10 14 10 26 0 40s10 26 0 30" stroke="#3A221D" stroke-width="4" fill="none" stroke-linecap="round"/></g>',
'mush':'<path d="M14 50C14 28 32 16 50 16s36 12 36 34c0 6-6 8-36 8S14 56 14 50z" fill="#C97C56"/><circle cx="34" cy="34" r="5" fill="#FFE9D6"/><circle cx="58" cy="28" r="4" fill="#FFE9D6"/><circle cx="68" cy="42" r="3.5" fill="#FFE9D6"/><path d="M40 58h20l4 30c0 4-28 4-28 0z" fill="#FFF1E2"/>',
'orange':'<circle cx="50" cy="50" r="44" fill="#FF8A2B"/><circle cx="50" cy="50" r="38" fill="#FFF1D8"/><circle cx="50" cy="50" r="34" fill="#FFB347"/>'+''.join(f'<path d="M50 50L{50+31*math.cos(i*.785):.1f} {50+31*math.sin(i*.785):.1f}" stroke="#FFF1D8" stroke-width="3"/>' for i in range(8))+'<circle cx="50" cy="50" r="4" fill="#FFF1D8"/>',
'petal':'<defs><linearGradient id="pt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE6EA"/><stop offset="1" stop-color="#F28BA2"/></linearGradient></defs><path d="M50 94C14 74 8 36 30 14c10-10 30-8 40 6 18 26 10 58-20 74z" fill="url(#pt)"/><path d="M50 90C40 66 40 40 48 18" stroke="#fff" stroke-opacity=".6" stroke-width="2.5" fill="none"/>',
'drop':'<defs><linearGradient id="dr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#D9C6F0"/></linearGradient></defs><path d="M50 8C40 30 22 46 22 64a28 28 0 0 0 56 0C78 46 60 30 50 8z" fill="url(#dr)" stroke="#B8A0DC" stroke-width="2"/><ellipse cx="40" cy="58" rx="6" ry="10" fill="#fff" opacity=".9"/>',
'pearl':'<defs><radialGradient id="pr" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#F6E2EA"/><stop offset="1" stop-color="#D3B3C4"/></radialGradient></defs><circle cx="50" cy="50" r="40" fill="url(#pr)"/><ellipse cx="38" cy="34" rx="9" ry="5" fill="#fff" transform="rotate(-30 38 34)"/>',
'leaf':'<defs><linearGradient id="lf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B6D27A"/><stop offset="1" stop-color="#5E8F3A"/></linearGradient></defs><path d="M10 90C8 46 40 10 92 8c2 50-30 84-82 82z" fill="url(#lf)"/><path d="M12 88C36 64 60 38 90 10" stroke="#EAF5D2" stroke-width="2.5" fill="none" stroke-linecap="round"/>',
'rose':'<circle cx="50" cy="52" r="30" fill="#F28BA2"/><path d="M50 30c12 0 20 10 18 22-8-8-20-8-28 0-2-12 0-22 10-22z" fill="#E56A86"/><path d="M36 54c6 10 22 12 30 2" stroke="#C94C6C" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M42 44c4-4 12-4 16 0" stroke="#C94C6C" stroke-width="3" fill="none" stroke-linecap="round"/>',
'moon':'<path d="M66 10A42 42 0 1 0 90 74 34 34 0 1 1 66 10z" fill="#FFF4D6"/>',
'star':'<path d="M50 8l10 30 32 2-25 19 9 31-26-18-26 18 9-31L8 40l32-2z" fill="#FFF4D6"/>',
'reishi':'<path d="M12 56C12 34 30 22 52 22s38 12 38 30c0 10-18 12-40 12S12 64 12 56z" fill="#A4452E"/><path d="M20 50c10-14 50-16 62-2" stroke="#E7A15A" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M42 62h14l2 26c0 4-18 4-18 0z" fill="#F3D9B8"/>',
}
def ill(k,x,y,s,r,op=1,blur=0):
  return f'<svg viewBox="0 0 100 100" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({r}deg);opacity:{op};{"filter:blur(%dpx);"%blur if blur else ""}overflow:visible">{I[k]}</svg>'

I['peach']='<defs><radialGradient id="pe1" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#FFE7C2"/><stop offset=".45" stop-color="#FFB98A"/><stop offset=".8" stop-color="#F27A6E"/><stop offset="1" stop-color="#D9545E"/></radialGradient><radialGradient id="pe2" cx=".3" cy=".25" r=".35"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><linearGradient id="pe3" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#4E8A3A"/><stop offset="1" stop-color="#9CCB63"/></linearGradient></defs><path d="M50 22C30 18 10 34 12 58c2 22 20 36 38 36 20 0 38-14 38-38C88 34 70 18 50 22z" fill="url(#pe1)"/><path d="M50 24C42 40 42 70 52 92" stroke="#C9475A" stroke-opacity=".45" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="34" cy="38" rx="16" ry="12" fill="url(#pe2)"/><path d="M51 22c2-8 4-12 2-16" stroke="#6B4A2E" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M53 16c6-10 18-14 30-10-6 12-18 16-30 10z" fill="url(#pe3)"/><path d="M55 15c8-4 16-6 24-7" stroke="#D8EFB8" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
I['peachslice']='<defs><linearGradient id="ps1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD9A0"/><stop offset="1" stop-color="#FFB26B"/></linearGradient></defs><path d="M10 40C30 20 70 20 90 40L52 92z" fill="#F07A6A"/><path d="M15 42C33 26 67 26 85 42L52 86z" fill="url(#ps1)"/><path d="M30 44c10-6 30-6 40 0" stroke="#fff" stroke-opacity=".6" stroke-width="3" fill="none" stroke-linecap="round"/>'
I['mango']='<defs><radialGradient id="mg1" cx=".7" cy=".3" r=".9"><stop offset="0" stop-color="#FF7A4F"/><stop offset=".35" stop-color="#FFB13D"/><stop offset=".7" stop-color="#F5D04A"/><stop offset="1" stop-color="#9CC04E"/></radialGradient><radialGradient id="mg2" cx=".35" cy=".3" r=".35"><stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs><path d="M24 20C50 4 90 20 90 52c0 26-22 42-44 40C22 90 8 72 10 52 12 36 16 26 24 20z" fill="url(#mg1)"/><ellipse cx="40" cy="36" rx="18" ry="11" fill="url(#mg2)" transform="rotate(-20 40 36)"/><path d="M26 20c-2-6 2-12 10-12" stroke="#6B4A2E" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M34 10c8-8 22-8 30 0-10 6-20 6-30 0z" fill="#5E9B4A"/>'
I['mangocube']='<defs><linearGradient id="mc1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFD25A"/><stop offset="1" stop-color="#FF9A2E"/></linearGradient></defs><path d="M14 60C14 30 40 12 70 16c14 2 20 14 18 30-4 28-30 44-52 42-14-2-22-12-22-28z" fill="#F07A3A"/><path d="M20 58c0-24 22-38 48-36 10 1 14 10 14 22-2 22-24 36-42 34-12-2-20-8-20-20z" fill="url(#mc1)"/><path d="M30 34l40 40M44 26l36 36M24 48l34 34M38 70l34-34M30 58l34-34M48 78l30-30" stroke="#E98A20" stroke-width="2" opacity=".7"/>'
I['rose']='<defs><radialGradient id="ro1" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#FFB3C3"/><stop offset="1" stop-color="#E25578"/></radialGradient></defs><circle cx="50" cy="52" r="36" fill="url(#ro1)"/><path d="M22 54c0-18 14-30 30-30 10 0 18 4 22 10-12-4-26 0-32 10-4 6-4 14 0 20-12 0-20-4-20-10z" fill="#F07E99"/><path d="M78 50c0 18-12 32-28 32-8 0-16-4-20-10 12 4 24 0 30-8 4-6 4-14 2-20 10 0 16 2 16 6z" fill="#D9466C"/><path d="M40 46c4-8 16-10 22-4 4 4 2 12-6 14-6 2-12-2-10-8" stroke="#B8345A" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="38" cy="36" rx="8" ry="5" fill="#fff" opacity=".45" transform="rotate(-30 38 36)"/>'
def ill(k,x,y,s,r,op=1,blur=0):
  return f'<svg viewBox="0 0 100 100" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({r}deg);opacity:{op};filter:drop-shadow(0 {s*.04}px {s*.05}px rgba(80,30,30,.22));overflow:visible">{I[k]}</svg>'

I['peachhalf']='<defs><radialGradient id="ph1" cx=".45" cy=".45" r=".6"><stop offset="0" stop-color="#FFD27A"/><stop offset=".7" stop-color="#FFB347"/><stop offset="1" stop-color="#F59A3C"/></radialGradient><radialGradient id="ph2" cx=".4" cy=".35"><stop offset="0" stop-color="#A2553A"/><stop offset="1" stop-color="#6B2F1E"/></radialGradient></defs><circle cx="50" cy="50" r="42" fill="#EE6F6A"/><circle cx="50" cy="50" r="37" fill="url(#ph1)"/><path d="M50 30c10 0 16 8 16 20s-7 20-16 20-16-8-16-20 6-20 16-20z" fill="url(#ph2)"/><path d="M44 38c2 8 2 16 0 24M56 38c-2 8-2 16 0 24" stroke="#4A1F12" stroke-width="1.6" opacity=".6"/><ellipse cx="32" cy="32" rx="8" ry="5" fill="#fff" opacity=".45" transform="rotate(-35 32 32)"/>'
I['rosehip']='<defs><radialGradient id="rh1" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#FF8A6A"/><stop offset=".6" stop-color="#E0352E"/><stop offset="1" stop-color="#A8201F"/></radialGradient></defs><ellipse cx="50" cy="56" rx="26" ry="34" fill="url(#rh1)"/><ellipse cx="40" cy="44" rx="7" ry="11" fill="#fff" opacity=".45" transform="rotate(-15 40 44)"/><path d="M50 24 40 8M50 24 50 6M50 24 60 8M50 24 34 16M50 24 66 16" stroke="#3E5E2A" stroke-width="3.5" stroke-linecap="round"/>'
I['camellia']='<defs><radialGradient id="cm1" cx=".5" cy=".5" r=".55"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F7B6C6"/></radialGradient></defs>'+''.join(f'<ellipse cx="50" cy="24" rx="18" ry="24" fill="url(#cm1)" stroke="#F09AB0" stroke-width="1" transform="rotate({i*60} 50 50)"/>' for i in range(6))+'<circle cx="50" cy="50" r="12" fill="#FFD45C"/>'+''.join(f'<circle cx="{50+8*math.cos(i)}" cy="{50+8*math.sin(i)}" r="2" fill="#E7A21E"/>' for i in range(0,7))

I['mush']='<defs><radialGradient id="sh1" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#B07A52"/><stop offset=".7" stop-color="#7A4A2E"/><stop offset="1" stop-color="#5A3420"/></radialGradient><linearGradient id="sh2" x1="0" x2="1"><stop offset="0" stop-color="#FFF6EA"/><stop offset="1" stop-color="#E6D2BA"/></linearGradient></defs><path d="M42 54h16l3 32c0 5-22 5-22 0z" fill="url(#sh2)"/><path d="M10 54C10 30 30 16 50 16s40 14 40 38c0 6-18 8-40 8S10 60 10 54z" fill="url(#sh1)"/><path d="M14 56c12 4 60 4 72 0" stroke="#EAD8C2" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M30 30c4-4 10-6 14-6M58 24c6 0 12 4 14 8" stroke="#C99A72" stroke-width="2.5" fill="none" stroke-linecap="round" opacity=".7"/><ellipse cx="36" cy="30" rx="10" ry="5" fill="#fff" opacity=".18" transform="rotate(-20 36 30)"/>'
I['lionsmane']='<defs><radialGradient id="lm1" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#FFFBF2"/><stop offset="1" stop-color="#E9D7B8"/></radialGradient></defs><path d="M18 40C18 22 34 12 50 12s32 10 32 28c0 6-2 10-4 14H22c-2-4-4-8-4-14z" fill="url(#lm1)"/>'+''.join(f'<path d="M{22+i*4.2} 50 q{1.5 if i%2 else -1.5} 16 0 {22+(i%3)*6}" stroke="#E2CBA4" stroke-width="3.2" fill="none" stroke-linecap="round"/>' for i in range(14))+'<ellipse cx="38" cy="26" rx="10" ry="6" fill="#fff" opacity=".8"/>'
I['chaga']='<path d="M16 40l14-18 26-6 24 10 6 22-10 24-26 10-24-8-12-18z" fill="#2E1E16"/><path d="M30 46l12-12 18 0 12 12-4 16-16 8-16-6z" fill="#C2722E"/><path d="M38 48l8-6 10 1 6 7-3 9-10 4-9-4z" fill="#E09A52"/><path d="M22 34l6-6M70 30l6 4M78 54l-4 6" stroke="#4A3428" stroke-width="3" stroke-linecap="round"/>'

def bg(p,W,H):
  fx0,fx1=p['front'];X0,X1=fx0*W,fx1*W;fw=X1-X0;u=H/100;h=''
  rnd=random.Random(p['file'])
  pts=[(0.02,0.08,24),(0.86,0.06,20),(-0.02,0.62,28),(0.84,0.6,26),(0.12,0.78,14),(0.74,0.80,12),(0.20,0.02,11),(0.66,0.02,13)]
  ks=p['ill']
  for i,(a,b,s) in enumerate(pts):
    k=ks[i%len(ks)];sz=s*u*p.get('is',1)
    h+=ill(k,X0+a*fw,b*H,sz,rnd.randint(-35,35),1,0)
  return f"""<div style="width:{W}px;height:{H}px;background:linear-gradient(160deg,{p['bg']},{p['bg2']});position:relative;overflow:hidden">
  <div style="position:absolute;left:{X0+fw*.5-H*.55}px;top:{H*-.05}px;width:{H*1.1}px;height:{H*1.1}px;border-radius:50%;background:{p['glow']};opacity:.75"></div>{h}</div>"""
def lockup(p,W,H):
  k=W/1500
  badges=''.join(f'<span style="display:inline-block;background:#3A221D;color:{p["glow"]};font:800 {int(34*k)}px/1 MR;letter-spacing:.06em;padding:{int(16*k)}px {int(26*k)}px;border-radius:{int(40*k)}px;margin:0 {int(8*k)}px">{b}</span>' for b in p['badges'])
  return f"""<div style="width:{W}px;height:{H}px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#3A221D;text-align:center">
  <div style="display:flex;align-items:center;gap:{18*k}px">{MARK.format(s=int(86*k),disc=p.get('disc','#FFF9F6'))}<span style="font:{int(104*k)}px/1 IS">hundred</span></div>
  <div style="font:800 {int(p.get('big',340)*k)}px/0.9 MR;letter-spacing:-.01em;margin:{int(26*k)}px 0 {int(6*k)}px">{p['id']}</div>
  <div style="font:700 {int(56*k)}px/1 MR;letter-spacing:.38em;padding-left:.38em">{p['cat']}</div>
  <div style="font:italic {int(96*k)}px/1.05 IS;margin:{int(24*k)}px 0 {int(26*k)}px;color:{p.get('accent','#C8202F')}">{p['tag']}</div>
  <div>{badges}</div></div>"""
async def render_page(page, html, width, height, destination, transparent=False):
  await page.set_viewport_size({'width': width, 'height': height})
  await page.set_content(f"<style>{CSS}</style>" + html)
  await page.evaluate("""async () => {
    await Promise.all([
      document.fonts.load('104px IS'),
      document.fonts.load('italic 96px IS'),
      document.fonts.load('800 340px MR')
    ]);
    await document.fonts.ready;
    if ([...document.fonts].some(font => font.status === 'error')) {
      throw new Error('A brand font failed to load');
    }
  }""")
  await page.screenshot(path=str(destination), omit_background=transparent)

async def main():
  parser = argparse.ArgumentParser(description='Render existing Hundred label artwork.')
  parser.add_argument('config', type=Path)
  parser.add_argument('products', nargs='*', help='Optional config file keys to render')
  parser.add_argument('--output', type=Path, default=ROOT / 'out')
  parser.add_argument('--dpi', type=int, help='Override config DPI (default 600)')
  args = parser.parse_args()
  products = json.loads(args.config.read_text())
  if args.products:
    unknown = set(args.products) - {p['file'] for p in products}
    if unknown:
      parser.error('Unknown product keys: ' + ', '.join(sorted(unknown)))
    products = [p for p in products if p['file'] in args.products]
  if args.dpi is not None and args.dpi < 72:
    parser.error('--dpi must be at least 72')
  for name in ('InstrumentSerif-Regular.ttf', 'InstrumentSerif-Italic.ttf', 'Manrope.ttf'):
    if not (ROOT / 'fonts' / name).is_file():
      raise FileNotFoundError(f'Missing brand font: {ROOT / "fonts" / name}')
  # Validate all illustration keys before rendering any files.
  for product in products:
    missing = set(product['ill']) - I.keys()
    if missing:
      raise ValueError(f"{product['file']}: missing illustrations {sorted(missing)}. Use run_spark.py for SPARK and trio configs.")
  args.output.mkdir(parents=True, exist_ok=True)
  executable = os.environ.get('HUNDRED_CHROMIUM') or shutil.which('google-chrome') or shutil.which('chromium')
  launch = {'executable_path': executable} if executable else {}
  manifest = []
  async with async_playwright() as pw:
    browser = await pw.chromium.launch(**launch)
    try:
      page = await browser.new_page()
      # Local navigation lets Chromium load the bundled brand fonts.
      await page.goto((ROOT / 'fonts').as_uri() + '/')
      for product in products:
        dpi = args.dpi or product.get('dpi', 600)
        width, height = round(product['w'] * dpi), round(product['h'] * dpi)
        front_width, front_height = round(product['lw'] * dpi), round(product['lh'] * dpi)
        prefix = product['file']
        await render_page(page, bg(product, width, height), width, height, args.output / f'{prefix}-bg.png')
        await render_page(page, lockup(product, front_width, front_height), front_width, front_height, args.output / f'{prefix}-front.png', True)
        manifest.append({'product': prefix, 'dpi': dpi, 'background': {'file': f'{prefix}-bg.png', 'pixels': [width, height], 'inches': [product['w'], product['h']]}, 'front': {'file': f'{prefix}-front.png', 'pixels': [front_width, front_height], 'inches': [product['lw'], product['lh']]}})
      await page.close()
    finally:
      await browser.close()
  (args.output / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
  print(f'Rendered {len(manifest)} label pairs to {args.output}')

if __name__ == '__main__':
  asyncio.run(main())
