#!/usr/bin/env python3
"""LUX DUO — génère docs/index.html (page d'accueil) à partir de template.html et des textes."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H))
sys.path.insert(0, H)
from texts_lux import T
G = json.load(open(os.path.join(H, 'common_grafcet.json'), encoding='utf-8'))
COMMON = ['n_feat','n_dl','kicker','b_online','dl','s_h','d_h','d_sub','g_win','w_setup','w_portable','w_zip','g_mac','m_arm','m_arm_zip','m_intel','m_intel_zip',
 'g_lin','l_app','l_deb','l_tgz','g_web','d_online','r_h','r_p','r_deb','r_app','unsigned','o_h','o_sub','photo','sol_btn','sol_p','p_btn','k_h','k_btn','k_mail',
 'k_git','k_bug','d_notice','n_notice','b_notice','foot','more','loc','d1','dn','dlFor','pick','mob','ok','allv','soon','cached','counter_title']
fix = lambda v: json.loads(json.dumps(v, ensure_ascii=False).replace('GRAFCET-DUO', 'LUX-DUO').replace('GRAFCET DUO', 'LUX DUO'))
D = {}
for l in ['fr','en','es','pt','de','it','el','zh','ru','uk','ar','sq']:
    d = {k: fix(G[l][k]) for k in COMMON if k in G[l]}
    d.update(T[l]); D[l] = d
miss = {l: [k for k in D['fr'] if k not in D[l]] for l in D}
assert not any(miss.values()), miss
I = {
 'win': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5.5 10 4.5v7H3zM11 4.3 21 3v8.5H11zM3 12.5h7v7l-7-1zM11 12.5h10V21l-10-1.4z"/></svg>',
 'mac': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.5 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9s-1.8-.9-3-.8C7 7.3 5.6 8.2 4.8 9.6c-1.6 2.8-.4 6.9 1.2 9.1.8 1.1 1.7 2.3 2.8 2.3 1.1 0 1.6-.7 2.9-.7s1.7.7 2.9.7c1.2 0 2-1.1 2.7-2.2.9-1.2 1.2-2.4 1.2-2.5 0 0-2.4-.9-2.4-3.7zM14.3 5.6c.6-.8 1.1-1.8 1-2.9-.9 0-2 .6-2.7 1.4-.6.7-1.1 1.8-1 2.8 1 .1 2-.5 2.7-1.3z"/></svg>',
 'lin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3c-2 0-3 2-3 4.5 0 2-1.5 3-2.5 5S4 17 5.5 18.5 9 20 12 20s5 0 6.5-1.5S19 14.5 17.5 12.5 15 9.5 15 7.5C15 5 14 3 12 3z"/><circle cx="10.5" cy="7.5" r=".8" fill="currentColor"/><circle cx="13.5" cy="7.5" r=".8" fill="currentColor"/></svg>',
 'web': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/></svg>',
 'pi': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="4" y="6" width="16" height="12" rx="2"/><path d="M8 6V4M12 6V4M16 6V4M8 20v-2M12 20v-2M16 20v-2"/><circle cx="12" cy="12" r="2.5"/></svg>',
 'play': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>',
 'book': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M8 7h6M8 11h6"/></svg>'}
def card(os_, asset, key, ic):
    return ('<a class="dlc" data-os="%s" data-asset="%s" href="https://github.com/Deltapassion/LUX-DUO/releases/latest/download/%s"><span class="oi">%s</span>'
            '<span class="t"><strong><span data-i="%s">%s</span></strong><em>%s</em></span></a>') % (os_, asset, asset, I[ic], key, (D['fr'][key] if '.' not in key else D['fr'][key.split('.')[0]][int(key.split('.')[1])]), asset)
def grp(key, ic, cards):
    return '<div class="grp rv"><h3><span class="oi">%s</span><span data-i="%s">%s</span></h3>%s</div>' % (I[ic], key, D['fr'][key], ''.join(cards))
grid = ''.join([
 grp('g_win','win',[card('win','LUX-DUO-Windows-Setup.exe','w_setup','win'),card('win-exe','LUX-DUO-Windows-portable.exe','w_portable','win'),card('win-zip','LUX-DUO-Windows-x64.zip','w_zip','win')]),
 grp('g_mac','mac',[card('mac-arm','LUX-DUO-macOS-arm64.dmg','m_arm','mac'),card('mac-arm-zip','LUX-DUO-macOS-arm64.zip','m_arm_zip','mac'),card('mac-intel','LUX-DUO-macOS-x64.dmg','m_intel','mac'),card('mac-intel-zip','LUX-DUO-macOS-x64.zip','m_intel_zip','mac')]),
 grp('g_lin','lin',[card('appimage','LUX-DUO-Linux-x64.AppImage','l_app','lin'),card('deb','LUX-DUO-Linux-x64.deb','l_deb','lin'),card('targz','LUX-DUO-Linux-x64.tar.gz','l_tgz','lin')]),
 grp('g_web','web',[card('web-zip','LUX-DUO.zip','d_zip.0','web'),card('web-html','LUX-DUO.html','d_html.0','web'),
   '<a class="dlc plain" href="app/LUX-DUO.html"><span class="oi">%s</span><span class="t"><strong><span data-i="d_online.0">%s</span></strong><em><span data-i="d_online.1">%s</span></em></span></a>' % (I['play'], D['fr']['d_online'][0], D['fr']['d_online'][1]),
   '<a class="dlc plain" id="dlNotice" href="notice/index.html"><span class="oi">%s</span><span class="t"><strong><span data-i="d_notice.0">%s</span></strong><em><span data-i="d_notice.1">%s</span></em></span></a>' % (I['book'], D['fr']['d_notice'][0], D['fr']['d_notice'][1])])])
rpi = card('rpi-deb','LUX-DUO-Linux-arm64.deb','r_deb','pi') + card('rpi-app','LUX-DUO-Linux-arm64.AppImage','r_app','pi') + card('rpi-tgz','LUX-DUO-Linux-arm64.tar.gz','l_tgz','pi')
html = open(os.path.join(H, 'template.html'), encoding='utf-8').read()
for k, v in {'/*__DLGRID__*/': grid, '/*__RPI__*/': rpi, '/*__ICON_PI__*/': I['pi'], '/*__D__*/': json.dumps(D, ensure_ascii=False)}.items():
    assert k in html, k; html = html.replace(k, v)
open(os.path.join(ROOT, 'docs', 'index.html'), 'w', encoding='utf-8').write(html)
print('docs/index.html', round(len(html.encode()) / 1024), 'Ko')
