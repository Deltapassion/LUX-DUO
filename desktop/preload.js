// LUX DUO — pont minimal entre la page et la version de bureau
const { contextBridge, ipcRenderer } = require('electron');
const info = ipcRenderer.sendSync('lux-info');
contextBridge.exposeInMainWorld('luxDesktop', { version: info.version, platform: info.platform, arch: info.arch });
