# Relecture de la Vigie de l'équipe (18/12/2026) : leçons pour tout kit de serveur

La Vigie de l'équipe (`interface.sh`, `vigie/vigie.py`) est **en réserve** : le fondateur a choisi son kit MonCloud247. Elle n'est pas corrigée et ne doit pas être installée en l'état (un défaut bloquant ci-dessous).

Relecture par 2 relecteurs (sécurité, fonctionnement sur Debian 13) et 2 contradicteurs qui ont reproduit chaque constat. 14 constats, tous confirmés en tout ou en partie. Ils servent de liste de contrôle pour relire `suite.sh` et `MonCloud247.py` sur le serveur.

## À vérifier dans tout kit de ce genre

1. **Remote Control au premier lancement** : `claude remote-control` pose des questions (confiance du dossier, « Enable Remote Control? », mode de lancement « spawn »). Lancé par systemd sans terminal, il échoue tant qu'on n'y a pas répondu une fois à la main. Préciser `--spawn` dans le service.
2. **Relances systemd** : avec `Restart=on-failure` et une limite `StartLimitBurst`, un service qui échoue en boucle se bloque ; après correction, il faut `systemctl --user reset-failed`.
3. **`After=network-online.target`** ne sert à rien dans une unité utilisateur : au démarrage, le réseau peut manquer ; prévoir des relances sans plafond trop bas (par exemple `StartLimitIntervalSec=0` et `RestartSec=30`).
4. **PATH des services utilisateur** : `~/.local/bin` n'y est pas ; les sessions lancées par le service n'ont pas les mêmes commandes qu'au clavier. Donner un `Environment=PATH=...` explicite.
5. **Linger** (`loginctl enable-linger`) : vérifier qu'il est bien actif, sinon rien ne repart après un redémarrage sans connexion.
6. **Sécurité du compte Claude** : une session Remote Control permanente donne, à qui contrôle le compte claude.ai, l'équivalent d'un accès au serveur. Activer « Require trusted devices » dans les réglages du compte claude.ai (option des offres Pro, Max et Ultra, désactivée par défaut) et surveiller « Where you're logged in ». Ne jamais lancer le service avec `--permission-mode bypassPermissions`.
7. **Tableau de bord** : délai d'attente et plafond de connexions (sinon un appareil du Wi-Fi peut l'épuiser) ; cookie qui n'est pas la clé elle-même, révocable ; écoute sur 127.0.0.1 derrière `tailscale serve` (HTTPS) plutôt que sur toutes les adresses ; adresse IP du Wi-Fi qui change avec la box (préférer le nom Tailscale).
8. **Scripts bash avec `set -o pipefail`** : un contrôle du type `commande | grep -q` peut échouer à tort ; tester le contrôle final pour de vrai.
9. **Arrêt** : `systemctl --user disable --now a b` échoue en entier si une des unités n'existe pas ; traiter chaque unité séparément.
