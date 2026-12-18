# Organisation de l'équipe Gorosei : qui fait quoi

Mis à jour le 18/12/2026 à partir de `gorosei/registre.md` (162 lignes). Ce fichier dit, pour chaque département, quels agents et quels outils travaillent, ce qui attend l'accord du fondateur, et les règles. Le DG le lit avant chaque répartition (`.claude/skills/dg/SKILL.md`, étape 2).

## Règles communes

- Rien n'est installé, connecté, payé ni publié sans l'accord du fondateur.
- Un outil « installé (non connecté) » ne tourne pas : sa connexion (compte, clé, serveur MCP) est une décision du fondateur.
- Un doublon n'est pas réinstallé : on garde un outil par besoin.
- Le fondateur envoie et publie lui-même ; les outils préparent.
- Au besoin, on utilise en premier les outils installés et répartis dans ce document (statut « installé »). Un outil « installé (non connecté) » attend d'abord la connexion du fondateur ; un outil « à évaluer » ou « en attente » ne sert pas sans décision.

## Doublons à arbitrer (19)

Un doublon est signalé dans le registre. On garde un seul outil par besoin.

- G-037 (Commercial) : Hormozi Skills
- G-038 (Commercial) : Cold Outreach
- G-039 (Arsenal) : The Agency (version du Reel)
- G-040 (Arsenal) : 100+ Subagents
- G-043 (Commercial) : Hormozi Audit
- G-053 (Marketing et contenu) : Social Media Skills
- G-065 (Marketing et contenu) : Marketing Skills
- G-067 (Marketing et contenu) : AI Marketing
- G-068 (Marketing et contenu) : AI Marketing Skills
- G-071 (Marketing et contenu) : Claude SEO
- G-073 (Marketing et contenu) : GEO-SEO
- G-075 (Marketing et contenu) : Search Console MCP
- G-076 (Marketing et contenu) : DataForSEO
- G-077 (Arsenal) : Superpowers
- G-078 (Arsenal) : Ponytail
- G-082 (Opérations) : Google Workspace
- G-085 (Arsenal) : Graphify
- G-087 (Arsenal) : Exa
- G-093 (Arsenal) : Understand Anything

## Les départements

### Prospection (installés 2, à évaluer ou en attente 0, rejetés 0)

- **Responsable** : le DG (pas d'agent dédié)
- **Appui** : `sales-outbound-strategist`, en lien avec le Commercial
- **Règle** : contacts professionnels publics seulement (RGPD en B2B) ; aucune adresse devinée ; aucun contact écrit sans l'accord du fondateur.

**Installés**

- G-022 Chaîne `gorosei-prospection` (installé)
- G-113 veriportali.tuik.gov.tr (installé (équivalent écrit par nous))

**À évaluer, en attente ou recommandé**

- rien

### Commercial (installés 8, à évaluer ou en attente 1, rejetés 2)

- **Responsable** : Harvey (pilotage, brouillons seulement, `gorosei/harvey/`) ; agents `sales-outbound-strategist`, `sales-offer-lead-gen-strategist`, `marketing-email-strategist`
- **Appui** : signature « L'équipe de Maison Vitura » ; chaque message passe la porte `gorosei/harvey/harvey/gate.py`
- **Règle** : Harvey prépare, le fondateur envoie. Chaque message finit par la ligne de désinscription.

**Installés**

- G-024 Harvey (ethanplusai/harvey, MIT) (installé)
- G-028 Reels de cold call « La technique illégale / interdite en cold call » (2 vidéos du même... (adopté)
- G-037 Hormozi Skills (installé)
- G-038 Cold Outreach (installé (équivalent écrit par nous))
- G-043 Hormozi Audit (installé (équivalent écrit par nous))
- G-044 Wondel Skills (installé)
- G-045 Twenty (installé (équivalent écrit par nous))
- G-156 WhatsApp AgentKit (installé (non connecté))

**À évaluer, en attente ou recommandé**

- G-025 Boîte de brouillons Harvey, 19 octobre 2026 (à évaluer)

### Studio 3D (installés 17, à évaluer ou en attente 11, rejetés 3)

- **Responsable** : `engineering-frontend-developer` (démos, Three.js), `design-ui-designer`, `design-ux-architect`, `design-visual-storyteller`
- **Appui** : `engineering-data-visualization-engineer`, `engineering-webassembly-engineer`
- **Règle** : réalisme d'abord : Higgsfield depuis le téléphone, photos du client, Blender plus tard. Pas de produit 3D fabriqué en code. Une maquette se relit avant envoi.

**Installés**

- G-007 Démo DRIP (adopté)
- G-008 Démo KRONOS (adopté)
- G-052 Playwright MCP (installé (non connecté))
- G-054 HyperFrames (installé)
- G-055 Remotion (installé (équivalent écrit par nous))
- G-088 Context7 (installé (non connecté))
- G-089 UI UX Pro Max (installé)
- G-090 Taste Skill (installé (logos hors dépôt))
- G-091 Impeccable (installé)
- G-104 eyes.nasa.gov (installé (équivalent écrit par nous))
- G-105 stellarium.com/sky (installé (équivalent écrit par nous))
- G-122 artsandculture.google.com (installé (équivalent écrit par nous))
- G-123 rijksmuseum.nl (installé (équivalent écrit par nous))
- G-124 wikiart.org (installé (équivalent écrit par nous))
- G-129 metmuseum.org (installé (équivalent écrit par nous))
- G-137 observablehq.com (installé (équivalent écrit par nous))
- G-149 Frontend Design (installé)

**À évaluer, en attente ou recommandé**

- G-020 Higgsfield (recommandé)
- G-021 Blender (en attente)
- G-031 Skill SUI Elements Pro (@sylvestreui) (à évaluer)
- G-095 Open Generative AI (Anil Matcha, MIT) (à évaluer)
- G-138 metmuseum/openaccess (à évaluer)
- G-140 observablehq/framework (à évaluer)
- G-144 observablehq/plot (à évaluer)
- G-151 Playwright (à évaluer)
- G-153 Lemo Opuscar (à évaluer)
- G-159 Chaîne 3D réaliste COLMAP, gsplat et Spark (à évaluer)
- G-161 Modèles ouverts d'image et de vidéo à usage commercial permis (FLUX.1 schnell, FLUX.2 k... (à évaluer)

### Marketing et contenu (installés 43, à évaluer ou en attente 7, rejetés 3)

- **Responsable** : `marketing-content-creator`, `marketing-social-media-strategist`, `marketing-tiktok-strategist`
- **Appui** : `marketing-short-video-editing-coach`, `marketing-instagram-curator`, `marketing-video-optimization-specialist`
- **Règle** : des brouillons (textes, scripts, calendrier) ; le fondateur publie lui-même ; aucune automatisation de messages ou de publication.

**Installés**

- G-012 skill `seo-expert` (installé)
- G-014 OpenSEO (installé (non connecté))
- G-053 Social Media Skills (installé (équivalent écrit par nous))
- G-056 Postiz (installé (équivalent écrit par nous, sans connexion))
- G-057 Viral Content (installé (équivalent écrit par nous))
- G-058 ElevenLabs (installé (non connecté))
- G-059 Claude Ads (installé (équivalent écrit par nous))
- G-060 Meta Ads MCP (installé (non connecté))
- G-061 Google Ads MCP (installé (non connecté))
- G-062 Facebook Ads (analyste) (installé (équivalent écrit par nous))
- G-063 Ads Audit (installé (équivalent écrit par nous))
- G-064 Google Analytics MCP (installé (non connecté))
- G-065 Marketing Skills (installé)
- G-066 Humanizer (installé (équivalent écrit par nous))
- G-067 AI Marketing (installé (équivalent écrit par nous))
- G-068 AI Marketing Skills (installé (équivalent écrit par nous))
- G-070 PostHog (installé (non connecté))
- G-071 Claude SEO (installé (non connecté))
- G-072 Claude Blog (installé (non connecté))
- G-073 GEO-SEO (installé (équivalent écrit par nous))
- G-074 Open SEO (Ryze AI) (installé (non connecté))
- G-075 Search Console MCP (installé (équivalent écrit par nous))
- G-076 DataForSEO (installé (équivalent écrit par nous))
- G-106 apod.nasa.gov (installé (équivalent écrit par nous))
- G-107 images.nasa.gov (installé (équivalent écrit par nous))
- G-108 pudding.cool (installé (équivalent écrit par nous))
- G-109 ourworldindata.org (installé (équivalent écrit par nous))
- G-110 gapminder.org (installé (équivalent écrit par nous))
- G-111 informationisbeautiful.net (installé (équivalent écrit par nous))
- G-112 data.worldbank.org (installé (équivalent écrit par nous))
- G-116 archive.org (installé (équivalent écrit par nous))
- G-117 gutenberg.org (installé (équivalent écrit par nous))
- G-118 openlibrary.org (installé (équivalent écrit par nous))
- G-119 loc.gov (installé (équivalent écrit par nous))
- G-120 europeana.eu (installé (équivalent écrit par nous))
- G-121 dp.la (installé (équivalent écrit par nous))
- G-125 publicdomainreview.org (installé (équivalent écrit par nous))
- G-128 openculture.com (installé (équivalent écrit par nous))
- G-130 musicmap.info (installé (équivalent écrit par nous))
- G-131 radiooooo.com (installé (équivalent écrit par nous))
- G-132 listen.hatnote.com (installé (équivalent écrit par nous))
- G-133 fr.wikipedia.org (installé (équivalent écrit par nous))
- G-135 sciencedaily.com (installé (équivalent écrit par nous))

**À évaluer, en attente ou recommandé**

- G-013 GSC MCP (en attente)
- G-015 GEO Optimizer (en attente)
- G-017 ReStructure AI (à évaluer)
- G-027 Skill « reel-writer » (vidéo de Clio, 89 vidéos) (à évaluer)
- G-096 Technique (à évaluer)
- G-098 VoiceStudio (à évaluer)
- G-139 hatnote/listen-to-wikipedia (à évaluer)

### Finance (installés 1, à évaluer ou en attente 0, rejetés 0)

- **Responsable** : `finance-financial-analyst`, `finance-fpa-analyst`, `specialized-pricing-analyst`
- **Appui** : pack Founder (`founder-cfo`, `founder-pricing`), à copier dans `~/.claude/skills`
- **Règle** : le prix du Commercial est celui de la Finance. Un abonnement ou un paiement est une décision du fondateur.

**Installés**

- G-042 Stripe (installé (non connecté))

**À évaluer, en attente ou recommandé**

- rien

### Opérations (installés 9, à évaluer ou en attente 0, rejetés 0)

- **Responsable** : `project-management-studio-producer`, `project-management-project-shepherd`
- **Appui** : les automatisations (n8n, Activepieces, Composio, Shopify)
- **Règle** : une automatisation n'envoie jamais de message à la place du fondateur ; une connexion à un service demande son accord.

**Installés**

- G-046 Shopify (installé (non connecté))
- G-047 n8n MCP (installé (non connecté))
- G-048 n8n Skill (installé (non connecté))
- G-049 Composio (installé (équivalent écrit par nous))
- G-051 Activepieces (installé (non connecté))
- G-069 Resend (installé (non connecté))
- G-082 Google Workspace (installé (non connecté))
- G-102 Stirling-PDF (installé (non connecté))
- G-134 timeanddate.com (installé (équivalent écrit par nous))

**À évaluer, en attente ou recommandé**

- rien

### L'Oeil (installés 4, à évaluer ou en attente 1, rejetés 1)

- **Responsable** : le DG et la réserve (recherche, stratégie) ; skill `veille-30-jours`
- **Appui** : fiches dans `gorosei/fiches/`
- **Règle** : veille sur des sources publiques. Pas de connexion aux réseaux sociaux sans accord (X, LinkedIn, Reddit exclus tant qu'un compte est nécessaire).

**Installés**

- G-083 Agent Reach (installé (non connecté))
- G-084 Last 30 Days (installé (équivalent écrit par nous))
- G-136 arxiv.org (installé (équivalent écrit par nous))
- G-160 Transcription du son des vidéos avec Whisper (licence MIT) (adopté)

**À évaluer, en attente ou recommandé**

- G-010 RuView / WiFi DensePose (en attente)

### Arsenal (installés 31, à évaluer ou en attente 11, rejetés 7)

- **Responsable** : le DG, avec un agent d'évaluation de la réserve (voir `.claude/agency-catalog/INDEX.md`)
- **Appui** : les skills officiels installés selon le protocole (licence libre, sans hook ni serveur MCP)
- **Règle** : rien n'est installé sans accord ; un doublon n'est pas réinstallé ; un outil qui demande un ordinateur allumé reste « en attente ».

**Installés**

- G-001 Founder skill (11 skills (installé)
- G-002 DG (`/dg`), chef du Gorosei (installé)
- G-003 PonyTail (installé)
- G-004 Agent Skills d'Addy Osmani (installé)
- G-005 Graphify (installé)
- G-009 The Agency (installé)
- G-016 The Agency (installé)
- G-018 public-apis (adopté)
- G-019 Skills de Matt Pocock (installé)
- G-029 Passation vivante et réplication (installé)
- G-030 Workflow `gorosei-mobilisation` (installé)
- G-032 Graphify (installé)
- G-036 Council Skill (installé (conseil-des-cinq, Claude seul))
- G-039 The Agency (version du Reel) (installé (doublon de G-016))
- G-040 100+ Subagents (installé (doublon de G-016))
- G-041 Claude « Knowledge Work » (installé)
- G-050 Browser Use (installé (non connecté))
- G-077 Superpowers (installé)
- G-078 Ponytail (installé)
- G-079 Skills by Anthropic (documents) (installé (partiel))
- G-080 Caveman (installé (non activé))
- G-081 Claude-Mem (installé (non connecté))
- G-085 Graphify (installé)
- G-086 Firecrawl (installé (non connecté))
- G-087 Exa (installé (non connecté))
- G-092 Archify (installé)
- G-093 Understand Anything (installé (équivalent écrit par nous))
- G-094 Diagram Design (installé)
- G-148 Claude Code Setup (installé)
- G-152 SkillSpector (installé)
- G-158 colab-operator (installé (non connecté))

**À évaluer, en attente ou recommandé**

- G-099 xtool (à évaluer)
- G-103 Win11Debloat (à évaluer)
- G-114 mdm (en attente)
- G-115 replica (en attente)
- G-141 arXiv/arxiv-base (à évaluer)
- G-142 arXiv/arxiv-browse (à évaluer)
- G-143 arXiv/arxiv-docs (à évaluer)
- G-145 ECC (Everything Claude Code) (à évaluer)
- G-146 andrej-karpathy-skills (à évaluer)
- G-150 Security Guidance (à évaluer)
- G-157 Google Colab (à évaluer)

