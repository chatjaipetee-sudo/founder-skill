#!/usr/bin/env python3
"""Vigie : tableau de bord privé du serveur du Gorosei, en lecture seule.

Usage :
    python3 vigie.py servir            lance le tableau de bord (port 8765)
    python3 vigie.py lien              affiche l'adresse d'accès avec la clé

Sécurité :
- lecture seule : aucune commande n'est lancée à partir de ce que le
  navigateur envoie ; seules des lectures fixes sont faites ;
- une clé d'accès aléatoire (fichier ~/.config/vigie/cle, droits 600) est
  demandée une fois, puis gardée dans un cookie HttpOnly ;
- fait pour le réseau Wi-Fi de la maison (ou Tailscale plus tard), jamais
  pour être ouvert sur Internet.
Bibliothèque standard de Python seulement.
"""
import hmac
import http.cookies
import http.server
import json
import os
import pathlib
import platform
import re
import secrets
import shutil
import socket
import subprocess
import sys
import threading
import time
import urllib.parse

PORT = int(os.environ.get("VIGIE_PORT", "8765"))
CONFIG = pathlib.Path.home() / ".config" / "vigie"
FICHIER_CLE = CONFIG / "cle"
DEPOT = pathlib.Path(os.environ.get("VIGIE_DEPOT", str(pathlib.Path.home() / "founder-skill")))
SERVICES_UTILISATEUR = ["claude-remote.service", "vigie.service"]
SERVICES_SYSTEME = ["ssh.service"]
COOKIE = "vigie"


def cle_acces():
    """Lit la clé, ou la crée (24 caractères, droits 600)."""
    CONFIG.mkdir(parents=True, exist_ok=True)
    os.chmod(CONFIG, 0o700)
    if not FICHIER_CLE.exists():
        ancien = os.umask(0o077)
        try:
            FICHIER_CLE.write_text(secrets.token_urlsafe(18) + "\n", encoding="utf-8")
        finally:
            os.umask(ancien)
    os.chmod(FICHIER_CLE, 0o600)
    return FICHIER_CLE.read_text(encoding="utf-8").strip()


def lire(commande, delai=3):
    """Lance une commande fixe (jamais construite à partir d'une requête)."""
    try:
        r = subprocess.run(commande, capture_output=True, text=True, timeout=delai)
        return r.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""


def lire_fichier(chemin, defaut=""):
    try:
        return pathlib.Path(chemin).read_text(encoding="utf-8", errors="replace").strip()
    except OSError:
        return defaut


# ---------- mesures de la machine

_cpu_precedent = None
_verrou_cpu = threading.Lock()


def cpu_pourcent():
    global _cpu_precedent
    ligne = lire_fichier("/proc/stat").split("\n")[0].split()
    if len(ligne) < 5 or ligne[0] != "cpu":
        return None
    valeurs = [int(x) for x in ligne[1:]]
    inactif = valeurs[3] + (valeurs[4] if len(valeurs) > 4 else 0)
    total = sum(valeurs)
    with _verrou_cpu:
        precedent, _cpu_precedent = _cpu_precedent, (total, inactif)
    if precedent is None:
        return None
    dt, di = total - precedent[0], inactif - precedent[1]
    return round(100 * (dt - di) / dt, 1) if dt > 0 else None


def memoire():
    infos = {}
    for ligne in lire_fichier("/proc/meminfo").split("\n"):
        m = re.match(r"(\w+):\s+(\d+)", ligne)
        if m:
            infos[m.group(1)] = int(m.group(2)) * 1024
    total = infos.get("MemTotal", 0)
    dispo = infos.get("MemAvailable", 0)
    swap_total = infos.get("SwapTotal", 0)
    swap_libre = infos.get("SwapFree", 0)
    return {
        "total_go": round(total / 1e9, 1),
        "utilisee_go": round((total - dispo) / 1e9, 1),
        "pourcent": round(100 * (total - dispo) / total, 1) if total else None,
        "swap_utilisee_go": round((swap_total - swap_libre) / 1e9, 1),
    }


def disque():
    try:
        d = shutil.disk_usage("/")
    except OSError:
        return {}
    return {"total_go": round(d.total / 1e9), "libre_go": round(d.free / 1e9),
            "pourcent": round(100 * d.used / d.total, 1)}


def temperature():
    meilleures = []
    for zone in sorted(pathlib.Path("/sys/class/thermal").glob("thermal_zone*")):
        t = lire_fichier(zone / "temp")
        if t.lstrip("-").isdigit() and int(t) > 0:
            meilleures.append(int(t) / 1000)
    return round(max(meilleures), 1) if meilleures else None


def batterie():
    for b in sorted(pathlib.Path("/sys/class/power_supply").glob("BAT*")):
        niveau = lire_fichier(b / "capacity")
        etat = lire_fichier(b / "status")
        traduction = {"Charging": "en charge", "Discharging": "sur batterie",
                      "Full": "pleine", "Not charging": "branchée, sans charge"}
        return {"pourcent": int(niveau) if niveau.isdigit() else None,
                "etat": traduction.get(etat, etat or "inconnu")}
    return None


def adresse_locale():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 9))  # adresse de documentation : rien n'est envoyé
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


def duree_allumee():
    brut = lire_fichier("/proc/uptime").split()
    if not brut:
        return ""
    s = int(float(brut[0]))
    j, s = divmod(s, 86400)
    h, s = divmod(s, 3600)
    m = s // 60
    return (f"{j} j " if j else "") + f"{h} h {m:02d} min"


def systeme():
    try:
        nom = platform.freedesktop_os_release().get("PRETTY_NAME", platform.system())
    except (OSError, AttributeError):
        nom = platform.system()
    charge = os.getloadavg() if hasattr(os, "getloadavg") else (0, 0, 0)
    return {"nom": platform.node(), "systeme": nom, "processeurs": os.cpu_count(),
            "allume_depuis": duree_allumee(), "charge": [round(x, 2) for x in charge],
            "adresse": adresse_locale()}


def services():
    etats = {}
    for s in SERVICES_UTILISATEUR:
        etats[s] = lire(["systemctl", "--user", "is-active", s]) or "inconnu"
    for s in SERVICES_SYSTEME:
        etats[s] = lire(["systemctl", "is-active", s]) or "inconnu"
    etats["claude (programme)"] = "en marche" if lire(["pgrep", "-x", "claude"]) else "arrêté"
    return etats


# ---------- le Gorosei

def gorosei():
    if not (DEPOT / ".git").exists():
        return {"present": False}
    branche = lire(["git", "-C", str(DEPOT), "rev-parse", "--abbrev-ref", "HEAD"])
    commits = lire(["git", "-C", str(DEPOT), "log", "-5", "--date=format:%d/%m %H:%M", "--format=%h|%cd|%s"]).split("\n")
    modifies = lire(["git", "-C", str(DEPOT), "status", "--porcelain"])
    registre = lire_fichier(DEPOT / "gorosei" / "registre.md")
    passation = lire_fichier(DEPOT / "gorosei" / "PASSATION.md")
    date = re.search(r"À jour au \*\*(.+?)\*\*", passation)
    return {
        "present": True,
        "branche": branche,
        "derniers_enregistrements": [dict(zip(("id", "quand", "titre"), c.split("|", 2)))
                                     for c in commits if c.count("|") >= 2],
        "fichiers_modifies": len([l for l in modifies.split("\n") if l.strip()]),
        "registre_entrees": len(re.findall(r"^\| G-\d+", registre, flags=re.M)),
        "passation_du": date.group(1) if date else "inconnue",
    }


def etat_complet():
    return {"heure": time.strftime("%d/%m/%Y %H:%M:%S"), "systeme": systeme(),
            "cpu_pourcent": cpu_pourcent(), "memoire": memoire(), "disque": disque(),
            "temperature": temperature(), "batterie": batterie(),
            "services": services(), "gorosei": gorosei()}


# ---------- la page

PAGE = """<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0f1726">
<title>Vigie du serveur</title>
<style>
:root{--fond:#0f1726;--carte:#17223a;--bord:#24324f;--texte:#e6ecf7;--doux:#93a2bf;--ok:#3ccf91;--alerte:#f5b84b;--ko:#ff6b6b;--accent:#7aa7ff}
*{box-sizing:border-box}body{margin:0;background:var(--fond);color:var(--texte);font:15px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;padding:16px 16px calc(16px + env(safe-area-inset-bottom))}
main{max-width:860px;margin:auto}h1{font-size:22px;margin:4px 0 2px}h2{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--doux);margin:0 0 10px}
.sous{color:var(--doux);font-size:13px;margin-bottom:14px}.grille{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}
.carte{background:var(--carte);border:1px solid var(--bord);border-radius:14px;padding:14px}
.ligne{display:flex;justify-content:space-between;gap:10px;padding:4px 0;border-bottom:1px solid #ffffff0d}.ligne:last-child{border-bottom:0}
.ligne span:first-child{color:var(--doux)}.v{font-variant-numeric:tabular-nums;text-align:right}
.barre{height:8px;background:#ffffff14;border-radius:5px;overflow:hidden;margin:6px 0 2px}.barre i{display:block;height:100%;background:var(--accent)}
.ok{color:var(--ok)}.alerte{color:var(--alerte)}.ko{color:var(--ko)}
a.bouton{display:block;text-align:center;background:var(--accent);color:#0b1222;text-decoration:none;font-weight:650;border-radius:11px;padding:12px;margin-top:8px}
a.bouton.second{background:transparent;color:var(--accent);border:1px solid var(--bord)}
ul{margin:0;padding-left:18px}li{margin:3px 0}.petit{font-size:12px;color:var(--doux)}
</style></head><body><main>
<h1>Vigie du serveur</h1><div class="sous" id="entete">Chargement…</div>
<div class="grille">
 <section class="carte"><h2>Claude</h2><div id="claude"></div>
  <a class="bouton" href="https://claude.ai/code" target="_blank" rel="noopener">Parler à Claude</a>
  <div class="petit" style="margin-top:6px">Ouvre Claude (onglet Code). La session « cloud » est celle du serveur.</div></section>
 <section class="carte"><h2>Machine</h2><div id="machine"></div></section>
 <section class="carte"><h2>Mémoire et disque</h2><div id="ressources"></div></section>
 <section class="carte"><h2>Le Gorosei</h2><div id="gorosei"></div></section>
 <section class="carte"><h2>Services</h2><div id="services"></div></section>
</div>
<p class="petit">Lecture seule. Mise à jour toutes les 10 secondes. Rien ne peut être lancé depuis cette page.</p>
</main>
<script>
const $=id=>document.getElementById(id);
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const ligne=(k,v,cls="")=>`<div class="ligne"><span>${esc(k)}</span><span class="v ${cls}">${esc(v)}</span></div>`;
const barre=p=>p==null?"":`<div class="barre"><i style="width:${Math.min(100,Math.max(0,p))}%"></i></div>`;
const couleur=(p,a,b)=>p==null?"":p>=b?"ko":p>=a?"alerte":"ok";
const etatCls=v=>v==="active"||v==="en marche"?"ok":(v==="inactive"||v==="arrêté"||v==="failed")?"ko":"alerte";
const traduit=v=>({active:"actif",inactive:"arrêté",failed:"en échec",activating:"démarre"}[v]||v);
async function charger(){
 try{
  const r=await fetch("api/etat",{cache:"no-store",credentials:"same-origin"});
  if(r.status===401){$("entete").textContent="Accès refusé : ouvrez le lien avec la clé affichée sur le serveur.";return}
  const e=await r.json(),s=e.systeme,m=e.memoire,d=e.disque,g=e.gorosei,sv=e.services;
  $("entete").textContent=`${s.nom} · ${s.systeme} · ${e.heure}`;
  const rc=sv["claude-remote.service"],pg=sv["claude (programme)"];
  $("claude").innerHTML=ligne("Claude sur le serveur",pg,etatCls(pg))+ligne("Démarrage automatique",traduit(rc),etatCls(rc));
  let mac=ligne("Allumé depuis",s.allume_depuis)+ligne("Processeur",e.cpu_pourcent==null?"mesure…":e.cpu_pourcent+" %",couleur(e.cpu_pourcent,70,90))
   +ligne("Charge (1, 5, 15 min)",s.charge.join(" · "))+ligne("Température",e.temperature==null?"inconnue":e.temperature+" °C",couleur(e.temperature,70,85))
   +ligne("Adresse sur le Wi-Fi",s.adresse);
  if(e.batterie)mac+=ligne("Batterie",(e.batterie.pourcent??"?")+" % · "+e.batterie.etat,e.batterie.etat==="sur batterie"?"alerte":"ok");
  $("machine").innerHTML=mac;
  $("ressources").innerHTML=ligne("Mémoire",`${m.utilisee_go} / ${m.total_go} Go`,couleur(m.pourcent,80,92))+barre(m.pourcent)
   +ligne("Mémoire d'appoint (swap)",m.swap_utilisee_go+" Go")+ligne("Disque libre",`${d.libre_go} Go sur ${d.total_go}`,couleur(d.pourcent,85,95))+barre(d.pourcent);
  if(!g.present){$("gorosei").innerHTML=ligne("Dépôt","absent","ko")}else{
   $("gorosei").innerHTML=ligne("Branche",g.branche)+ligne("Passation du",g.passation_du)+ligne("Entrées au registre",g.registre_entrees)
    +ligne("Fichiers modifiés non enregistrés",g.fichiers_modifies,g.fichiers_modifies?"alerte":"ok")
    +`<div class="petit" style="margin-top:8px">Derniers enregistrements</div><ul>${g.derniers_enregistrements.map(c=>`<li>${esc(c.titre)} <span class="petit">(${esc(c.quand)})</span></li>`).join("")}</ul>`}
  $("services").innerHTML=Object.entries(sv).filter(([k])=>k!=="claude (programme)").map(([k,v])=>ligne(k.replace(".service",""),traduit(v),etatCls(v))).join("");
 }catch(err){$("entete").textContent="Serveur injoignable. Êtes-vous sur le même Wi-Fi ?"}
}
charger();setInterval(charger,10000);
</script></body></html>
"""


class Gestionnaire(http.server.BaseHTTPRequestHandler):
    server_version = "Vigie"
    sys_version = ""

    def log_message(self, format, *args):  # pas de journal des adresses
        pass

    def _entetes_communs(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy",
                         "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; "
                         "connect-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")

    def _envoyer(self, code, corps, type_contenu, cookie=None):
        donnees = corps.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", type_contenu)
        self.send_header("Content-Length", str(len(donnees)))
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self._entetes_communs()
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(donnees)

    def _cle_valide(self, candidate):
        return bool(candidate) and hmac.compare_digest(candidate.encode(), self.server.cle.encode())

    def _autorise(self):
        brut = self.headers.get("Cookie", "")
        try:
            c = http.cookies.SimpleCookie(brut)
        except http.cookies.CookieError:
            return False
        return COOKIE in c and self._cle_valide(c[COOKIE].value)

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        url = urllib.parse.urlsplit(self.path)
        params = urllib.parse.parse_qs(url.query)
        if url.path == "/" and "cle" in params:
            if self._cle_valide(params["cle"][0]):
                cookie = f"{COOKIE}={self.server.cle}; Path=/; HttpOnly; SameSite=Strict; Max-Age=31536000"
                self.send_response(303)
                self.send_header("Location", "/")
                self.send_header("Set-Cookie", cookie)
                self.send_header("Content-Length", "0")
                self._entetes_communs()
                self.end_headers()
            else:
                time.sleep(1)  # freine les essais au hasard
                self._envoyer(401, "Clé refusée.", "text/plain; charset=utf-8")
            return
        if url.path == "/":
            if not self._autorise():
                self._envoyer(401, "Accès privé. Ouvrez le lien avec la clé, affiché sur le serveur "
                                   "par : python3 ~/.local/share/vigie/vigie.py lien",
                              "text/plain; charset=utf-8")
                return
            self._envoyer(200, PAGE, "text/html; charset=utf-8")
            return
        if url.path == "/api/etat":
            if not self._autorise():
                self._envoyer(401, json.dumps({"erreur": "accès refusé"}), "application/json")
                return
            self._envoyer(200, json.dumps(etat_complet(), ensure_ascii=False), "application/json; charset=utf-8")
            return
        self._envoyer(404, "Introuvable.", "text/plain; charset=utf-8")


class Serveur(http.server.ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def adresse_tailscale():
    sortie = lire(["tailscale", "ip", "-4"])
    return sortie.split("\n")[0].strip() if sortie else ""


def lien(adresse=None):
    return f"http://{adresse or adresse_locale()}:{PORT}/?cle={cle_acces()}"


def main():
    commande = sys.argv[1] if len(sys.argv) > 1 else ""
    if commande == "lien":
        print(lien())
        return
    if commande == "lien-tailscale":
        ts = adresse_tailscale()
        if ts:
            print(lien(ts))
        return
    if commande != "servir":
        sys.exit("Usage : python3 vigie.py servir | lien")
    serveur = Serveur(("0.0.0.0", PORT), Gestionnaire)
    serveur.cle = cle_acces()
    cpu_pourcent()  # première mesure, pour avoir un écart ensuite
    print(f"Vigie écoute sur le port {PORT}", flush=True)
    serveur.serve_forever()


if __name__ == "__main__":
    main()
