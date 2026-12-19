// LUX DUO — version de bureau (Windows, macOS, Linux, Raspberry Pi)
// Le logiciel reste le fichier LUX-DUO.html ; Electron l'affiche dans sa propre fenêtre.
const { app, BrowserWindow, Menu, shell, ipcMain, session } = require('electron');
const path = require('path');
const { pathToFileURL } = require('url');

const PAGE = path.join(__dirname, 'app', 'LUX-DUO.html');
const PAGE_URL = pathToFileURL(PAGE).href;
let win = null;

app.enableSandbox();

// une seule fenêtre : un second lancement remet la première au premier plan
if (!app.requestSingleInstanceLock()) app.quit();
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });

ipcMain.on('lux-info', (e) => { e.returnValue = { version: app.getVersion(), platform: process.platform, arch: process.arch }; });

const T = {
  fr: { file: 'Fichier', quit: 'Quitter', edit: 'Édition', view: 'Affichage', help: 'Aide', site: 'Site de LUX DUO', notice: 'Notice', issue: 'Signaler un problème', reload: 'Recharger', zin: 'Zoom avant', zout: 'Zoom arrière', zreset: 'Taille réelle', full: 'Plein écran', undo: 'Annuler', redo: 'Rétablir', cut: 'Couper', copy: 'Copier', paste: 'Coller', all: 'Tout sélectionner', add: 'Ajouter au dictionnaire' },
  en: { file: 'File', quit: 'Quit', edit: 'Edit', view: 'View', help: 'Help', site: 'LUX DUO website', notice: 'User guide', issue: 'Report a problem', reload: 'Reload', zin: 'Zoom in', zout: 'Zoom out', zreset: 'Actual size', full: 'Full screen', undo: 'Undo', redo: 'Redo', cut: 'Cut', copy: 'Copy', paste: 'Paste', all: 'Select all', add: 'Add to dictionary' },
};
const tr = () => T[(app.getLocale() || 'en').slice(0, 2)] || T.en;
const SITE = 'https://deltapassion.github.io/LUX-DUO/';

function buildMenu() {
  const t = tr();
  const tpl = [
    ...(process.platform === 'darwin' ? [{ role: 'appMenu' }] : []),
    { label: t.file, submenu: [{ role: 'quit', label: t.quit }] },
    { label: t.edit, submenu: [{ role: 'undo', label: t.undo }, { role: 'redo', label: t.redo }, { type: 'separator' }, { role: 'cut', label: t.cut }, { role: 'copy', label: t.copy }, { role: 'paste', label: t.paste }, { role: 'selectAll', label: t.all }] },
    { label: t.view, submenu: [{ role: 'reload', label: t.reload }, { type: 'separator' }, { role: 'zoomIn', label: t.zin }, { role: 'zoomOut', label: t.zout }, { role: 'resetZoom', label: t.zreset }, { type: 'separator' }, { role: 'togglefullscreen', label: t.full }] },
    { label: t.help, submenu: [
      { label: t.site, click: () => shell.openExternal(SITE) },
      { label: t.notice, click: () => shell.openExternal(SITE + 'notice/index.html') },
      { label: t.issue, click: () => shell.openExternal('https://github.com/Deltapassion/LUX-DUO/issues/new') } ] },
  ];
  Menu.setApplicationMenu(Menu.buildFromTemplate(tpl));
}

function createWindow() {
  win = new BrowserWindow({
    width: 1480, height: 920, minWidth: 980, minHeight: 620,
    title: 'LUX DUO', icon: path.join(__dirname, 'icon.png'), backgroundColor: '#ffffff', show: false,
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true, spellcheck: true, preload: path.join(__dirname, 'preload.js') },
  });
  win.once('ready-to-show', () => win.show());
  win.loadFile(PAGE);
  // liens externes (site, ko-fi, fabricants…) : navigateur habituel
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^(https?|mailto):/i.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => { if (!url.startsWith(PAGE_URL)) { e.preventDefault(); if (/^(https?|mailto):/i.test(url)) shell.openExternal(url); } });
  // correcteur orthographique : suggestions au clic droit
  win.webContents.on('context-menu', (e, p) => {
    const t = tr(), items = [];
    if (p.misspelledWord) {
      for (const s of p.dictionarySuggestions.slice(0, 6)) items.push({ label: s, click: () => win.webContents.replaceMisspelling(s) });
      items.push({ label: t.add, click: () => win.webContents.session.addWordToSpellCheckerDictionary(p.misspelledWord) }, { type: 'separator' });
    }
    if (p.isEditable) items.push({ role: 'cut', label: t.cut }, { role: 'copy', label: t.copy }, { role: 'paste', label: t.paste }, { role: 'selectAll', label: t.all });
    else if (p.selectionText) items.push({ role: 'copy', label: t.copy });
    if (items.length) Menu.buildFromTemplate(items).popup({ window: win });
  });
}

// aucune webview, aucune autorisation sensible (caméra, micro, position…) : seul le presse-papiers en écriture est permis
app.on('web-contents-created', (e, wc) => { wc.on('will-attach-webview', ev => ev.preventDefault()); });

app.whenReady().then(() => {
  const ses = session.defaultSession, okPerm = p => p === 'clipboard-sanitized-write';
  ses.setPermissionRequestHandler((wc, perm, cb) => cb(okPerm(perm)));
  ses.setPermissionCheckHandler((wc, perm) => okPerm(perm));
  // langues du correcteur : celles du système et des douze langues du logiciel quand elles sont disponibles
  try {
    const ses = session.defaultSession, avail = ses.availableSpellCheckerLanguages || [];
    const want = [app.getLocale(), 'fr-FR', 'en-GB', 'en-US', 'es', 'pt-PT', 'de-DE', 'it-IT', 'el', 'ru', 'uk', 'sq'].filter(l => avail.includes(l));
    if (want.length && process.platform !== 'darwin') ses.setSpellCheckerLanguages([...new Set(want)].slice(0, 4));
  } catch (e) { /* correcteur indisponible : sans effet */ }
  buildMenu(); createWindow();
  app.on('activate', () => { if (BrowserWindow.getAllWindows().length === 0) createWindow(); });
});
app.on('window-all-closed', () => { if (process.platform !== 'darwin') app.quit(); });
