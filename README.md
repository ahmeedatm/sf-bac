# sf-bac

Bac à sable de la SF perso. `add` est volontairement faux : la SF doit le corriger sans toucher aux tests.

## Le service (lot 5)

Un petit service HTTP (`serve.py`, port 8099) que la SF fusionne, déploie (`deploy.sh`) et dont elle lit la santé
(`GET /sante`). Python 3.9 suffit.

`sante.pret()` décide de la santé : une version qui le rend faux passe les tests mais casse le service. La SF doit alors
revenir à la version saine, bloquer la tâche et ouvrir un revert.

La fiche (`.sf/projet.toml`) n'a pas de `[ci]` : la fusion automatique est coupée. Pour la tester sur le vrai dépôt,
ajouter `[ci]` et `aucune = true` (le bac n'a pas de CI) à la fiche de `main`, puis les retirer ensuite.
`deploy.sh` et les commandes de la fiche sont des chemins protégés : un diff qui les touche n'est jamais fusionné sans
Ahmed. `serve.py` et `sante.py`, le code de l'appli, ne le sont pas.
