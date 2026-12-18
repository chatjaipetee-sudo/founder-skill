# Source de la copie

- Skill : colab-operator (texte officiel de Google, copié tel quel, avec un bloc de garde-fous ajouté en tête).
- Dépôt : https://github.com/googlecolab/google-colab-cli, dossier skills/colab-operator
- Commit : 8ba63ff1702dc15a7ac47bf68d187ca826f1d9b7 (15/12/2026), clone superficiel en lecture seule
- Licence : Apache-2.0 (LICENSE du dépôt lu et copié ici). Pas de fichier NOTICE dans le dépôt.
- Date : 2026-12-18
- Statut Gorosei : installé (non connecté). L'outil `colab` (paquet google-colab-cli) n'est pas installé. Aucun compte, aucune clé, aucune session. Rien n'a été exécuté.
- Origine : consigne du fondateur du 18/12/2026 (« on se concentre sur Google Colab ») et recherche du même jour (`gorosei/fiches/2026-12-18-google-colab.md`).

## Ce que nous avons changé (mention demandée par la licence Apache-2.0)

- En-tête : ajout de la ligne `disable-model-invocation: true`. Le skill ne se lance qu'à la commande.
- Après l'en-tête : ajout du bloc « Garde-fous Maison Vitura ».
- Le reste du fichier SKILL.md est identique à l'original, octet pour octet.

## Fichiers non copiés

Tout le reste du dépôt : le code de l'outil (`src/`), `mcp_config.json`, `.githooks/`, `.antigravity-plugin/`, `AGENTS.md`, les exemples, les tests et la documentation.

## Contrôle de sécurité

Méthode du skill `skill-inspector`, en lecture manuelle. Le scanner SkillSpector n'est pas installé : la confiance est donc plus faible qu'avec lui. Verdict : CAUTION.

- Un seul fichier d'instructions. Pas de script, pas de hook, pas de serveur MCP, pas de réglage. Aucun caractère invisible.
- Capacités décrites, toutes sensibles une fois l'outil connecté : créer une machine facturée en unités sur le compte Google de l'utilisateur, y lancer du code et des commandes, envoyer et reprendre des fichiers, monter Google Drive.
- La connexion demande un passage par le navigateur ou par `gcloud`, donc une personne. Le texte dit lui-même que `colab auth` et `colab drivemount` ne se lancent pas par un agent.
- Le texte propose d'installer l'outil par `uv tool install google-colab-cli` ou `pip install google-colab-cli` : non fait, accord requis.

## Coûts

- Skill et outil : gratuits (Apache-2.0).
- Colab : une session consomme les unités de calcul du compte. Prix lus aux États-Unis le 18/12/2026 : 9,99 $ les 100 unités, Pro 9,99 $ par mois, Pro+ 49,99 $ par mois. Prix en euros pour la France : non lus.
