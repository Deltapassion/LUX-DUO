<p align="center"><img src="docs/icon.png" width="128" alt="LUX DUO"></p>

# LUX DUO

**Calcul et implantation d'éclairage intérieur — logiciel libre, dans l'esprit de DIALux Light.**
*Indoor lighting calculation and layout — free software, in the spirit of DIALux Light.*

🌐 Site : **https://deltapassion.github.io/LUX-DUO/** · 📖 [Notice en 12 langues](https://deltapassion.github.io/LUX-DUO/notice/) · ▶ [Version en ligne](https://deltapassion.github.io/LUX-DUO/app/LUX-DUO.html)

![LUX DUO](docs/img/01-ecran-fr.jpg)

## Ce que fait LUX DUO

- calcule le **nombre de luminaires** pour l'éclairement visé (calcul point par point et méthode du facteur d'utilisation K, J, d, F, N) ;
- implante les luminaires (automatique, grille manuelle ou libre, trame de faux plafond) et vérifie l'**interdistance maximale** ;
- produit le **plan coté pour l'atelier** (cotes en chaîne et cumulées, bords des luminaires) et les **courbes isolux** ;
- intègre un **catalogue Philips et LEDVANCE** sans Internet et lit les fichiers **LDT, IES et GLDF** de tous les fabricants ;
- crée un **dossier client PDF** : page de garde avec logo, calcul détaillé, plans, nomenclature chiffrée, notice de pose, fiche luminaire ;
- exporte en **DXF**, SVG, CSV et HTML ; interface en **12 langues**, 7 thèmes, bulles d'aide, correcteur orthographique.

## Vidéos de présentation · Presentation videos

- 🇫🇷 [Présentation en français (YouTube)](https://youtu.be/qN-FYihgXnk)
- 🇬🇧 [Presentation in English (YouTube)](https://youtu.be/qLAAUhhFQJk)

## Télécharger

Les versions Windows, Mac (Apple Silicon et Intel), Linux et Raspberry Pi sont dans les
[Releases](https://github.com/Deltapassion/LUX-DUO/releases/latest). Le fichier unique `LUX-DUO.html`
fonctionne aussi sans installation, même hors ligne.

Les exécutables ne sont pas signés : sous Windows, « Informations complémentaires » → « Exécuter quand même » ;
sur Mac, clic droit → Ouvrir.

## Contenu du dépôt

| Dossier / fichier | Rôle |
|---|---|
| `LUX-DUO.html` | le logiciel autonome (fichier unique) |
| `src/` | sources : `index.html`, traductions `i18n.js`, polices PDF, bibliothèques jsPDF / svg2pdf / JSZip, `build.py` |
| `docs/` | site GitHub Pages : page d'accueil, notice HTML et PDF en 12 langues, version en ligne (`docs/app/`) |
| `desktop/` | application de bureau Electron |
| `.github/workflows/` | compilation automatique des versions de bureau et publication de la Release |
| `packaging/` | générateurs du site et de la notice, script de préparation CI |
| `SECURITY.md` | signaler une faille, mesures de protection |

Reconstruire le fichier autonome : `python3 src/build.py` (produit `LUX-DUO.html` et `docs/app/LUX-DUO.html`).

## Limites

Pas d'obstacles, de lumière du jour ni d'UGR. Les produits du catalogue intégré utilisent une photométrie type :
importez le fichier LDT officiel pour une étude définitive. Pour un dossier réglementaire, vérifiez l'étude avec
un logiciel certifié (DIALux evo, Relux).

## Auteur et licence

Jacques Branas, en collaboration avec Claude.ai — licence **GNU GPL v3** (voir `LICENSE`).
Bibliothèques incluses : jsPDF 4.2.1 (MIT), svg2pdf.js 2.9.0 (MIT), JSZip (MIT ou GPL v3), polices DejaVu (licence libre Bitstream Vera) et Noto Sans CJK (SIL OFL 1.1).

Du même auteur : [GRAFCET DUO](https://deltapassion.github.io/GRAFCET-DUO/) · [PDF DUO](https://deltapassion.github.io/PDF-DUO/) · [SOLAR DUO](https://deltapassion.github.io/Solar-Duo/) · [Platine DUO](https://deltapassion.github.io/Platine-Duo/) — ☕ [ko-fi.com/djlatinjazz](https://ko-fi.com/djlatinjazz)
