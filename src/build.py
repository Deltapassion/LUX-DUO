#!/usr/bin/env python3
"""LUX DUO — assemble le fichier autonome LUX-DUO.html (aucune ressource externe nécessaire).
Usage : python3 src/build.py   (depuis la racine du dépôt)
Produit : LUX-DUO.html et docs/app/LUX-DUO.html (identiques)."""
import base64, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = lambda *p: os.path.join(ROOT, 'src', *p)
html = open(S('index.html'), encoding='utf-8').read()
i18n = open(S('i18n.js'), encoding='utf-8').read()
def safe(js):  # un </script> dans le code fermerait la balise
    return re.sub(r'</(script)', r'<\\/\1', js, flags=re.I)
fonts = {f: base64.b64encode(open(S('fonts', f), 'rb').read()).decode() for f in sorted(os.listdir(S('fonts'))) if f.endswith('.ttf')}
vendor = ''.join('<script>/* %s */\n%s\n</script>\n' % (f, safe(open(S('vendor', f), encoding='utf-8').read()))
                 for f in ('jspdf.umd.min.js', 'svg2pdf.umd.min.js', 'jszip.min.js'))
tag = '<script src="i18n.js"></script>'
assert tag in html, 'balise i18n absente'
html = html.replace(tag, '<script>\n' + safe(i18n) + '\n</script>\n<script>window.LUX_FONTS=' + json.dumps(fonts) + ';</script>\n' + vendor)
html, n = re.subn(r"const LIBS=\{[^}]*\};", "const LIBS={zip:null,pdf:null,svg:null};", html)
assert n == 1, 'LIBS introuvable'
CSP = ("default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline' https://fonts.googleapis.com; "
       "font-src https://fonts.gstatic.com data:; img-src 'self' data: blob:; connect-src 'self' https://api.github.com; "
       "object-src 'none'; base-uri 'none'; form-action 'none'")
html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="' + CSP + '">\n<meta name="referrer" content="no-referrer">', 1)
assert 'Content-Security-Policy' in html, 'CSP non insérée'
ver = re.search(r"const APP_VERSION='([^']+)'", html).group(1)
icon = os.path.join(ROOT, 'docs', 'favicon.png')
if os.path.exists(icon):
    html = html.replace('<title>LUX DUO</title>', '<title>LUX DUO</title>\n<link rel="icon" href="data:image/png;base64,' + base64.b64encode(open(icon, 'rb').read()).decode() + '">', 1)
for out in ('LUX-DUO.html', os.path.join('docs', 'app', 'LUX-DUO.html')):
    p = os.path.join(ROOT, out); os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
    open(p, 'w', encoding='utf-8').write(html)
print('LUX-DUO.html', ver, round(len(html.encode()) / 1e6, 2), 'Mo')
