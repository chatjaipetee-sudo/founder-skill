#!/usr/bin/env bash
# Installe la Vigie (tableau de bord privé du serveur) et, en option, le
# démarrage automatique de Claude (Remote Control).
#
# Usage, depuis ~/founder-skill, avec le compte habituel (sans sudo devant) :
#     bash gorosei/serveur/interface.sh            installe ou met à jour la Vigie
#     bash gorosei/serveur/interface.sh claude     ajoute le démarrage automatique de Claude
#     bash gorosei/serveur/interface.sh lien       réaffiche le lien et le QR code
#     bash gorosei/serveur/interface.sh arreter    arrête et retire les deux services
#
# Ne demande aucune clé de service, ne connecte aucun compte, n'ouvre rien sur Internet.
set -euo pipefail

ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEPOT="$(cd "$ICI/../.." && pwd)"
CIBLE="$HOME/.local/share/vigie"
UNITES="$HOME/.config/systemd/user"
export PATH="$HOME/.local/bin:$PATH"

stop() { printf '\nARRÊT : %s\nEnvoyez une photo de cet écran à l équipe.\n' "$*" >&2; exit 1; }
[ "$(id -u)" -ne 0 ] || stop "lancez ce script avec votre compte habituel, sans sudo devant."
[ -f "$ICI/vigie/vigie.py" ] || stop "fichier vigie.py introuvable à côté du script."
systemctl --user show-environment >/dev/null 2>&1 || stop "systemd utilisateur indisponible (ouvrez une session normale)."

afficher_lien() {
  local url
  url="$(python3 "$CIBLE/vigie.py" lien)"
  printf '\nLien privé de la Vigie (même Wi-Fi seulement) :\n%s\n\n' "$url"
  if command -v qrencode >/dev/null 2>&1; then
    echo "Ou visez ce QR code avec l'appareil photo de l'iPhone :"
    qrencode -t ANSIUTF8 -m 2 "$url"
  fi
  local ts
  ts="$(python3 "$CIBLE/vigie.py" lien-tailscale)"
  if [ -n "$ts" ]; then
    printf '\nLien Tailscale (partout, application Tailscale activée sur l iPhone) :\n%s\n\n' "$ts"
    command -v qrencode >/dev/null 2>&1 && qrencode -t ANSIUTF8 -m 2 "$ts"
  fi
  echo "Ces liens contiennent la clé d'accès : ne les envoyez à personne, ni dans une conversation."
}

case "${1:-installer}" in
  lien)
    afficher_lien; exit 0 ;;
  arreter)
    systemctl --user disable --now vigie.service claude-remote.service 2>/dev/null || true
    rm -f "$UNITES/vigie.service" "$UNITES/claude-remote.service"
    systemctl --user daemon-reload
    echo "Services arrêtés et retirés. La clé reste dans ~/.config/vigie."
    exit 0 ;;
  claude)
    command -v claude >/dev/null 2>&1 || stop "Claude Code n'est pas installé (lancez d'abord installer.sh)."
    mkdir -p "$UNITES"
    cat > "$UNITES/claude-remote.service" <<UNIT
# Gorosei : Claude en Remote Control, relancé au démarrage
[Unit]
Description=Claude Code en Remote Control (Gorosei)
After=network-online.target
StartLimitIntervalSec=600
StartLimitBurst=5

[Service]
Type=simple
WorkingDirectory=$DEPOT
ExecStart=$HOME/.local/bin/claude remote-control --name cloud
Restart=on-failure
RestartSec=30

[Install]
WantedBy=default.target
UNIT
    systemctl --user daemon-reload
    systemctl --user enable --now claude-remote.service
    sleep 5
    if systemctl --user is-active --quiet claude-remote.service; then
      echo "Claude tourne en Remote Control : ouvrez l'application Claude, onglet Code, session « cloud »."
    else
      echo "Le service ne tient pas. Cause probable : Remote Control n'a jamais été accepté à la main."
      echo "Lancez une fois : cd ~/founder-skill && claude remote-control --name cloud"
      echo "Répondez y aux questions, puis Ctrl+C, et relancez cette commande."
      journalctl --user -u claude-remote.service -n 15 --no-pager || true
    fi
    exit 0 ;;
  installer) ;;
  *) stop "options possibles : (rien), claude, lien, arreter" ;;
esac

echo "=== 1/3 Paquet du QR code (le mot de passe peut être demandé)"
if ! command -v qrencode >/dev/null 2>&1; then
  sudo apt-get install -y -qq qrencode || echo "qrencode non installé : le lien s'affichera seul."
fi

echo "=== 2/3 Vigie"
mkdir -p "$CIBLE" "$UNITES"
install -m 600 "$ICI/vigie/vigie.py" "$CIBLE/vigie.py"
cat > "$UNITES/vigie.service" <<UNIT
# Gorosei : tableau de bord privé en lecture seule
[Unit]
Description=Vigie du serveur (Gorosei)
After=network-online.target

[Service]
Type=simple
Environment=VIGIE_DEPOT=$DEPOT
ExecStart=/usr/bin/python3 -I $CIBLE/vigie.py servir
Restart=on-failure
RestartSec=10
NoNewPrivileges=yes
UMask=0077

[Install]
WantedBy=default.target
UNIT
systemctl --user daemon-reload
systemctl --user enable vigie.service >/dev/null 2>&1
systemctl --user restart vigie.service
sudo loginctl enable-linger "$(whoami)" >/dev/null 2>&1 || true

echo "=== 3/3 Contrôle"
ok=""
for _ in 1 2 3 4 5 6 7 8 9 10; do
  if python3 -c "import urllib.request,sys; urllib.request.urlopen('http://127.0.0.1:8765/api/etat',timeout=2)" 2>&1 | grep -q "401"; then ok=1; break; fi
  sleep 1
done
[ -n "$ok" ] || { journalctl --user -u vigie.service -n 15 --no-pager || true; stop "la Vigie ne répond pas."; }
echo "La Vigie répond, et refuse bien l'accès sans clé."
afficher_lien
