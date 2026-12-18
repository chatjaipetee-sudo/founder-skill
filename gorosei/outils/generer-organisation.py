#!/usr/bin/env python3
"""Fabrique gorosei/organisation.md à partir de gorosei/registre.md.

Usage, depuis la racine du dépôt :
    python3 gorosei/outils/generer-organisation.py --date JJ/MM/AAAA
    python3 gorosei/outils/generer-organisation.py --verifier

Sans --date, la date déjà écrite dans organisation.md est gardée.
--verifier n'écrit rien : il sort avec le code 1 si le fichier n'est plus à jour.
Le registre fait foi. Ce script ne modifie jamais le registre.
"""
import argparse
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
REGISTRE = RACINE / "gorosei" / "registre.md"
ORGANISATION = RACINE / "gorosei" / "organisation.md"

DEPARTEMENTS = ["Prospection", "Commercial", "Studio 3D", "Marketing et contenu",
                "Finance", "Opérations", "L'Oeil", "Arsenal"]

BLOCS = {
    "Prospection": dict(
        resp="le DG (pas d'agent dédié)",
        appui="`sales-outbound-strategist`, en lien avec le Commercial",
        regle="contacts professionnels publics seulement (RGPD en B2B) ; aucune adresse devinée ; aucun contact écrit sans l'accord du fondateur."),
    "Commercial": dict(
        resp="Harvey (pilotage, brouillons seulement, `gorosei/harvey/`) ; agents `sales-outbound-strategist`, `sales-offer-lead-gen-strategist`, `marketing-email-strategist`",
        appui="signature « L'équipe de Maison Vitura » ; chaque message passe la porte `gorosei/harvey/harvey/gate.py`",
        regle="Harvey prépare, le fondateur envoie. Chaque message finit par la ligne de désinscription."),
    "Studio 3D": dict(
        resp="`engineering-frontend-developer` (démos, Three.js), `design-ui-designer`, `design-ux-architect`, `design-visual-storyteller`",
        appui="`engineering-data-visualization-engineer`, `engineering-webassembly-engineer`",
        regle="réalisme d'abord : Higgsfield depuis le téléphone, photos du client, Blender plus tard. Pas de produit 3D fabriqué en code. Une maquette se relit avant envoi."),
    "Marketing et contenu": dict(
        resp="`marketing-content-creator`, `marketing-social-media-strategist`, `marketing-tiktok-strategist`",
        appui="`marketing-short-video-editing-coach`, `marketing-instagram-curator`, `marketing-video-optimization-specialist`",
        regle="des brouillons (textes, scripts, calendrier) ; le fondateur publie lui-même ; aucune automatisation de messages ou de publication."),
    "Finance": dict(
        resp="`finance-financial-analyst`, `finance-fpa-analyst`, `specialized-pricing-analyst`",
        appui="pack Founder (`founder-cfo`, `founder-pricing`), à copier dans `~/.claude/skills`",
        regle="le prix du Commercial est celui de la Finance. Un abonnement ou un paiement est une décision du fondateur."),
    "Opérations": dict(
        resp="`project-management-studio-producer`, `project-management-project-shepherd`",
        appui="les automatisations (n8n, Activepieces, Composio, Shopify)",
        regle="une automatisation n'envoie jamais de message à la place du fondateur ; une connexion à un service demande son accord."),
    "L'Oeil": dict(
        resp="le DG et la réserve (recherche, stratégie) ; skill `veille-30-jours`",
        appui="fiches dans `gorosei/fiches/`",
        regle="veille sur des sources publiques. Pas de connexion aux réseaux sociaux sans accord (X, LinkedIn, Reddit exclus tant qu'un compte est nécessaire)."),
    "Arsenal": dict(
        resp="le DG, avec un agent d'évaluation de la réserve (voir `.claude/agency-catalog/INDEX.md`)",
        appui="les skills officiels installés selon le protocole (licence libre, sans hook ni serveur MCP)",
        regle="rien n'est installé sans accord ; un doublon n'est pas réinstallé ; un outil qui demande un ordinateur allumé reste « en attente »."),
}

REGLES_COMMUNES = """- Rien n'est installé, connecté, payé ni publié sans l'accord du fondateur.
- Un outil « installé (non connecté) » ne tourne pas : sa connexion (compte, clé, serveur MCP) est une décision du fondateur.
- Un doublon n'est pas réinstallé : on garde un outil par besoin.
- Le fondateur envoie et publie lui-même ; les outils préparent.
- Au besoin, on utilise en premier les outils installés et répartis dans ce document (statut « installé »). Un outil « installé (non connecté) » attend d'abord la connexion du fondateur ; un outil « à évaluer » ou « en attente » ne sert pas sans décision."""


def lire_registre():
    lignes = []
    for ligne in REGISTRE.read_text(encoding="utf-8").split("\n"):
        if not ligne.startswith("| G-"):
            continue
        cases = [c.strip() for c in ligne.strip().strip("|").split("|")]
        if len(cases) != 8:
            sys.exit(f"ligne du registre mal formée : {cases[0]} ({len(cases)} cases au lieu de 8)")
        lignes.append(dict(id=cases[0], nom=cases[1], dept=cases[3], statut=cases[5], action=cases[6]))
    inconnus = {l["dept"] for l in lignes} - set(DEPARTEMENTS)
    if inconnus:
        sys.exit(f"département inconnu dans le registre : {sorted(inconnus)}")
    return lignes


def court(nom):
    s = nom.split(" : ")[0].strip()
    return s if len(s) <= 90 else s[:87] + "..."


def est_installe(l):
    return l["statut"].startswith(("installé", "adopté"))


def est_en_attente(l):
    return l["statut"].startswith(("à évaluer", "en attente", "recommandé"))


def fabriquer(lignes, date):
    out = []
    out.append("# Organisation de l'équipe Gorosei : qui fait quoi\n")
    out.append(f"Mis à jour le {date} à partir de `gorosei/registre.md` ({len(lignes)} lignes). Ce fichier dit, pour chaque département, quels agents et quels outils travaillent, ce qui attend l'accord du fondateur, et les règles. Le DG le lit avant chaque répartition (`.claude/skills/dg/SKILL.md`, étape 2).\n")
    out.append("## Règles communes\n")
    out.append(REGLES_COMMUNES + "\n")

    doublons = [l for l in lignes if "oublon" in l["action"]]
    out.append(f"## Doublons à arbitrer ({len(doublons)})\n")
    out.append("Un doublon est signalé dans le registre. On garde un seul outil par besoin.\n")
    for l in doublons:
        out.append(f"- {l['id']} ({l['dept']}) : {court(l['nom'])}")
    out.append("")

    out.append("## Les départements\n")
    for d in DEPARTEMENTS:
        miens = [l for l in lignes if l["dept"] == d]
        ins = [l for l in miens if est_installe(l)]
        att = [l for l in miens if est_en_attente(l)]
        rej = [l for l in miens if l["statut"].startswith("rejeté")]
        b = BLOCS[d]
        out.append(f"### {d} (installés {len(ins)}, à évaluer ou en attente {len(att)}, rejetés {len(rej)})\n")
        out.append(f"- **Responsable** : {b['resp']}")
        out.append(f"- **Appui** : {b['appui']}")
        out.append(f"- **Règle** : {b['regle']}\n")
        out.append("**Installés**\n")
        if ins:
            for l in ins:
                out.append(f"- {l['id']} {court(l['nom'])} ({l['statut']})")
        else:
            out.append("- aucun pour l'instant")
        out.append("")
        out.append("**À évaluer, en attente ou recommandé**\n")
        if att:
            for l in att:
                out.append(f"- {l['id']} {court(l['nom'])} ({l['statut']})")
        else:
            out.append("- rien")
        out.append("")
    return "\n".join(out) + "\n"


def date_actuelle():
    if ORGANISATION.exists():
        m = re.search(r"Mis à jour le (\d{2}/\d{2}/\d{4})", ORGANISATION.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    sys.exit("aucune date connue : donner --date JJ/MM/AAAA")


def main():
    p = argparse.ArgumentParser(description="Fabrique gorosei/organisation.md à partir du registre.")
    p.add_argument("--date", help="date à écrire en tête, au format JJ/MM/AAAA")
    p.add_argument("--verifier", action="store_true", help="n'écrit rien ; code 1 si le fichier n'est plus à jour")
    a = p.parse_args()
    if a.date and not re.fullmatch(r"\d{2}/\d{2}/\d{4}", a.date):
        sys.exit("date attendue au format JJ/MM/AAAA")
    texte = fabriquer(lire_registre(), a.date or date_actuelle())
    if a.verifier:
        actuel = ORGANISATION.read_text(encoding="utf-8") if ORGANISATION.exists() else ""
        if actuel != texte:
            print("organisation.md n'est plus à jour : relancer sans --verifier")
            sys.exit(1)
        print("organisation.md est à jour")
        return
    ORGANISATION.write_text(texte, encoding="utf-8")
    print(f"organisation.md écrit ({texte.count(chr(10))} lignes)")


if __name__ == "__main__":
    main()
