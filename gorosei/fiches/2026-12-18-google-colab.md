# Google Colab pour Maison Vitura (18/12/2026)

Demande du fondateur : « on se concentre sur Google Colab ». Lecture retenue : se servir de Colab comme de la machine avec carte graphique qui lui manque, depuis son iPhone.

## Méthode et limites

- Recherche en lecture seule, le 18/12/2026, par 9 agents : 4 équipes (offre et règles, méthode, 3D réaliste, modèles ouverts), 4 contradicteurs qui ont relu chaque affirmation à sa source, puis une critique d'ensemble.
- 89 affirmations : 77 confirmées, 12 corrigées en partie, aucune réfutée. Les corrections sont reprises ici.
- **Rien n'a été lancé sur Colab.** Tout vient de pages lues : aucun temps, aucune qualité, aucun fonctionnement sur iPhone n'est mesuré. Le premier essai du fondateur sera le premier lancement réel.
- Les prix sont lus depuis les États-Unis, en dollars. Les prix en euros pour la France ne sont pas connus.

## 1. L'offre

- Cinq formules : Colab gratuit, achat à l'usage, Colab Pro, Colab Pro+, Colab Enterprise (produit Google Cloud, à part).
- Prix lus aux États-Unis : Pro 9,99 $ par mois (100 unités de calcul), Pro+ 49,99 $ par mois (600 unités), à l'usage 9,99 $ les 100 unités ou 49,99 $ les 500.
- Les unités expirent après 90 jours. Elles ne sont ni remboursables ni transférables. Pro+ n'est pas remboursé au prorata.
- Le coût d'une heure de carte graphique en unités n'est publié nulle part. D'après le code de la page (pas encore vu à l'écran), il s'affiche dans le panneau des ressources, seulement pour un compte payant.
- France : elle est dans la liste des pays où les formules payantes sont vendues. Mais le code de la page range la France dans une liste où l'achat direct peut être fermé, au profit des forfaits Google AI. À vérifier en ouvrant la page depuis la France.
- Forfaits Google AI (page française) : ils incluent des unités Colab, de 50 à 2 000 par mois selon le forfait. Prix en euros non lus.
- Gratuit : aucun moyen de paiement demandé d'après les pages lues. Il faut un compte Google.

## 2. Les limites du gratuit

- Google ne garantit ni la carte graphique, ni son modèle, ni la durée. Les limites ne sont pas publiées.
- Durée maximale annoncée : 12 heures. Le code de la page laisse penser qu'il existe une allocation gratuite par jour, non chiffrée (pas encore vu à l'écran).
- La carte habituelle du gratuit est la T4 (nommée dans des documents officiels, jamais garantie). Sa mémoire réelle sur Colab, 15 ou 16 Go, reste à lire à l'écran.
- Sans formule payante, le calcul s'interrompt quand l'utilisateur cesse d'interagir, puis la machine et ses fichiers sont supprimés. Le délai n'est pas publié.
- Le calcul qui continue page fermée existe seulement avec Colab Pro+ (jusqu'à 24 heures, et seulement s'il reste des unités de calcul) et avec le forfait Google AI Ultra (durée non publiée ; rien ne confirme que cet avantage soit ouvert en France). Il ne vaut que pendant qu'une cellule tourne : une machine inactive est quand même supprimée. Pas en gratuit, pas en Pro, pas à l'usage.
- Google Cloud annonce la fin de prise en charge de la T4 au 1er août 2027. Effet sur Colab : inconnu.

## 3. Ce qui est interdit

Interdit pour tous, même en payant :

- hébergement de fichiers, diffusion de médias ou service web sans lien avec le calcul interactif ;
- connexion à des proxys distants, torrents, minage, attaques, cassage de mots de passe ;
- plusieurs comptes pour contourner les limites ;
- création d'hypertrucages (le mot n'est pas défini : ni voix clonée ni visage réel animé sur Colab) ;
- partage de l'accès à son compte, ou accès donné à un tiers.

Interdit en gratuit, et levé avec une formule payante et un solde d'unités positif :

- pilotage à distance (SSH, bureau à distance) ;
- usage surtout par une interface web à la place du carnet (cas des interfaces de génération d'images).

En gratuit, Google peut couper sans prévenir la machine qui fait l'une de ces deux choses. Attention : un abonné qui n'a plus d'unités repasse aux règles du gratuit.

Sanctions écrites : coupure de la machine ; les conditions générales de Google permettent de suspendre ou de supprimer le compte Google entier en cas de violation grave ou répétée.

Conséquence pour l'agence : l'agent WhatsApp (G-156) ne peut pas vivre sur Colab. Il lui faut un hébergeur.

## 4. Données et confidentialité

- Un fichier envoyé part sur une machine de Google. La région n'est pas indiquée.
- Monter Google Drive donne au code du carnet l'accès à tout le Drive.
- Les fonctions Gemini de Colab sont actives par défaut. Elles collectent les demandes, le code et les résultats ; des personnes peuvent les relire ; conservation jusqu'à 18 mois. Une case « Hide generative AI features » existe dans les réglages.
- Règle pour l'agence : aucune donnée de client dans Gemini ; photos et vidéos d'un client seulement avec son accord écrit.
- Enregistrer dans le dépôt public une copie d'un carnet avec ses résultats les publierait : les carnets du dépôt restent sans résultats.

## 5. La méthode depuis un iPhone

- Colab est un site, testé par Google sur Safari. Aucune page officielle ne garantit l'iPhone, et il n'existe pas d'application officielle (celles de l'App Store sont de tiers : ne pas y entrer son compte Google).
- Des signalements d'utilisateurs restent ouverts : « Colab inutilisable sur iPhone » (2024 ; un compte qui semble lié à Google répond que l'usage sur mobile est difficile), téléchargement impossible dans Safari sur iPhone (2021), coupure pendant l'envoi de fichiers sur mobile (2025, Android). Ce sont des signalements, pas des annonces de Google.
- L'affichage des résultats a besoin des cookies tiers. Safari les limite par défaut (réglage « Empêcher le suivi intersite »). Le couper baisse la protection de Safari sur tous les sites, pas seulement Colab. Non testé.
- Un carnet du dépôt public s'ouvre par un simple lien : `https://colab.research.google.com/github/ORG/DEPOT/blob/REF/CHEMIN.ipynb`.
- La branche de travail contient une barre oblique, ce qui casse ce lien. On met donc l'identifiant complet d'un commit à la place de la branche. Déduit du code de la page, à tester une fois.
- Un carnet venu de GitHub affiche un avertissement : il faut toucher « Run anyway ».
- Le lien passe par l'API publique de GitHub, limitée à 60 demandes par heure et par adresse. Sur un réseau mobile partagé, il peut échouer : réessayer plus tard.
- Fichiers : bouton d'envoi dans le carnet, téléchargement par le navigateur, ou enregistrement dans Drive. Le disque de la machine est temporaire.
- Par défaut, l'iPhone enregistre en HEIF (photos) et HEVC (vidéos). Pour les formats classiques JPEG et H.264 : Réglages, « Appareil photo », « Formats », « Le plus compatible ». Que nos outils lisent bien le HEIF n'est pas établi.
- Clés : le coffre « Secrets » de Colab garde une clé hors du carnet et du dépôt. Le carnet la lit seulement avec l'accord donné carnet par carnet.
- Carnet simple à lancer : champs de formulaire, code masqué, bouton « Run all » (en français peut-être « Tout exécuter » : non vérifié), aussi dans le menu Runtime.
- Pour que la page reste ouverte : Réglages, « Luminosité et affichage », « Verrouillage automatique ». Rien ne garantit que cela suffise.

## 6. Un agent peut-il piloter Colab ?

- Serveur MCP officiel `colab-mcp` (Apache-2.0) : il relie un agent qui tourne sur un ordinateur local à un Colab ouvert dans un navigateur. Inutilisable sans ordinateur.
- API Colab et serveur MCP hébergé par Google : ils créent une machine et lancent du code sans navigateur. Il faut un projet Google Cloud et une connexion au compte Google du fondateur. Le texte seul revient, pas les images.
- Outil officiel `google-colab-cli` (Apache-2.0), pensé pour les agents. Son skill `colab-operator` est installé chez nous, non connecté (G-158).
- Blocage actuel : ces voies demandent un code ou un jeton du compte Google du fondateur, ce que la règle « aucun secret dans la conversation » interdit. Leur ouverture aux comptes gratuits n'est écrite nulle part.
- Ce qui marche sans rien connecter : le fondateur ouvre le lien et touche « Run all ».

## 7. La 3D réaliste

La voie la plus sûre sur le papier, pour un usage commercial en France :

1. photos ou vidéo du produit, prises au téléphone ;
2. COLMAP (licence BSD) pour retrouver les positions de prise de vue ;
3. gsplat (Apache-2.0) pour fabriquer le « Gaussian splat » ;
4. Spark (MIT) pour l'afficher dans une page avec Three.js.

Points vérifiés :

- gsplat : 5,7 Go de mémoire en moyenne pour 30 000 pas, mesurés sur une autre carte que la T4. Aucune mesure sur T4.
- On peut plafonner le nombre de splats à 1 million dès le calcul. Spark conseille 1 à 3 millions au plus sur iPhone.
- Un fichier brut pèse environ 232 octets par splat. Les formats SPZ et SOG le réduisent d'environ 10 à 20 fois.
- nerfstudio semble à l'arrêt (dernier commit en juillet 2025) et son carnet Colab officiel vise un ancien Python : partir de gsplat directement.
- gsplat et COLMAP ne s'installent peut-être pas tels quels sur le Colab actuel (Python 3.13, CUDA 13.0). À tester.

Limites honnêtes :

- Les documentations demandent d'éviter les reflets et les objets transparents : une bouteille ou une montre est le cas le plus difficile. Un objet mat, comme des fleurs, est le meilleur premier essai (déduction, pas un fait lu).
- L'image vers 3D invente la face cachée d'un produit : ce n'est pas le produit réel.

Licences à éviter pour un travail client :

- code d'origine du « 3D Gaussian Splatting » de l'Inria : recherche seulement ;
- Hunyuan3D 2.0 et 2.1 : Union européenne exclue ;
- TRELLIS et InstantMesh : ils installent des briques non commerciales (nvdiffrast) ;
- modèle SHARP d'Apple : recherche seulement.

Sans piège relevé : TripoSR (MIT, une image vers un maillage, environ 6 Go). Stable Fast 3D : gratuit sous 1 million de dollars de chiffre d'affaires, avec inscription et jeton.

Blender : le rendu sans écran sur carte NVIDIA est documenté par Blender, et son module Python existe pour le Python de Colab. Non testé. Colab ne remplace pas un ordinateur pour modéliser : utile seulement si un client fournit déjà son fichier 3D. La licence GPL de Blender ne s'applique pas aux images produites.

## 8. Les modèles ouverts

Images, usage commercial permis :

- FLUX.1 schnell (Apache-2.0, compte et jeton Hugging Face) ;
- FLUX.2 klein 4B (Apache-2.0, 8 ou 13 Go selon la source officielle) ;
- Z-Image-Turbo (Apache-2.0, tient dans 16 Go) ;
- SDXL (Open RAIL++-M, 8 Go) ;
- Stable Diffusion 3.5 : gratuit sous 1 million de dollars de chiffre d'affaires, avec inscription.

À écarter pour un client : FLUX.1 dev (modèle non commercial).

Vidéo :

- Wan 2.1 T2V-1.3B : Apache-2.0, 8,19 Go, environ 4 minutes pour 5 secondes, mesuré sur une RTX 4090 et non sur une T4 (écart de vitesse inconnu) ;
- CogVideoX : ses auteurs annoncent un fonctionnement sur T4 gratuite, environ 30 minutes par essai, mais ce chiffre concerne la version 5B compressée, qui demande une inscription pour l'usage commercial (non vérifiée). Le 2B est sous Apache-2.0, sans temps mesuré sur T4 ;
- HunyuanVideo : Union européenne exclue ;
- Wan 2.2 5B : 24 Go avec le code officiel ;
- LTX : gratuit sous 10 millions de dollars de chiffre d'affaires ; ne tient pas tel quel dans 16 Go.

Son :

- Whisper et faster-whisper : licence MIT. C'est l'usage que Colab débloque le plus nettement, mais pas tel quel : le paquet Whisper vise un Python plus ancien et faster-whisper une version plus ancienne de CUDA. Voie la plus directe : le modèle whisper-large-v3-turbo avec la bibliothèque transformers, déjà installée sur Colab (celle du carnet). Kokoro ne s'installe pas non plus tel quel sur le Python actuel de Colab.
- Voix : Kokoro (Apache-2.0, une seule voix française) et Chatterbox (MIT, projet arrêté) permettent l'usage commercial. XTTS-v2 et F5-TTS sont non commerciaux.

Moteurs de l'application « Open Generative AI » (G-095) : sd.cpp (MIT ; pas de version Linux prête avec CUDA ; une version Vulkan existe, jamais documentée sur Colab) et Wan2GP (licence maison, interface web, Python plus ancien que celui de Colab). L'application elle-même est une application de bureau : elle ne s'ouvre pas depuis un iPhone.

## 9. Nos outils en attente : ce que Colab change

| Outil | Colab le débloque ? | Pourquoi |
|---|---|---|
| Transcription du son (Whisper) | oui | licence MIT, calcul court, pas d'interface web, pas de clé |
| Blender | en partie | rendu d'une scène déjà faite ; pas de modélisation |
| Open Generative AI (G-095) | en partie | l'application non ; ses moteurs peut-être, non testés |
| VoiceStudio (G-098) | non | une application iPhone existe ; modèles par défaut non commerciaux |
| Lemo Opuscar (G-153) | non | pas besoin de carte graphique ; l'agent tourne dans la session de l'équipe |
| Agent WhatsApp (G-156) | non | serveur interdit sur Colab |

## 10. Les risques

- **Compte Google suspendu** en cas d'usage interdit : interface web ou SSH en gratuit, tunnel, service hébergé, plusieurs comptes, accès donné à un tiers.
- **Dépense mal ciblée** : acheter Pro pour pouvoir ranger son téléphone serait une erreur. Seuls Colab Pro+ et le forfait Google AI Ultra continuent le calcul page fermée.
- **Licences** : plusieurs modèles sont non commerciaux ou exclus en Europe (sections 7 et 8).
- **Données d'un client chez Google** : accord écrit du client avant tout envoi.
- **Session coupée sur téléphone** : viser des tâches courtes.
- **Carnets qui cassent** : Colab a changé de Python le 16/09/2026 et de CUDA le 07/12/2026. Chaque carnet se teste, puis se fige sur une version de Colab (disponible un an).
- **Code lancé avec le compte du fondateur** : le lien pointe toujours un commit précis, relu par l'équipe.
- **Aucun délai ne peut être promis à un client** sur la base du gratuit.

## 11. Ce qui reste inconnu

- Les prix en euros pour la France, et si l'achat direct y est ouvert.
- Le comportement réel dans Safari sur iPhone : affichage, envoi, téléchargement, tenue de la session.
- La carte réellement donnée, sa mémoire, le pilote.
- Les temps de calcul sur T4.
- Si l'achat à l'usage seul lève les restrictions du gratuit (probable, non écrit mot pour mot).
- Comment les fichiers produits reviennent à l'équipe (Drive probable, à tester).
- Si une autre machine gratuite à carte graphique ferait mieux (non étudié).
- Une voie sans Colab pour capturer un objet en 3D depuis l'iPhone existe peut-être (application Scaniverse, droits et formats non lus).

## 12. Le premier essai

Un carnet de contrôle, sans donnée de client, sans clé, sans achat : `gorosei/colab/01-controle-et-transcription.ipynb`. Le lien et le mode d'emploi sont dans `gorosei/colab/README.md`.

Il tranche d'un coup : la carte et sa mémoire, le format du lien, l'envoi et le retour de fichiers sur iPhone, la tenue de la session en gratuit.

Usage suivant, seulement si l'essai passe : un objet mat filmé à l'iPhone, transformé en splat par COLMAP puis gsplat. Aucun achat avant que l'essai ait montré ce qui manque vraiment.

Relecture du 18/12/2026 (2 relecteurs, 1 contrôleur) : 20 constats, tous confirmés en tout ou en partie, corrigés ici et dans le carnet.

## Sources principales

- https://research.google.com/colaboratory/faq.html
- https://colab.research.google.com/signup
- https://research.google.com/colaboratory/tos_v6.html
- https://policies.google.com/terms?hl=fr&gl=FR
- https://developers.googleblog.com/en/colab-is-now-part-of-your-google-ai-plan/
- https://one.google.com/about/google-ai-plans/?hl=fr&gl=FR
- https://developers.google.com/colab/api/reference/mcp
- https://github.com/googlecolab/colab-mcp
- https://github.com/googlecolab/google-colab-cli
- https://github.com/googlecolab/colabtools
- https://research.google.com/colaboratory/runtime-version-faq.html
- https://github.com/nerfstudio-project/gsplat
- https://docs.gsplat.studio/main/tests/eval.html
- https://github.com/colmap/colmap
- https://sparkjs.dev/docs/performance/
- https://blog.playcanvas.com/compressing-gaussian-splats/
- https://github.com/graphdeco-inria/gaussian-splatting/blob/main/LICENSE.md
- https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/main/LICENSE
- https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html
- https://github.com/black-forest-labs/flux
- https://github.com/Wan-Video/Wan2.1
- https://github.com/zai-org/CogVideo
- https://github.com/openai/whisper
- https://github.com/SYSTRAN/faster-whisper
- https://huggingface.co/openai/whisper-large-v3-turbo
- https://github.com/leejet/stable-diffusion.cpp
- https://github.com/deepbeepmeep/Wan2GP
