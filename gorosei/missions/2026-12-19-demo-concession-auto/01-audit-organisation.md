# Audit de l'organisation du Gorosei (19/12/2026)

Audit en lecture seule. Rien n'a été modifié dans le dépôt, sauf ce fichier.
Rien n'a été envoyé, publié, connecté ni acheté.

Sources de l'audit : `CLAUDE.md`, `gorosei/organisation.md`,
`gorosei/registre.md`, `gorosei/PASSATION.md` (sections 0, 4, 7, journal du
18/12), `gorosei/serveur/README.md`, `.claude/settings.json`, et les dossiers
`.claude/agents/` et `.claude/skills/`. Comptes faits par script le 19/12/2026,
branche `claude/founder-skill-installer-gadcwh`, dépôt sans modification en
cours.

## 1. En bref

1. Les 267 agents sont bien là : 267 fichiers dans `.claude/agents/`.
2. Vos chiffres du registre (155 outils ; 112, 28, 15) sont exacts, mais ils
   datent d'avant le 18/12. Le registre a aujourd'hui 162 lignes (G-001 à
   G-162) : 115 installés ou adoptés, 31 en attente ou à évaluer, 16 rejetés.
3. Sur les 115 installés, seuls 40 marchent sans condition. 27 attendent une
   connexion (compte, clé ou serveur) et 48 sont des « équivalents écrits par
   nous » (des fiches et méthodes, pas l'outil d'origine).
4. Les 29 tests du dépôt passent. La porte de contrôle de Harvey fonctionne.
5. Le serveur Debian n'a pas pu être vérifié depuis cette session.

## 2. Vos chiffres comparés au dépôt

| Ce que vous déclarez | Ce que montre le dépôt (19/12) | Écart et explication |
| --- | --- | --- |
| 267 agents | 267 fichiers `.md` dans `.claude/agents/` | Aucun écart. La ligne G-009 du registre parle de 282 agents dans le dépôt d'origine : seuls 267 sont actifs (G-016). |
| Registre de 155 outils | 162 lignes (G-001 à G-162) | +7 lignes ajoutées le 18/12 (G-156 à G-162 : WhatsApp AgentKit, Colab, colab-operator, chaîne 3D, Whisper, modèles ouverts, modèles à éviter). |
| 112 installés | 115 installés ou adoptés (110 « installé » sous une forme ou une autre, 5 « adopté ») | Au 155e outil : exactement 108 + 4 = 112. Ajouts du 18/12 : G-156, G-158 installés, G-160 adopté. |
| 28 en attente ou à évaluer | 31 (24 « à évaluer », 6 « en attente », 1 « recommandé ») | Au 155e outil : exactement 28. Ajouts du 18/12 : G-157, G-159, G-161. |
| 15 rejetés | 16 | Au 155e outil : exactement 15. Ajout du 18/12 : G-162 (modèles à éviter). |
| 24 installés en attente de connexion | 26 « installé (non connecté) », plus G-056 Postiz « sans connexion » = 27 | Au 155e outil : exactement 24. Ajouts du 18/12 : G-156 et G-158. G-080 Caveman est en plus « non activé ». |
| 49 ressources textuelles | 49 lignes avec « équivalent écrit par nous » (48, plus G-056 qui est aussi sans connexion) | Aucun écart. |
| 19 doublons | 19 lignes signalées « doublon » (G-037, 038, 039, 040, 043, 053, 065, 067, 068, 071, 073, 075, 076, 077, 078, 082, 085, 087, 093) | Aucun écart. Tous sont listés dans `gorosei/organisation.md`. Aucun n'est encore arbitré. |
| (non déclaré) | 531 dossiers dans `.claude/skills/`, chacun avec un `SKILL.md` | Une ligne du registre peut couvrir beaucoup de skills (exemple : G-019, 27 skills ; G-014, 12 skills). Il n'y a donc pas de lien un pour un entre 162 et 531. Les 11 skills Founder sont à part, dans `skills/`. |

Conclusion : vos chiffres sont justes à la date du 17/12. Pour le 19/12, il
faut les remplacer par ceux de la colonne du milieu.

## 3. Les départements

Légende des nombres : « installés » compte aussi les « adoptés », comme
`gorosei/organisation.md`. « Sans condition » veut dire installé sans
mention « non connecté » ni « équivalent écrit par nous ».

### Prospection (installés 2, en attente 0, rejetés 0)

- Responsable : le DG (pas d'agent dédié).
- Appuis : `sales-outbound-strategist` (fichier présent).
- Outils réellement installés : G-022, la chaîne `gorosei-prospection`
  (fichier `.claude/workflows/gorosei-prospection.js` présent ; c'est un
  workflow, pas un dossier de skill). G-113 n'est qu'une fiche, et ce portail
  turc est peu utile à une agence française.
- Ce qui manque : un agent dédié ; une liste de prospects à jour pour la
  nouvelle cible ; la vérification des contacts demande le réseau complet
  (réglé le 17/10 selon la passation, joignable le 19/12 selon le script de
  contrôle).

### Commercial (installés 8, en attente 1, rejetés 2)

- Responsable : Harvey (`.claude/skills/harvey/`, code dans
  `gorosei/harvey/`).
- Appuis : `sales-outbound-strategist`, `sales-offer-lead-gen-strategist`,
  `marketing-email-strategist` (3 fichiers présents).
- Outils réellement installés, sans condition : Harvey (G-024), méthode du
  cold call (G-028, adoptée), Hormozi Skills (G-037), Wondel Skills (G-044).
  Équivalents écrits : Cold Outreach (G-038), Hormozi Audit (G-043), Twenty
  (G-045, skill `twenty-crm`, sans CRM hébergé). Non connecté : WhatsApp
  AgentKit (G-156).
- Vérifié : `harvey.yaml` a l'email et LinkedIn désactivés,
  `max_daily_sends: 0`, `require_approval: true`. La porte `gate.py` laisse
  passer un message propre et bloque une balise `{{prenom}}` non remplacée
  (essai du 19/12).
- Ce qui manque : votre prénom et votre numéro pour la signature (toujours
  attendus selon la passation) ; la décision sur la boîte du 19/10 (G-025, à
  évaluer) ; trois doublons à trancher (G-037, G-038, G-043). La porte ne
  détecte pas les crochets `[Prénom]` : relecture à la main.

### Studio 3D (installés 17, en attente 11, rejetés 3)

- Responsable : `engineering-frontend-developer`, `design-ui-designer`,
  `design-ux-architect`, `design-visual-storyteller`.
- Appuis : `engineering-data-visualization-engineer`,
  `engineering-webassembly-engineer`. Les 6 fichiers sont présents.
- Outils réellement installés, sans condition : démos DRIP et KRONOS (G-007,
  G-008 ; fichiers `gorosei/demos/drip.html` et `kronos.html`, plus
  `corolle.html`), HyperFrames (G-054), UI UX Pro Max (G-089), Taste Skill
  (G-090), Impeccable (G-091), Frontend Design (G-149). Non connectés :
  Playwright MCP (G-052), Context7 (G-088). Les 8 autres sont des fiches de
  sources (musées, NASA, Observable).
- Ce qui manque, et c'est le plus important : la source du réalisme.
  Higgsfield (G-020) est seulement « recommandé » : abonnement et prix non
  confirmés. Blender (G-021) est « en attente ». La chaîne photos vers 3D
  (G-159) et les modèles ouverts (G-161) ne sont pas testés. Pour une démo,
  il faut donc des vidéos Higgsfield faites par vous ou de vraies photos du
  client. Les démos DRIP et KRONOS : partage public non confirmé.

### Marketing et contenu (installés 43, en attente 7, rejetés 3)

- Responsable : `marketing-content-creator`,
  `marketing-social-media-strategist`, `marketing-tiktok-strategist`.
- Appuis : `marketing-short-video-editing-coach`,
  `marketing-instagram-curator`, `marketing-video-optimization-specialist`.
  Les 6 fichiers sont présents.
- Outils réellement installés, sans condition : seulement 2, `seo-expert`
  (G-012) et Marketing Skills (G-065). 10 sont non connectés (OpenSEO,
  ElevenLabs, Meta Ads, Google Ads, Google Analytics, PostHog, Claude SEO,
  Claude Blog, Open SEO de Ryze AI, Postiz). 31 sont des équivalents écrits,
  dont 22 fiches de sites (NASA, bibliothèques, musique, données).
- Ce qui manque : aucune donnée réelle de référencement tant que Search
  Console, Google Analytics ou DataForSEO ne sont pas branchés ; 8 doublons
  à trancher (le plus gros lot).

### Finance (installés 1, en attente 0, rejetés 0)

- Responsable : `finance-financial-analyst`, `finance-fpa-analyst`,
  `specialized-pricing-analyst` (3 fichiers présents).
- Appuis : pack Founder `founder-cfo` et `founder-pricing`, présents dans
  `skills/` mais pas dans `.claude/skills/` : à copier dans
  `~/.claude/skills/` à chaque session pour avoir les commandes. Les tests
  `test_pricing` et `test_unit_economics` passent.
- Outils réellement installés, sans condition : aucun. Stripe (G-042) est
  non connecté.
- Ce qui manque : grille de prix validée par vous (non vérifiée dans cet
  audit) ; compte Stripe au premier client qui paie.

### Opérations (installés 9, en attente 0, rejetés 0)

- Responsable : `project-management-studio-producer`,
  `project-management-project-shepherd` (2 fichiers présents).
- Appuis : n8n, Activepieces, Composio, Shopify.
- Outils réellement installés, sans condition : aucun. 7 non connectés
  (Shopify, n8n MCP, n8n Skill, Activepieces, Resend, Google Workspace,
  Stirling-PDF) et 2 équivalents écrits (Composio, timeanddate).
- Ce qui manque : tout ce département attend des comptes. Resend reste
  interdit d'envoi (règle 1). Google Workspace est un doublon des
  connecteurs Gmail et Drive.

### L'Oeil (installés 4, en attente 1, rejetés 1)

- Responsable : le DG, skill `veille-30-jours` (présent).
- Appuis : fiches dans `gorosei/fiches/`. Pas d'agent dédié.
- Outils réellement installés, sans condition : transcription Whisper
  (G-160, adoptée, essai du 18/12 noté dans la passation ; non refait ici).
  Non connecté : Agent Reach (G-083). Équivalents écrits : Last 30 Days
  (G-084), arxiv.org (G-136).
- Ce qui manque : un agent dédié ; Whisper doit être réinstallé
  (`pip install`) dans chaque nouveau conteneur.

### Arsenal (installés 31, en attente 11, rejetés 7)

- Responsable : le DG, avec un agent d'évaluation de la réserve.
- Appuis : skills officiels installés selon le protocole, `skill-inspector`
  (G-152) avant chaque ajout.
- Outils réellement installés, sans condition : 25 (dont DG, PonyTail,
  Agent Skills d'Addy Osmani, Matt Pocock, Graphify, The Agency, passation et
  réplication, workflow `gorosei-mobilisation`, Superpowers, Archify, Diagram
  Design, Claude Code Setup, SkillSpector). Attention : 5 de ces 25 sont signalés
  doublons (G-039, G-040, G-077, G-078, G-085), G-079 est
  partiel et G-080 Caveman est non activé. Non connectés : Browser Use,
  Claude-Mem, Firecrawl, Exa, colab-operator.
- Ce qui manque : 11 décisions en attente (dont Google Colab G-157 et ECC
  G-145).

## 4. Ce qui fonctionne réellement (vérifié le 19/12 dans le dépôt)

1. `python3 -m unittest discover -s tests` : 29 tests, tous OK.
2. `bash gorosei/outils/verifier-environnement.sh` : « environnement
   identique » (branche, 531 skills, 267 agents, 11 skills Founder, registre
   à 162 entrées, hooks déclarés, tests, porte Harvey, Graphify, réseau
   complet).
3. Porte de contrôle Harvey : un message propre passe, une balise non
   remplacée est bloquée.
4. Harvey ne peut rien envoyer : `harvey.yaml` le dit (email et LinkedIn
   désactivés, 0 envoi par jour, accord requis).
5. Les fichiers de tous les agents cités dans `gorosei/organisation.md`
   existent (20 sur 20).
6. Les skills cités comme installés existent (contrôle par échantillon de plus
   de 50 noms, aucun manquant). Chaque dossier de `.claude/skills/` a son
   `SKILL.md`.
7. Les 3 workflows (`gorosei-prospection`, `gorosei-analyse`,
   `gorosei-mobilisation`) sont présents dans `.claude/workflows/`. Leur
   lancement n'a pas été testé dans cet audit.
8. Hooks déclarés dans `.claude/settings.json` : SessionStart
   (`session-start.sh`) et Stop (`passation-check.sh`). Aucun fichier
   `.mcp.json` : aucun serveur MCP n'est branché par le dépôt.

## 5. Ce qui ne fonctionne pas, ou pas encore

1. 27 outils « installés » ne tournent pas sans connexion (liste en
   section 6).
2. 48 outils « installés » sont des fiches ou méthodes écrites par l'équipe,
   pas les outils d'origine.
3. Les commandes `/founder-*` ne sont pas actives d'office : le pack est dans
   `skills/`, pas dans `.claude/skills/`.
4. Sur le serveur, la passation note un avertissement : les descriptions des
   267 agents dépassent la limite de 15 000 jetons (environ 16 700). Une
   partie des agents peut donc être mal vue par Claude là-bas.
5. La Vigie de l'équipe (`gorosei/serveur/vigie/`) est mise en réserve, avec
   un défaut bloquant connu dans `interface.sh`
   (`gorosei/serveur/RELECTURE-VIGIE.md`). Ne pas l'installer.
6. Aucune source de réalisme 3D n'est branchée : Higgsfield dépend de votre
   téléphone et de votre abonnement.
7. Les 19 doublons ne sont pas arbitrés.
8. `gorosei/organisation.md` est à jour (mêmes nombres que ce recomptage),
   mais vos chiffres de référence ne le sont pas.

## 6. Configurations manquantes

### Dans le dépôt et les sessions cloud (claude.ai/code)

| Élément | Ce qui manque | Qui décide |
| --- | --- | --- |
| Gmail (support.maisonvitura@gmail.com) | Branché le 21/10 selon la passation. Les outils Gmail sont visibles dans cette session, mais `list_drafts` n'a pas été appelé ici | Rien à faire, à revérifier en reprise |
| Google Drive | Connecteur présent, jamais utilisé | Vous |
| Signature Harvey | Prénom et numéro de téléphone | Vous |
| Search Console, Google Analytics, PostHog | Compte Google du site client | Vous et le client |
| OpenSEO, DataForSEO | Clé DataForSEO ou compte openseo.so (payant) | Vous |
| Meta Ads, Google Ads | Comptes publicitaires et budget validés | Vous et le client |
| ElevenLabs | Compte (payant) | Vous |
| Stripe | Compte, au premier client qui paie | Vous |
| Shopify, n8n, Activepieces, Composio | Comptes ou serveur d'hébergement | Vous |
| Firecrawl, Exa | Clés (Exa payante) | Vous |
| Browser Use, Claude-Mem, Agent Reach | Outils non installés, comptes ou clés | Vous |
| Context7, Playwright MCP | Serveur MCP non branché (demande votre accord) | Vous |
| colab-operator, Google Colab | Outil `colab` non installé, compte Google | Vous |
| WhatsApp AgentKit | Accord écrit (exception à la règle 1), clé Anthropic payante, compte Zernio ou Meta, hébergeur | Vous |
| Higgsfield | Abonnement et prix à confirmer sur la facture | Vous |
| Démos DRIP et KRONOS | Partage public non confirmé (menu Share) | Vous |
| Pack Founder | Copie dans `~/.claude/skills/` à chaque session | L'équipe |

### Sur le serveur Debian « cloud »

Non vérifié (serveur). Ce qui suit vient seulement des fichiers du dépôt
(passation section 7, journal du 18/12, `gorosei/serveur/`).

| Élément | État selon le dépôt |
| --- | --- |
| Debian 13, compte « pilote » | Installé par vous (18/12) |
| Claude Code 2.1.353, abonnement Max | Connecté selon le journal du 18/12 |
| `installer.sh` | Lancé jusqu'à « TERMINÉ » selon le journal |
| SSH (Termius sur l'iPhone) | Installé, même Wi-Fi seulement |
| `/remote-control` | Prochaine étape, pas encore faite selon le dépôt |
| Tailscale (`tailscale.sh`) | Script écrit, non testé ; votre compte Tailscale à connecter |
| Kit MonCloud247 (`~/mon-agent-24`) | Copie en cours depuis `/dev/sda3`, relecture à faire sur le serveur |
| Tableau de bord Vigie | Celle de l'équipe en réserve ; ne pas l'installer en plus (même port 8765) |
| Descriptions des agents | Trop longues (environ 16 700 jetons pour 15 000) |

## 7. Organigramme actualisé

Nombres réels au 19/12/2026. « inst » compte les installés et adoptés,
« att » les « à évaluer », « en attente » et « recommandé », « rej » les
rejetés.

```mermaid
flowchart TD
    F["Fondateur<br/>envoie et publie lui-même"]
    DG["DG /dg<br/>267 agents, 531 skills<br/>registre 162 lignes"]
    F --> DG
    DG --> P["Prospection<br/>0 agent dédié<br/>inst 2, att 0, rej 0"]
    DG --> C["Commercial<br/>3 agents<br/>inst 8, att 1, rej 2"]
    C --> H["Harvey<br/>brouillons seulement<br/>porte gate.py"]
    DG --> S["Studio 3D<br/>6 agents<br/>inst 17, att 11, rej 3"]
    DG --> M["Marketing et contenu<br/>6 agents<br/>inst 43, att 7, rej 3"]
    DG --> FI["Finance<br/>3 agents<br/>inst 1, att 0, rej 0"]
    DG --> O["Opérations<br/>2 agents<br/>inst 9, att 0, rej 0"]
    DG --> OE["L'Oeil<br/>0 agent dédié<br/>inst 4, att 1, rej 1"]
    DG --> A["Arsenal<br/>0 agent dédié<br/>inst 31, att 11, rej 7"]
    T["Total registre<br/>115 inst, dont 40 sans condition<br/>27 non connectés, 48 équivalents<br/>31 att, 16 rej, 19 doublons"]
    DG -.-> T
```

## 8. Non vérifié

- Tout ce qui concerne le serveur Debian : Non vérifié (serveur).
- Le connecteur Gmail (`list_drafts` non appelé) et le connecteur Drive.
- Le lancement réel des workflows et de la transcription Whisper.
- Le contenu de chaque skill, au-delà de la présence de son dossier.
- Le partage public des démos et l'abonnement Higgsfield.
- Le chiffre de 282 agents dans le dépôt d'origine (G-009).
