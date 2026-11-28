# İkon ve iPhone açılış görselleri — python3 tools/ikon-uret.py
from pathlib import Path
from playwright.sync_api import sync_playwright

A = Path(__file__).resolve().parent.parent / 'assets'
BOYUT = [(440,956,3),(402,874,3),(430,932,3),(393,852,3),(390,844,3),(428,926,3),(375,812,3),(414,896,3),(414,896,2),(375,667,2),(414,736,3)]
IKON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'
  '<defs><linearGradient id="z" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1E8A68"/><stop offset=".5" stop-color="#0F5B47"/><stop offset="1" stop-color="#08332A"/></linearGradient></defs>'
  '<rect width="512" height="512" fill="url(#z)"/>'
  '<g transform="translate(0 10)">'  # dikey orta
  '<path d="M140 400V238Q140 140 256 92Q372 140 372 238V400Z" fill="#F2D9A0" fill-opacity=".38"/>'
  '<path d="M180 400V250Q180 176 256 142Q332 176 332 250V400Z" fill="#F2D9A0"/>'
  '<circle cx="256" cy="262" r="40" fill="#0F5B47"/><circle cx="274" cy="250" r="34" fill="#F2D9A0"/></g></svg>')

def acilis(w, gece):
    r = w / 390
    if gece:
        zemin = 'radial-gradient(ellipse 105% 62% at 50% 40%,#175040 0%,#0F3A2E 38%,#0B2A22 68%,#07170F 100%)'
        baslik, ad, bes, nokta, golge = '#F4EBD3', '#C9A24E', 'rgba(244,235,211,.66)', '#C9A24E', '0,0,0'
    else:
        zemin = 'radial-gradient(ellipse 105% 62% at 50% 40%,#FDF9EE 0%,#F8F2E1 40%,#F0E9D1 70%,#E5DBB9 100%)'
        baslik, ad, bes, nokta, golge = '#0F2A22', '#977B39', 'rgba(15,42,34,.66)', '#977B39', '80,50,10'
    p = lambda v: f'{v*r:.2f}px'
    return f'''<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=block" rel="stylesheet">
<style>*{{margin:0;box-sizing:border-box}}html,body{{height:100%;overflow:hidden}}
body{{background:{zemin};position:relative;text-align:center}}
div{{position:absolute;left:0;right:0;transform:translateY(-50%);white-space:nowrap}}
.ik{{top:44%;left:50%;right:auto;transform:translate(-50%,-50%);width:{p(184)};height:{p(184)};border-radius:22.5%;overflow:hidden}}
.gl{{top:calc(44% + {p(62)});left:50%;right:auto;transform:translate(-50%,-50%);width:{p(270)};height:{p(190)};background:radial-gradient(closest-side,rgba({golge},.42),rgba({golge},.26) 45%,rgba({golge},.08) 75%,transparent)}}
.ik svg{{display:block;width:100%;height:100%}}
h1{{position:absolute;top:66.4%;left:0;right:0;transform:translateY(-50%);font:700 {p(38)}/1.4 Amiri,serif;color:{baslik}}}
.by{{top:73.7%;font:600 {p(15)}/1.4 -apple-system,'Helvetica Neue',Helvetica,sans-serif;letter-spacing:.02em;color:{ad}}}
.bs{{top:90.6%;font:400 {p(25)}/1.6 Amiri,serif;color:{bes}}}
.nk{{top:96.4%;display:flex;justify-content:center;gap:{p(6.5)}}}
.nk i{{width:{p(5)};height:{p(5)};border-radius:50%;background:{nokta};opacity:.35}}.nk i:nth-child(2){{opacity:.65}}.nk i:nth-child(3){{opacity:1}}</style>
<div class="gl"></div><div class="ik">{IKON}</div><h1>Günlük Dualarım</h1><div class="by">Cankat Karul</div>
<div class="bs" dir="rtl" lang="ar">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div><div class="nk"><i></i><i></i><i></i></div>'''

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for boy, ad in [(180,'icon-180.png'),(192,'icon-192.png'),(512,'icon-512.png'),(512,'icon-maskable-512.png')]:
        s = b.new_page(viewport={'width':boy,'height':boy})
        s.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{boy}px;height:{boy}px}}</style>{IKON}')
        s.screenshot(path=str(A / ad)); s.close()
    for w, h, k in BOYUT:
        for gece in (True, False):
            s = b.new_page(viewport={'width':w,'height':h}, device_scale_factor=k)
            s.set_content(acilis(w, gece), wait_until='networkidle')
            s.evaluate('document.fonts.ready')
            assert s.evaluate("document.fonts.check('700 38px Amiri')")
            s.screenshot(path=str(A / 'splash' / f"{'' if gece else 'light-'}{w*k}x{h*k}.jpg"), type='jpeg', quality=88); s.close()
    b.close()
print('tamam')
