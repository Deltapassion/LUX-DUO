#!/usr/bin/env python3
"""LUX DUO — génère la notice HTML en 12 langues (docs/notice/*.html) ; option --pdf pour les PDF (Playwright + Chrome)."""
import html, os, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); OUT = os.path.join(ROOT, 'docs', 'notice')
sys.path.insert(0, H)
from textes_fr_en import N as A
from textes_es_pt_it_de import N as B
from textes_el_ru_uk import N as C
from textes_zh_ar_sq import N as D
VERSION = '1.0.0'
LANGS = [('fr','Français'),('en','English'),('es','Español'),('pt','Português'),('de','Deutsch'),('it','Italiano'),('el','Ελληνικά'),('zh','中文'),('ru','Русский'),('uk','Українська'),('ar','العربية'),('sq','Shqip')]
TPL = A['fr']['S']  # structure (identifiants, figures)
def norm(l):
    if l in A:
        n = A[l]; S = n['S']
        return dict(n, H=[s['h'] for s in S], P=[s['p'] for s in S],
                    C={s[k]: s[c] for s in S for k, c in (('fig','cap'),('fig2','cap2'),('fig3','cap3')) if k in s},
                    LEG={s['fig']: s['leg'] for s in S if 'leg' in s})
    for M in (B, C, D):
        if l in M: return M[l]
N = {l: norm(l) for l, _ in LANGS}
for l, n in N.items():  # contrôle de cohérence
    assert len(n['H']) == len(TPL) and len(n['P']) == len(TPL), l
    for s, p in zip(TPL, n['P']): assert len(p) == len(s['p']), (l, s['id'])
    for s in TPL:
        for k in ('fig','fig2','fig3'):
            if k in s: assert s[k] in n['C'], (l, s[k])
        if 'leg' in s: assert len(n['LEG'][s['fig']]) == len(s['leg']), (l, s['fig'])
CSS = """
body{font-family:'Noto Sans','DejaVu Sans',Arial,'Noto Sans CJK SC',sans-serif;color:#1d2733;font-size:10.5pt;line-height:1.6;margin:0;background:#f4f6f9}
[lang=zh]{font-family:'Noto Sans CJK SC','Noto Sans',sans-serif}
.top{position:sticky;top:0;z-index:10;background:linear-gradient(90deg,#0d2a4f,#2a1a5e);color:#fff;box-shadow:0 2px 10px rgba(0,0,0,.18)}
.top .in{padding:8px clamp(12px,3vw,32px);display:flex;align-items:center;gap:12px}
.top a.brand{white-space:nowrap;display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:800;font-size:15pt;margin-right:auto}
[dir=rtl] .top a.brand{margin-right:0;margin-left:auto}
.top a.brand img{width:34px;height:34px;border-radius:8px}
.top a.small{color:#d6e3f5;font-size:10pt;text-decoration:none;white-space:nowrap}
.top a.pdf{background:#ffd23f;color:#2a1a5e;border-radius:999px;padding:6px 12px;font-size:10pt;font-weight:700;text-decoration:none;white-space:nowrap}
.top select{font:inherit;font-size:11pt;border-radius:8px;border:0;padding:6px 8px;background:#fff;color:#0d2a4f;font-weight:600;cursor:pointer}
main{max-width:940px;margin:18px auto 30px;background:#fff;border-radius:14px;padding:24px 30px;box-shadow:0 4px 20px rgba(13,42,79,.08)}
.head{display:flex;gap:16px;align-items:center;border-bottom:3px solid #ff3d7f;padding-bottom:12px;margin-bottom:12px}
.head img{width:72px;height:72px;border-radius:16px}
h1{margin:0;font-size:24pt;color:#0d2a4f} .sub{color:#4a5a6a} .ver{font-size:9pt;color:#6b7785}
.intro{background:#fff6dc;border-radius:8px;padding:10px 14px;margin:8px 0}
.toc{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:10pt;background:#f7f9fc;border:1px solid #e2e8f0;border-radius:8px;padding:10px 14px;margin:12px 0}
.toc b{width:100%;color:#0d2a4f} .toc a{color:#7b2ff7;text-decoration:none}
h2{color:#7b2ff7;font-size:14pt;margin:24px 0 6px;border-left:5px solid #ff3d7f;padding-left:8px;break-after:avoid}
[dir=rtl] h2{border-left:0;border-right:5px solid #ff3d7f;padding-left:0;padding-right:8px}
section{scroll-margin-top:64px} p{margin:4px 0 6px}
code{background:#eef3fa;border-radius:3px;padding:0 3px;font-size:9.5pt;direction:ltr;unicode-bidi:isolate}
figure{margin:12px 0 16px;break-inside:avoid}
figure img{width:100%;border:1px solid #c8d3df;border-radius:6px;display:block}
figure.small img{width:auto;max-width:100%;margin:0 auto}
figcaption{font-size:9.5pt;color:#4a5a6a;font-style:italic;margin-top:4px;text-align:center}
ol.leg{list-style:none;padding:0;margin:8px 0 0;columns:2;column-gap:22px;font-size:9.5pt}
ol.leg li{display:flex;gap:8px;align-items:flex-start;margin:0 0 5px;break-inside:avoid}
ol.leg b{flex:none;background:#e53935;color:#fff;border-radius:50%;width:20px;height:20px;line-height:20px;text-align:center;font-size:9pt}
footer{max-width:940px;margin:0 auto 30px;padding:0 16px;font-size:8.5pt;color:#6b7785}
@media (max-width:640px){ol.leg{columns:1} .top a.small{display:none} .top a.brand span{display:none} main{padding:16px;margin:10px 8px} .top a.pdf span{display:none}}
@media print{.top{display:none} body{background:#fff} main{box-shadow:none;margin:0;max-width:none;padding:0;border-radius:0} figure img{max-height:200mm;object-fit:contain} @page{size:A4;margin:14mm}}
"""
e = lambda s: html.escape(s, quote=False)
def img(key, l):
    lng = 'fr' if l == 'fr' else 'en'
    return ('img/%s-%s.jpg' if key.startswith('n') else '../img/%s-%s.jpg') % (key, lng)
def page(l):
    n = N[l]; rtl = l == 'ar'
    opts = ''.join('<option value="%s"%s>%s</option>' % (c, ' selected' if c == l else '', nm) for c, nm in LANGS)
    toc = ''.join('<a href="#%s">%s</a>' % (s['id'], e(h)) for s, h in zip(TPL, n['H']))
    body = []
    for i, s in enumerate(TPL):
        part = ['<section id="%s"><h2>%s</h2>' % (s['id'], e(n['H'][i]))] + ['<p>%s</p>' % p for p in n['P'][i]]
        for k in ('fig', 'fig2', 'fig3'):
            if k in s:
                key = s[k]; small = ' class="small"' if key in ('n6-bulle', 'n5-aide') else ''
                part.append('<figure%s><img src="%s" alt="%s" loading="lazy"><figcaption>%s</figcaption>' % (small, img(key, l), html.escape(n['C'][key]), e(n['C'][key])))
                if k == 'fig' and 'leg' in s:
                    part.append('<ol class="leg">%s</ol>' % ''.join('<li><b>%d</b><span>%s</span></li>' % (j + 1, e(t)) for j, t in enumerate(n['LEG'][key])))
                part.append('</figure>')
        body.append(''.join(part) + '</section>')
    return f'''<!doctype html><html lang="{l}" dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'">
<title>LUX DUO — {e(n['title'])}</title><meta name="description" content="{html.escape(n['sub'])}"><link rel="icon" href="../favicon.png"><style>{CSS}</style></head><body>
<header class="top"><div class="in"><a class="brand" href="../index.html?lang={l}"><img src="../icon.png" alt="">LUX DUO <span style="font-weight:400;font-size:10pt;opacity:.75">{VERSION}</span></a>
<a class="small" href="../index.html?lang={l}">{e(n['back'])}</a><a class="small" href="../app/LUX-DUO.html?lang={l}">▶ LUX DUO</a>
<a class="pdf" href="notice-{l}.pdf" download>⬇ <span>{e(n['pdf'])}</span></a>
<select id="lang" aria-label="Langue">{opts}</select></div></header>
<main><article><div class="head"><img src="../icon.png" alt=""><div><h1>{e(n['title'])}</h1><div class="sub">{e(n['sub'])}</div><div class="ver">LUX DUO — {e(n['ver'])} {VERSION}</div></div></div>
<p class="intro">{e(n['intro'])}</p><nav class="toc"><b>{e(n['toc'])}</b>{toc}</nav>
{''.join(body)}</article></main><footer>{e(n['foot'])} · <a href="https://deltapassion.github.io/LUX-DUO/">deltapassion.github.io/LUX-DUO</a></footer>
<script>document.getElementById('lang').addEventListener('change',function(){{try{{localStorage.setItem('luxduo.site.lang',this.value)}}catch(e){{}}location.href=this.value+'.html'+location.hash}});</script>
</body></html>'''
os.makedirs(OUT, exist_ok=True)
for l, _ in LANGS:
    open(os.path.join(OUT, l + '.html'), 'w', encoding='utf-8').write(page(l))
links = ''.join('<li><a href="%s.html">%s</a></li>' % (c, nm) for c, nm in LANGS)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write('''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LUX DUO — Notice</title><link rel="icon" href="../favicon.png">
<script>(function(){var L=%s,l=new URLSearchParams(location.search).get('lang');
if(L.indexOf(l)<0){try{l=localStorage.getItem('luxduo.site.lang')}catch(e){}}
if(L.indexOf(l)<0){var n=navigator.languages||[navigator.language||'fr'];l='fr';for(var i=0;i<n.length;i++){var c=String(n[i]).slice(0,2).toLowerCase();if(L.indexOf(c)>=0){l=c;break}}}
location.replace(l+'.html'+location.hash)})();</script>
<style>body{font-family:system-ui,sans-serif;max-width:600px;margin:40px auto;padding:0 16px} li{margin:6px 0}</style></head>
<body><h1>LUX DUO — Notice</h1><ul>%s</ul></body></html>''' % (str([c for c, _ in LANGS]).replace("'", '"'), links))
print('notice HTML : 12 langues')
if '--pdf' in sys.argv:
    import asyncio, http.server, threading, functools
    from playwright.async_api import async_playwright
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=os.path.join(ROOT, 'docs')))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); port = srv.server_address[1]
    async def pdfs():
        async with async_playwright() as p:
            exe = os.environ.get('CHROME', '/usr/bin/google-chrome')
            b = await p.chromium.launch(executable_path=exe if os.path.exists(exe) else None, args=['--no-sandbox'])
            pg = await b.new_page()
            for l, _ in LANGS:
                await pg.goto('http://127.0.0.1:%d/notice/%s.html' % (port, l)); await pg.wait_for_load_state('networkidle')
                await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(600)
                await pg.pdf(path=os.path.join(OUT, 'notice-%s.pdf' % l), format='A4', print_background=True, display_header_footer=True,
                             header_template='<span></span>', footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#888">LUX DUO — <span class="pageNumber"></span> / <span class="totalPages"></span></div>',
                             margin={'top': '14mm', 'bottom': '16mm', 'left': '14mm', 'right': '14mm'})
                print('PDF', l)
            await b.close()
    asyncio.run(pdfs()); srv.shutdown()
