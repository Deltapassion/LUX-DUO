# Sécurité — LUX DUO

## Signaler une faille

Merci de ne pas publier la faille dans une issue publique. Écrivez à **deltapassion@gmx.com**
(objet : « LUX DUO sécurité ») ou utilisez l'onglet *Security → Report a vulnerability* du dépôt.
Une réponse est donnée sous 7 jours ; la correction est publiée dans une nouvelle Release.

## Ce que fait LUX DUO pour se protéger

- Fichier autonome sans serveur : aucun compte, aucune donnée envoyée, sauf la vérification
  des nouvelles éditions (API GitHub) et, dans Claude uniquement, le texte confié au traducteur.
- Politique de sécurité du contenu (CSP) : le logiciel ne peut contacter que l'API GitHub.
- Projets `.json`, packs catalogue et fichiers LDT / IES / GLDF contrôlés à l'ouverture :
  types, bornes, taille (25 Mo au plus), archives GLDF limitées ; tout texte affiché est échappé.
- Version de bureau Electron : isolation du contexte, bac à sable, pas de Node.js dans la page,
  navigation et nouvelles fenêtres bloquées (liens ouverts dans le navigateur), aucune autorisation
  matérielle (caméra, micro, position).
- Compilation sur GitHub Actions avec dépendances verrouillées (`package-lock.json`), droits en
  lecture seule sauf pour la publication, empreintes `SHA256SUMS.txt` jointes à chaque Release.

## Reporting a vulnerability (English)

Please do not open a public issue. E-mail deltapassion@gmx.com or use *Security → Report a vulnerability*.
