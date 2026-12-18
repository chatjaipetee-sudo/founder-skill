#!/usr/bin/env bash
# Relie le serveur à Tailscale : la Vigie et le SSH deviennent accessibles
# depuis l'iPhone partout (4G, autre Wi-Fi), sans rien ouvrir sur Internet.
#
# Usage, depuis ~/founder-skill, avec le compte habituel (sans sudo devant) :
#     bash gorosei/serveur/tailscale.sh
#
# Le compte Tailscale est celui du fondateur : il le crée et s'y connecte
# lui-même, en ouvrant le lien affiché. Aucune clé n'est demandée ici.
set -euo pipefail

stop() { printf '\nARRÊT : %s\nEnvoyez une photo de cet écran à l équipe.\n' "$*" >&2; exit 1; }
[ "$(id -u)" -ne 0 ] || stop "lancez ce script avec votre compte habituel, sans sudo devant."

echo "=== 1/3 Installation de Tailscale (installateur officiel ; le mot de passe peut être demandé)"
if command -v tailscale >/dev/null 2>&1; then
  echo "déjà installé : $(tailscale version 2>/dev/null | head -1)"
else
  tmp="$(mktemp)"
  curl -fsSL https://tailscale.com/install.sh -o "$tmp" || stop "téléchargement impossible (Internet ?)."
  sudo sh "$tmp"
  rm -f "$tmp"
  command -v tailscale >/dev/null 2>&1 || stop "Tailscale ne s'est pas installé."
fi

echo "=== 2/3 Connexion à votre compte Tailscale"
if sudo tailscale status >/dev/null 2>&1; then
  echo "déjà connecté."
else
  echo "Un lien va s'afficher. Ouvrez-le sur l'iPhone (dans Termius : toucher le lien),"
  echo "connectez-vous à votre compte Tailscale (ou créez-le), puis revenez ici."
  sudo tailscale up --hostname=cloud
fi

echo "=== 3/3 Adresses"
ip4="$(tailscale ip -4 2>/dev/null | head -1 || true)"
[ -n "$ip4" ] || stop "le serveur n'a pas d'adresse Tailscale."
cat <<FIN

==========================================================
 TERMINÉ. Le serveur « cloud » est dans votre réseau Tailscale.

 Sur l'iPhone : installez l'application Tailscale (App Store),
 connectez-vous au MÊME compte, et laissez-la activée.

 Ensuite, partout :
   - Termius : remplacez l'adresse 192.168.0.66 par $ip4
   - Vigie : tapez  bash gorosei/serveur/interface.sh lien
     et visez le QR code « Tailscale » (une fois par appareil)
==========================================================
FIN
