# Rapport du DG : audit, Vigie et démo pour concessions (19/12/2026)

Rapport unique de la mission « Organisation et optimisation du Gorosei ». Les détails sont dans les fichiers numérotés de ce dossier. Rien n'a été installé, généré, envoyé, publié ni acheté. Tout ce qui concerne le serveur Debian est « Non vérifié (serveur) » : l'équipe de la session cloud n'y a pas accès.

## 1. Audit (détail : 01-audit-organisation.md)

- 267 agents : confirmé (267 fichiers dans `.claude/agents`). 531 dossiers de skills, plus les 11 skills Founder.
- Registre : vos chiffres sont exacts jusqu'à G-155. Avec les 7 lignes du 18/12, il compte 162 lignes : 115 installés ou adoptés, 31 en attente ou à évaluer, 16 rejetés, 27 installés non connectés, 48 équivalents écrits par nous, 19 doublons non tranchés.
- Sur les 115 installés, 40 marchent sans condition. Finance et Opérations n'ont aucun outil utilisable sans connexion. Le Studio 3D n'a aucune source de réalisme branchée (Higgsfield recommandé, Blender en attente).
- Vérifié dans le dépôt : 29 tests OK ; contrôle d'environnement « identique » ; la porte Harvey bloque une balise non remplacée ; `harvey.yaml` interdit tout envoi ; aucun serveur MCP déclaré.

## 2. Organigramme actualisé

```mermaid
flowchart TD
    F["Fondateur<br/>décide, envoie et publie lui-même"]
    DG["DG<br/>267 agents, 531 skills<br/>registre 162 lignes"]
    F --> DG
    DG --> P["Prospection<br/>inst 2"]
    DG --> C["Commercial<br/>inst 8, att 1, rej 2"]
    C --> H["Harvey<br/>brouillons seulement"]
    DG --> S["Studio 3D<br/>inst 17, att 11, rej 3"]
    DG --> M["Marketing et contenu<br/>inst 43, att 7, rej 3"]
    DG --> FI["Finance<br/>inst 1"]
    DG --> O["Opérations<br/>inst 9"]
    DG --> OE["L'Oeil<br/>inst 4, att 1, rej 1"]
    DG --> A["Arsenal<br/>inst 31, att 11, rej 7"]
```

## 3. Le workflow de chaque mission

1. Réception : objectif reformulé, résultat attendu, contraintes.
2. Planification : tâches, départements, responsables (lecture de `gorosei/organisation.md` avant toute répartition).
3. Exécution : seulement les agents utiles, outils déjà installés d'abord, exécution séquentielle sur le serveur.
4. Contrôle qualité : sources, contradictions, règles ; renvoi des livrables insuffisants.
5. Restitution : un seul rapport, livrables, blocages, prochaine action.
6. Mémoire : un dossier `gorosei/missions/<date>-<nom>/` avec un `ETAT.md` (statut, responsable, prochaine étape, blocage), plus la passation et le registre. Décisions gardées avec votre accord.

## 4. Plan Vigie (détail : 02-plan-vigie.md)

- 12 rubriques avec leur source exacte sur le serveur et l'affichage « Non vérifié » quand ce n'est pas mesurable.
- Quatre états séparés : processus claude, service systemd, Remote Control (non mesurable de façon sûre en local), agents déclarés dans les `ETAT.md`.
- Git en lignes séparées : branche, branche de suivi absente, en avance, en retard, sans jamais lancer `git fetch`.
- Format `ETAT.md` créé et utilisé pour la première fois dans ce dossier.
- Prérequis : relecture de `MonCloud247.py` sur le serveur (en cours), car la Vigie de votre kit n'a pas été lue par l'équipe.

## 5. Démo pour concessions (dossier de préproduction)

- Studio 3D (10-studio-3d.md) : 3 plans de 5 s, une image de référence puis un prompt Higgsfield par plan (anglais prêt à coller, traduction française). Véhicule générique sans logo ni plaque. Réglages de l'application « à vérifier ».
- Marketing (20-marketing.md) : 3 accroches, recommandée « Votre site vend-il vraiment vos voitures ? » ; scénario seconde par seconde ; textes à l'écran ; appel à l'action « Maquette de votre page d'accueil : offerte. » ; légende en brouillon qui signale l'image générée par IA.
- Harvey (30-harvey-commercial.md) : proposition d'une page, argumentaire avec 5 objections, modèle de J0 de 62 mots qui passe la porte (`OK []`). Brouillon : rien n'a été envoyé.
- Finance et Opérations (40-finance-operations.md) : démo d'environ 4 h de votre temps, 0 € si Higgsfield est déjà payé ; 13 hypothèses numérotées ; production en 12 étapes.

## 6. Vos 6 choix avant de générer quoi que ce soit

1. Le découpage des 3 plans : celui du Studio (arrivée en orbite, jante et peinture, intérieur cuir) ou celui du Marketing (phare puis recul, plateau tournant, face). Un seul, pour ne pas payer deux fois les crédits.
2. Le prix annoncé à une concession : « à partir de 500 € » (Harvey) ou une page d'accueil autour de 1 500 à 3 000 € (la Finance juge que 500 € ne couvre pas une page d'accueil).
3. Le délai annoncé : 14 jours (Harvey) ou 2 à 3 semaines (Finance). La garantie « livré ou remboursé » n'a jamais été validée.
4. Les photos d'un prospect : seulement celles qu'il nous envoie, ou aussi celles de son site avec son accord.
5. Le mot « 3D » : une vidéo Higgsfield n'est pas de la 3D interactive. Proposition de formule commune : « sites animés et réalistes ».
6. Le J0 de Harvey : garder la phrase qui présente le service, ou la réduire à « Nous sommes l'équipe de Maison Vitura ».

## 7. Ce qui reste non vérifié

Tout le serveur (kit MonCloud247, Vigie du kit, services, Tailscale, quotas, mémoire SQLite), les réglages et le prix de Higgsfield, la qualité réelle des rendus, et le connecteur Gmail (non appelé pendant l'audit).

## Prochaine action

Vous tranchez les 6 choix ci-dessus (un mot par choix suffit), et le Claude du serveur rend son verdict sur le kit. Ensuite : premier plan généré dans Higgsfield.
