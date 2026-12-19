# Plan : le Gorosei dans le tableau de bord Vigie

Écrit le 19/12/2026 par l'équipe, depuis la session cloud. Plan seulement : aucun script n'est modifié, rien n'est installé.

## En bref

1. Le tableau de bord retenu est la Vigie du kit MonCloud247 du fondateur (`MonCloud247.py`, sur le serveur). L'équipe ne l'a pas lu. La Vigie de l'équipe (`gorosei/serveur/vigie/vigie.py`) reste en réserve.
2. Ce plan dit, pour chaque rubrique voulue, où lire la donnée sur le serveur, comment la lire sans rien changer, et quand afficher « Non vérifié ».
3. Il propose un format simple de fichier de missions (`ETAT.md`), lisible par la Vigie comme par un humain.

## 1. Ce que l'équipe sait, et ce qu'elle ne sait pas

Sources lues dans le dépôt : `gorosei/serveur/MISSION-MONCLOUD247.md`, `README.md`, `RELECTURE-VIGIE.md`, `vigie/vigie.py`, `interface.sh`, `gorosei/PASSATION.md` (section 7 et journal du 18/12).

Connu par le dépôt :

- Serveur « cloud », Debian 13 sans bureau, compte « pilote », compte de service « cloud » prévu.
- Dépôt cloné dans `~/founder-skill`, `installer.sh` passé jusqu'à « TERMINÉ » (journal du 18/12).
- Claude Code 2.1.353 connecté à l'abonnement Max, ouvert dans `~/founder-skill` (journal du 18/12).
- Mémoire prévue dans `~/mon-agent-24/projets`, SQLite prévu (mission MonCloud247).
- Kit en cours de copie vers `~/mon-agent-24/kit` (journal du 18/12, état final inconnu).
- Port 8765 pris par la Vigie du kit : un seul tableau de bord.

Non connu (à relever sur le serveur avant d'écrire une ligne de code) :

- Le contenu de `MonCloud247.py` et de `suite.sh` : langage d'affichage, rubriques déjà présentes, compte qui le fait tourner, chemin de la base SQLite, compteur de quotas.
- Le nom exact du service systemd d'Agent24 et du service Remote Control, s'il existe.
- Si `/remote-control` a été lancé et accepté une fois à la main.
- Si Tailscale est installé.

## 2. Principe d'intégration

- **Lecture seule.** La Vigie ne lance que des lectures fixes : fichiers, `/proc`, `systemctl ... is-active` ou `show`, `git` sans écriture. Jamais une commande construite à partir de ce que le navigateur envoie.
- **La Vigie n'appelle jamais Claude.** Pas de bouton « lancer », pas de relance automatique d'une mission. Elle affiche et prévient. C'est la règle notée le 18/12 (conditions d'Anthropic : le fondateur donne les ordres).
- **Une seule source par rubrique.** Si la source manque, on affiche « Non vérifié » avec la raison en quelques mots. On n'affiche jamais une valeur par défaut qui ressemble à une mesure (par exemple « arrêté » quand la commande est introuvable).
- **Aucun secret à l'écran.** Jamais le contenu de `~/.claude/.credentials.json`, de la clé de la Vigie, des clés Tailscale, ni des journaux bruts (ils peuvent contenir des liens de session). Seulement des comptes, des dates et des états.
- **Rythme.** Mesures machine toutes les 10 secondes. Lectures plus lourdes (git, registre, missions, version de Claude, comptage des quotas) gardées en cache 60 secondes au moins, 5 minutes pour les quotas.
- **Forme.** Le plus simple : une fonction Python en lecture seule, `etat_gorosei()`, qui rend un dictionnaire (JSON). On l'ajoute dans `MonCloud247.py` après sa relecture, ou on la place dans un petit fichier à part que la Vigie importe. Le choix se fait sur le serveur, avec l'accord du fondateur.

### Les trois façons d'afficher une valeur

| Affichage | Sens |
|---|---|
| Valeur + heure de mesure | Mesurée maintenant par la Vigie |
| « déclaré » + date | Écrit par une session dans un fichier (mission, passation). Non contrôlé par la machine |
| « Non vérifié » + raison | Source absente, commande introuvable, droits manquants, ou chose impossible à mesurer en local |

## 3. Les rubriques, une par une

Dans les commandes, `D` désigne le dossier du dépôt (`~/founder-skill`).

### 3.1 État du serveur

- **Source** : `/proc/uptime`, `/proc/loadavg`, `/etc/os-release`, nom de machine (`platform.node()`), `/sys/class/thermal/thermal_zone*/temp`, `/sys/class/power_supply/BAT*/capacity` et `status` (c'est un portable : batterie et secteur comptent), `systemctl is-system-running` (lecture seule).
- **Méthode** : comme `vigie.py` (fonctions `systeme`, `temperature`, `batterie`). Ajouter `systemctl is-system-running` : « running » en vert, « degraded » en orange avec la liste de `systemctl --failed --no-legend`.
- **Capot fermé** : lire `HandleLidSwitch` dans `/etc/systemd/logind.conf` et `/etc/systemd/logind.conf.d/*.conf`. Afficher la valeur trouvée. Si rien n'est trouvé : « Non vérifié (réglage par défaut de Debian : mise en veille) ».
- **Non vérifié si** : fichier absent (machine virtuelle sans capteur, par exemple) ; on n'invente pas de température.

### 3.2 État de Claude Code

Quatre choses différentes, à afficher sur quatre lignes séparées.

1. **Programme installé** : `~/.local/bin/claude --version` (cache 1 heure). Si le fichier manque : « Non vérifié (claude introuvable dans le PATH du service) ». Voir la leçon 4 de la relecture : un service n'a pas `~/.local/bin` dans son PATH ; donner le chemin complet.
2. **Processus claude** : `ps -u pilote -o pid=,etimes=,comm=,args=` puis compter les lignes dont la commande est `claude`. Afficher le nombre et la durée du plus ancien. `vigie.py` utilise `pgrep -x claude` : à vérifier sur le serveur que le nom du processus est bien `claude` (selon la façon d'installer, il peut apparaître sous un autre nom). Un processus vivant veut dire « Claude tourne », pas « Claude est joignable ».
3. **Service systemd** : `systemctl --user show <service> -p ActiveState,SubState,NRestarts,ActiveEnterTimestamp`. Le nom du service vient du kit (inconnu de l'équipe). Afficher aussi `NRestarts` : un nombre qui monte signale une boucle d'échecs (leçons 2 et 3 de la relecture).
4. **Connexion Remote Control** : toujours « Non vérifié en local ». Raison à afficher : « à confirmer dans l'application Claude, onglet Code, session cloud ». Voir la section 4.

- **Compte connecté** : ne pas lire le fichier d'identifiants (secret). Afficher « Non vérifié ». Le fondateur le voit dans l'application Claude.
- **Droits** : si la Vigie tourne sous le compte « cloud » et Claude sous « pilote », elle ne voit ni les services utilisateur de pilote ni ses fichiers. Afficher alors « Non vérifié (autre compte) », jamais « arrêté ».

### 3.3 État du DG

Le DG n'est pas un programme : c'est une consigne (`.claude/skills/dg/SKILL.md`) que Claude suit dans une session. Il n'a donc pas de processus à surveiller.

- **Source** : présence de `D/.claude/skills/dg/SKILL.md` ; date de sa dernière modification par `git -C D log -1 --format=%cd --date=format:%d/%m/%Y -- .claude/skills/dg/SKILL.md` ; missions dont le champ `responsable` vaut « DG » (section 5).
- **Affichage** : « DG disponible » si le fichier existe. « DG au travail (déclaré) » s'il existe au moins une mission « en cours » qui le nomme, avec la date de mise à jour de cette mission.
- **Non vérifié si** : le fichier manque, ou aucune mission ne le déclare. On n'affiche jamais « DG actif » à partir du seul processus claude.

### 3.4 Les 8 départements

- **Source** : `D/gorosei/organisation.md`, titres de la forme `### Studio 3D (installés 17, à évaluer ou en attente 11, rejetés 3)`. Les 8 noms : Prospection, Commercial, Studio 3D, Marketing et contenu, Finance, Opérations, L'Oeil, Arsenal.
- **Méthode** : une expression régulière sur ces titres. Pour chaque département : outils installés, en attente, rejetés, et nombre de missions en cours qui le citent (champ `departements` des `ETAT.md`).
- **Date** : afficher la date de mise à jour écrite en tête du fichier (« Mis à jour le ... »).
- **Non vérifié si** : moins de 8 titres trouvés (format changé). Afficher le nombre trouvé.

### 3.5 Agents disponibles et agents réellement actifs

- **Disponibles** : nombre de fichiers `D/.claude/agents/*.md` (267 dans le dépôt au 19/12) et de dossiers `D/.claude/skills/*/SKILL.md`. Signaler à côté l'avertissement du 18/12 : descriptions des agents au-delà de la limite de 15 000 jetons.
- **Réellement actifs** : non mesurable par la machine. Les sous-agents de Claude Code travaillent à l'intérieur du processus claude : ils n'apparaissent pas comme des processus séparés (à vérifier sur le serveur avec `ps`). La seule source est ce que la session écrit dans le champ `agents` des `ETAT.md` en cours. Affichage : « déclarés : 3 (mission X, mise à jour 19/12 14:05) ».
- **Option, sur accord du fondateur seulement** : un hook Claude Code qui note le début et la fin de chaque sous-agent dans un fichier local. Les hooks demandent l'accord explicite du fondateur (règle 5 de `CLAUDE.md`). Non proposé par défaut.
- **Agent24** : si le kit MonCloud247 garde la liste des rôles en marche (base SQLite ou fichier), la lire en lecture seule. Source inconnue de l'équipe : « Non vérifié » tant que `MonCloud247.py` n'est pas relu.

### 3.6 Missions en cours, terminées, bloquées

- **Source** : `D/gorosei/missions/*/ETAT.md` (format en section 5).
- **Méthode** : lire l'en-tête de chaque `ETAT.md`, compter par statut, lister les missions en cours et bloquées (nom, département, prochaine étape, raison du blocage), puis les 5 dernières terminées.
- **Alerte** : une mission « en cours » dont la `mise_a_jour` date de plus de 3 jours passe en « à vérifier (pas de nouvelles) ». Une mission avec `accord_fondateur: oui` s'affiche en haut : c'est une action pour le fondateur.
- **Non vérifié si** : dossier `gorosei/missions/` absent, ou `ETAT.md` illisible (statut inconnu) : afficher le nom du dossier et « format à corriger ».

### 3.7 CPU, RAM, disque

- **Source** : `/proc/stat` (écart entre deux lectures), `/proc/meminfo` (`MemTotal`, `MemAvailable`, `SwapTotal`, `SwapFree`), `shutil.disk_usage` sur `/` et sur `/home` s'il est sur une autre partition (`findmnt -n -o SOURCE,TARGET /home`).
- **Méthode** : reprendre `cpu_pourcent`, `memoire`, `disque` de `vigie.py`, avec ses seuils (processeur 70 et 90 %, mémoire 80 et 92 %, disque 85 et 95 %).
- **Rappel matériel** : Celeron N5095A, 16 Go, environ 120 Gio pour Linux (mission MonCloud247). Ne pas afficher la taille de la partition Windows : elle n'est pas montée et ne doit pas l'être (sécurité de la mission).
- **Non vérifié si** : première mesure du processeur (pas encore d'écart) : afficher « mesure... », pas 0 %.

### 3.8 Consommation et quotas locaux

Deux choses à ne pas mélanger.

1. **Quotas locaux du kit** (fixés par le fondateur) : 10 demandes par 5 heures, 30 par 24 heures, 150 par semaine, 40 appels d'outils par 5 heures, une seule session principale.
   - **Source** : le compteur du kit MonCloud247 s'il existe (base SQLite ou fichier, chemin inconnu de l'équipe).
   - **Méthode** : lecture en mode lecture seule (`sqlite3.connect("file:<chemin>?mode=ro", uri=True)`), puis compte des lignes par fenêtre de temps. Afficher « utilisé / plafond » pour chaque fenêtre.
   - **Repli possible, à vérifier** : les fichiers de conversation de Claude Code (`~/.claude/projects/*/*.jsonl`) portent l'heure de chaque message. On pourrait compter les messages du fondateur par fenêtre. Leur format n'est pas documenté publiquement et ils contiennent les conversations : ne compter que des lignes et des heures, ne jamais afficher de texte. À tester sur le serveur avant de s'y fier.
   - **Une seule session principale** : nombre de processus claude (3.2). Plus d'un : orange.
2. **Limites réelles de l'abonnement Max** : non mesurables en local de façon sûre. Afficher « Non vérifié : voir /usage dans Claude » (commande de Claude Code, à confirmer sur la version 2.1.353 du serveur). Aucun chiffre inventé.

- **Non vérifié si** : compteur du kit introuvable.

### 3.9 Mémoire persistante

- **Source** : dossier `~/mon-agent-24/projets` (mission MonCloud247) ; base SQLite du kit (chemin inconnu) ; dans le dépôt, `D/gorosei/PASSATION.md`.
- **Méthode** :
  - dossier : nombre de fichiers, date du plus récent (`os.scandir`, sans ouvrir les fichiers) ;
  - base : taille, date de modification, `PRAGMA quick_check` en lecture seule, nombre de lignes des tables principales, rien de leur contenu ;
  - passation : la date « À jour au **...** » (expression déjà présente dans `vigie.py`).
- **Alerte** : passation plus vieille que le dernier commit du dépôt, en orange (la mémoire n'a pas suivi le travail).
- **Non vérifié si** : dossier ou base absents ; on n'affiche pas « vide » à la place.

### 3.10 Registre des outils

- **Source** : `D/gorosei/registre.md`.
- **Méthode** : lignes qui commencent par `| G-` ; colonne 6 = statut. Compter par statut (installé, installé non connecté, adopté, à évaluer, en attente, recommandé, rejeté). Afficher aussi le dernier identifiant (G-162 au 19/12).
- **Non vérifié si** : aucune ligne trouvée (format changé).

### 3.11 État du dépôt Git

Quatre lignes séparées, comme demandé.

1. **Branche** : `git -C D rev-parse --abbrev-ref HEAD`. Si la réponse est `HEAD` : « tête détachée » (orange). Branche attendue : `claude/founder-skill-installer-gadcwh`. Autre branche : orange.
2. **Branche de suivi** : `git -C D rev-parse --abbrev-ref --symbolic-full-name @{u}`. Si la commande échoue : « aucune branche de suivi » (orange). Dans ce cas, les lignes 3 et 4 affichent « Non vérifié (pas de branche de suivi) », jamais 0.
3. **Commits en avance** et 4. **Commits en retard** : `git -C D rev-list --left-right --count HEAD...@{u}`. Le premier nombre = en avance (pas encore poussés), le second = en retard (pas encore récupérés). Deux lignes distinctes.

- **Fraîcheur** : la Vigie ne fait jamais `git fetch` (réseau et écriture). Les nombres valent « à la dernière récupération ». Afficher la date de modification de `D/.git/FETCH_HEAD`, ou « jamais récupéré » s'il n'existe pas.
- **Fichiers modifiés** : `git -C D --no-optional-locks status --porcelain`, nombre de lignes. L'option `--no-optional-locks` évite que `git status` réécrive l'index : c'est une vraie lecture seule.
- **Derniers commits** : `git -C D log -5 --format=%h|%cd|%s`, comme `vigie.py`.
- **Non vérifié si** : `.git` absent ; ou git refuse le dossier parce qu'il appartient à un autre compte (« dubious ownership ») quand la Vigie tourne sous « cloud ». Ne pas ajouter `safe.directory` sans l'accord du fondateur : c'est un réglage.

### 3.12 Journal des décisions

- **Source** : `D/gorosei/PASSATION.md`, section 3 (« Décisions déjà tranchées ») et section 8 (« Journal ») ; section « Décisions » de chaque `ETAT.md`.
- **Méthode** : afficher les 5 dernières puces de la section 8 (premiers 140 caractères), et le nombre de lignes du tableau de la section 3. Pas de texte entier : la page doit rester lisible sur l'iPhone.
- **Non vérifié si** : titres de section introuvables.

## 4. Processus, service, Remote Control, agents : quatre états distincts

| Ligne | Mesure | Ce qu'elle prouve | Ce qu'elle ne prouve pas |
|---|---|---|---|
| Processus claude | `ps` sur le compte pilote | Un programme claude tourne | Qu'il soit relié à claude.ai |
| Service systemd | `systemctl --user show` | systemd le garde en marche et le relance | Que le programme fasse quelque chose d'utile |
| Remote Control | Non mesurable en local | Rien | Rien |
| Agents actifs | Déclaré dans `ETAT.md` | Ce que la session a écrit | Qu'ils tournent en ce moment |

**Pourquoi Remote Control n'est pas mesurable de façon sûre en local :**

1. L'état de la liaison est tenu par le programme claude et par les serveurs d'Anthropic. À notre connaissance, Claude Code ne donne ni fichier d'état ni commande documentée qui dise « session joignable » (à vérifier avec `claude remote-control --help` sur le serveur).
2. Un processus vivant peut être bloqué : questions du premier lancement sans réponse (leçon 1 de la relecture), réseau coupé, session expirée, compte déconnecté.
3. Regarder les connexions réseau (`ss -tnp`) montre une connexion vers un serveur, pas que la session est enregistrée ni utilisable. Les adresses changent.
4. Lire les journaux du service pour y chercher un mot repose sur un format non documenté, et ces journaux peuvent contenir des liens de session : à ne pas afficher.
5. Interroger un service en ligne demanderait les identifiants du compte : interdit (aucun secret lu ni affiché).

**Affichage retenu** : « Remote Control : Non vérifié en local. Ouvrez l'application Claude, onglet Code : la session cloud doit apparaître. » Avec un lien vers claude.ai/code (comme `vigie.py`). Si le service est actif depuis moins de 2 minutes ou si `NRestarts` monte : « probablement pas connecté » en orange, en tant qu'indice seulement.

## 5. Format proposé pour les missions

Un dossier par mission : `gorosei/missions/<AAAA-MM-JJ>-<nom-court>/`. Dedans, un fichier `ETAT.md` obligatoire et les livrables numérotés (`01-...md`, `02-...md`).

L'en-tête de `ETAT.md` est fait de lignes « clé: valeur », une par ligne, jusqu'à la première ligne vide. Pas de YAML : facile à écrire au téléphone, facile à lire pour la Vigie.

```
statut: en cours
titre: Démo concession auto
responsable: DG
departements: Studio 3D, Commercial
agents: engineering-frontend-developer, design-ui-designer
debut: 2026-12-19
mise_a_jour: 2026-12-19 14:05
prochaine_etape: Le fondateur génère la vidéo du véhicule dans Higgsfield
bloque_par:
accord_fondateur: non

## Objectif
...

## Fait
- ...

## Décisions
- 19/12 : ...

## Reste à faire
- ...
```

Règles de lecture pour la Vigie :

- `statut` : une valeur parmi `en cours`, `bloquée`, `en attente du fondateur`, `terminée`, `abandonnée`. Toute autre valeur : « à vérifier ».
- `bloquée` ou `en attente du fondateur` : `bloque_par` doit dire quoi, sinon « raison manquante ».
- `agents` : liste séparée par des virgules ; vide si aucun. Ce sont des agents déclarés, pas mesurés.
- `mise_a_jour` : date et heure, heure de Paris. Plus de 3 jours pour une mission en cours : « pas de nouvelles ».
- Clé inconnue : ignorée. Clé obligatoire manquante (`statut`, `titre`, `mise_a_jour`) : « format à corriger ».
- La Vigie lit seulement l'en-tête et la section « Décisions ». Elle n'écrit jamais dans ces fichiers.

Qui écrit `ETAT.md` : la session Claude (le DG), au début de la mission, à chaque étape et à la fin, en même temps que la passation. Le dossier de cette mission n'a pas encore d'`ETAT.md` : à créer par la session qui pilote la mission.

## 6. Points de `RELECTURE-VIGIE.md` à reprendre pour le kit MonCloud247

À contrôler pendant la relecture de `MonCloud247.py` et `suite.sh` sur le serveur, avant toute intégration :

1. **Premier lancement de Remote Control** : questions à valider une fois à la main ; préciser `--spawn` dans le service (leçon 1).
2. **Boucles d'échec systemd** : après correction, `systemctl --user reset-failed` ; la Vigie affiche `NRestarts` (leçon 2).
3. **Réseau au démarrage** : `After=network-online.target` inutile en service utilisateur ; prévoir `StartLimitIntervalSec=0` et `RestartSec=30` (leçon 3).
4. **PATH des services** : `~/.local/bin` absent ; chemins complets dans la Vigie (`claude`, `git`) ; commande introuvable = « Non vérifié », pas « arrêté » (leçon 4). `vigie.py` affiche aujourd'hui « arrêté » quand `pgrep` ne répond pas : défaut à ne pas recopier.
5. **Linger** : afficher le résultat de `loginctl show-user pilote -p Linger` (« yes » attendu), sinon rien ne repart après un redémarrage (leçon 5).
6. **Sécurité du compte Claude** : « Require trusted devices » activé dans les réglages du compte claude.ai, jamais `--permission-mode bypassPermissions` dans le service (leçon 6). La Vigie peut lire la ligne `ExecStart` du service et afficher une alerte rouge si ce mode y figure.
7. **Tableau de bord** : écoute sur 127.0.0.1 derrière `tailscale serve` (HTTPS) au lieu de 0.0.0.0 ; délai d'attente et plafond de connexions ; cookie différent de la clé et révocable ; nom Tailscale plutôt que l'adresse Wi-Fi qui change (leçon 7). `vigie.py` écoute sur 0.0.0.0 et met la clé elle-même dans le cookie : ne pas recopier.
8. **`set -o pipefail`** : un contrôle `commande | grep -q` peut échouer à tort ; tester le contrôle final pour de vrai (leçon 8, défaut bloquant d'`interface.sh`).
9. **Arrêt des services** : une unité à la fois (leçon 9).

## 7. Ordre de travail proposé (une étape à la fois, avec accord)

1. Sur le serveur, le Claude du serveur relit `MonCloud247.py` et `suite.sh` avec la liste de la section 6, et note : compte utilisé, port, chemin de la base, noms des services, rubriques déjà présentes.
2. Il remplit le tableau de la section 3 avec les vrais chemins, et marque ce qui reste « Non vérifié ».
3. Le fondateur dit oui ou non à l'ajout de la fonction `etat_gorosei()` dans son kit.
4. Si oui : écrire la fonction, la tester seule en ligne de commande (sortie JSON), puis l'afficher dans la Vigie.
5. Contrôle sur l'iPhone : chaque rubrique montre une valeur, « déclaré » ou « Non vérifié ». Aucune case vide.
6. Écrire un premier `ETAT.md` réel dans `gorosei/missions/` (le dossier existe depuis le 19/12), puis vérifier que la Vigie le lit.

## 8. Ce qui reste non vérifié

- Contenu, langage et compte d'exécution de `MonCloud247.py` : non lu par l'équipe. Non vérifié (serveur).
- Chemin de la base SQLite et existence d'un compteur de quotas dans le kit. Non vérifié (serveur).
- Nom des services systemd d'Agent24 et de Remote Control. Non vérifié (serveur).
- Lancement et acceptation de Remote Control sur le serveur. Non vérifié (serveur).
- Copie du kit vers `~/mon-agent-24/kit` et résultat de `sha256sum -c`. Non vérifié (serveur).
- Nom du processus claude vu par `ps` et `pgrep` avec l'installation officielle. À vérifier.
- Sous-agents invisibles comme processus séparés. À vérifier sur le serveur.
- Existence d'une commande locale qui donne l'état de Remote Control. À vérifier (`claude remote-control --help`).
- Commande `/usage` sur la version 2.1.353. À vérifier.
- Format des fichiers `~/.claude/projects/*/*.jsonl` pour compter les demandes. À vérifier, non documenté.
- Réglage `HandleLidSwitch` posé par `installer.sh` sur le vrai serveur. Non vérifié (serveur) ; `installer.sh` n'a été testé que dans la session de l'équipe.
- Linger actif pour pilote. Non vérifié (serveur).
- Tailscale installé sur le serveur. Non vérifié (serveur).
