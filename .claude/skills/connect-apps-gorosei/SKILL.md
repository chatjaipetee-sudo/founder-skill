---
name: connect-apps-gorosei
description: Décider si Claude peut agir dans une application tierce (Gmail, Slack, GitHub, Notion et autres) via un service d'intégration. Par défaut : aucune connexion de compte, aucun envoi. A utiliser quand le fondateur demande de relier une application externe.
---

# Relier une application externe

Skill écrit par Gorosei.

## Principe
- Connecter un compte à un service tiers demande un accord explicite, au cas par cas (règle 4 de CLAUDE.md, décision de la passation, section 3).
- Envoyer un message, publier, payer ou supprimer reste au fondateur, à la main.

## Procédure
1. Nommer l'application, le compte concerné et l'action exacte.
2. Dire précisément ce que Claude lirait et ce qu'il écrirait.
3. Poser une seule question : accord pour ce compte et cette action ?
4. Si oui, le fondateur branche lui-même le connecteur officiel dans l'interface. Claude ne demande jamais de mot de passe ni de clé dans le chat.
5. Commencer par la lecture seule. Toute écriture fait l'objet d'un accord séparé.
6. Noter dans la passation ce qui a été branché, et à quelle date.

## Interdit sans accord écrit
Envoyer, publier, payer, supprimer, ou utiliser une boîte mail ou un compte du fondateur.

## Coût
- Service d'intégration Composio : plan gratuit de 10 000 appels d'outils par mois, sans carte bancaire (composio.dev/pricing).
- Étape payante : le plan Standard, annoncé à 18 $ par siège et par mois (indiqué « bientôt disponible »). Ne pas l'activer sans accord.

## Origine
Écrit par Gorosei. Le dépôt officiel ComposioHQ/awesome-claude-skills n'a pas de fichier LICENSE à la racine (le README annonce Apache-2.0) : ses skills ne sont donc pas copiés.
