#!/usr/bin/env bash
# Installation du serveur du Gorosei (Maison Vitura) sur Debian 13.
#
# Usage, avec le compte habituel (pilote), sans sudo devant :
#     bash installer.sh
#
# Ce que fait le script (on peut le relancer sans risque) :
#   1. installe les paquets de base (git, curl, python3, ffmpeg) ;
#   2. rend la commande claude accessible partout ;
#   3. installe Claude Code avec l'installateur officiel, s'il manque ;
#   4. récupère le dépôt du Gorosei (ou le met à jour) dans ~/founder-skill ;
#   5. lance les tests du dépôt ;
#   6. empêche la mise en veille, même couvercle fermé.
# Il ne demande aucune clé, ne connecte aucun compte, n'envoie rien.
# La connexion à Claude se fait ensuite à la main (voir la fin).
set -euo pipefail

DEPOT_URL="https://github.com/chatjaipetee-sudo/founder-skill"
BRANCHE="claude/founder-skill-installer-gadcwh"
DOSSIER="$HOME/founder-skill"
JOURNAL="$HOME/installation-gorosei.log"

etape() { printf '\n=== %s\n' "$*"; }
stop() { printf '\nARRÊT : %s\nEnvoyez une photo de cet écran à l équipe.\n' "$*" >&2; exit 1; }

[ "$(id -u)" -ne 0 ] || stop "lancez ce script avec votre compte habituel, sans sudo devant."
command -v apt-get >/dev/null 2>&1 || stop "ce script est prévu pour Debian."
command -v sudo >/dev/null 2>&1 || stop "la commande sudo manque."

# Tout ce qui s'affiche est aussi gardé dans ~/installation-gorosei.log
exec > >(tee -a "$JOURNAL") 2>&1
printf '\nInstallation du serveur Gorosei, %s\n' "$(date '+%d/%m/%Y %H:%M')"

etape "1/6 Paquets de base (le mot de passe de $(whoami) peut être demandé)"
sudo apt-get update -qq
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
  git curl ca-certificates python3 python3-venv ffmpeg

etape "2/6 Commande claude accessible partout"
LIGNE='export PATH="$HOME/.local/bin:$PATH"'
for f in "$HOME/.bashrc" "$HOME/.profile"; do
  touch "$f"
  grep -qxF "$LIGNE" "$f" || printf '\n%s\n' "$LIGNE" >> "$f"
done
export PATH="$HOME/.local/bin:$PATH"
echo "ok"

etape "3/6 Claude Code"
if command -v claude >/dev/null 2>&1; then
  echo "déjà installé : $(claude --version 2>/dev/null || echo 'version inconnue')"
else
  tmp="$(mktemp)"
  curl -fsSL https://claude.ai/install.sh -o "$tmp" || stop "téléchargement de l'installateur de Claude impossible (Internet ?)."
  bash "$tmp"
  rm -f "$tmp"
  command -v claude >/dev/null 2>&1 || stop "Claude Code ne s'est pas installé."
  echo "installé : $(claude --version 2>/dev/null || echo 'version inconnue')"
fi

etape "4/6 Dépôt du Gorosei dans $DOSSIER"
if [ -d "$DOSSIER/.git" ]; then
  git -C "$DOSSIER" fetch -q origin "$BRANCHE" || stop "mise à jour du dépôt impossible (Internet ?)."
  git -C "$DOSSIER" checkout -q "$BRANCHE"
  if ! git -C "$DOSSIER" merge -q --ff-only "origin/$BRANCHE"; then
    echo "Le dépôt a des changements locaux : rien n'est écrasé. L'équipe fera la mise à jour."
  fi
elif [ -e "$DOSSIER" ]; then
  stop "un dossier $DOSSIER existe déjà sans être un dépôt git. Rien n'est effacé."
else
  git clone -q -b "$BRANCHE" "$DEPOT_URL" "$DOSSIER" || stop "téléchargement du dépôt impossible (Internet ?)."
fi
echo "dernier enregistrement : $(git -C "$DOSSIER" log -1 --format='%h %s')"

etape "5/6 Contrôle du dépôt"
if (cd "$DOSSIER" && python3 -m unittest discover -s tests -q); then
  echo "tests OK"
else
  echo "Attention : des tests échouent. Continuez, mais envoyez une photo à l'équipe."
fi

etape "6/6 Serveur allumé en permanence"
sudo mkdir -p /etc/systemd/logind.conf.d
printf '[Login]\nHandleLidSwitch=ignore\nHandleLidSwitchExternalPower=ignore\nHandleLidSwitchDocked=ignore\n' \
  | sudo tee /etc/systemd/logind.conf.d/gorosei-couvercle.conf >/dev/null
sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target >/dev/null 2>&1 || true
sudo loginctl enable-linger "$(whoami)" || true
echo "mise en veille désactivée (le couvercle compte après le prochain redémarrage)"

cat <<'FIN'

==========================================================
 TERMINÉ. Envoyez une photo de cet écran à l'équipe.

 Prochaine étape, à taper :
     cd founder-skill
     claude

 Claude affiche un lien : ouvrez-le sur l'iPhone, connectez
 votre compte, puis tapez le code ici, sur le serveur.
 Ne donnez jamais ce code dans une conversation.
==========================================================
FIN
