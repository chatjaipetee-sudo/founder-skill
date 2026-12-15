---
name: twenty-crm
description: Suivre les prospects et clients de Maison Vitura dans un CRM open source (Twenty) : fiches, étapes, relances et exports. A utiliser quand la liste dépasse la boîte de Harvey ou quand le fondateur veut un suivi de pipeline. N'envoie rien et ne se connecte à aucun compte.
---

# Suivi des prospects dans Twenty

Skill écrit par Gorosei. Il tient le suivi commercial. Il n'envoie aucun message : le fondateur envoie lui-même, un par un, 2 ou 3 messages par jour au plus.

## Quand l'utiliser
- La liste de prospects dépasse ce que la boîte de Harvey peut suivre (une cinquantaine de contacts environ).
- Le fondateur demande un tableau de suivi, les relances à faire ou l'état d'un pipeline.

## Coût (à lire avant toute action)
- Gratuit : héberger Twenty soi-même (le cœur open source est gratuit, selon twenty.com/pricing).
- Étape payante : le compte cloud Twenty Cloud Pro, à 9 $ par utilisateur et par mois en facturation annuelle, avec un essai de 30 jours (twenty.com/pricing). Ne jamais créer ce compte sans accord écrit du fondateur.

## Fiche type (un enregistrement par commerce)
- Nom commercial, ville, niche.
- Site ou page professionnelle, et l'adresse générique publiée par le commerce lui-même. Jamais d'adresse personnelle ni d'adresse devinée (règle 2 de CLAUDE.md).
- Source publique (URL) pour chaque fait cité.
- Étape : À vérifier, Brouillon prêt, Envoyé par le fondateur, Réponse reçue, Arrêt demandé.
- Date de la prochaine action, et une note libre.

## Règles
1. Si un contact répond « stop », passer tout de suite à « Arrêt demandé ». Aucune relance ensuite.
2. Aucun enregistrement n'est supprimé sans confirmation explicite du fondateur (règle 11).
3. Aucun chiffre n'est inventé. Un fait sans source est marqué « à vérifier ».
4. Import : préparer un fichier CSV à partir de la liste de prospection, puis l'importer dans Twenty depuis l'interface. Les étapes sont dans la documentation officielle (docs.twenty.com). Claude ne modifie le CRM que sur demande du fondateur.

## Accès par clé (non activé)
Si une intégration par API devient nécessaire, le fondateur crée lui-même une clé dans son espace Twenty et la saisit uniquement dans le formulaire sécurisé de la session. Jamais dans le chat, jamais dans un fichier du dépôt.

## Origine
Écrit par Gorosei, inspiré de la présentation publique de Twenty (dépôt officiel twentyhq/twenty). Ce dépôt est sous licence AGPLv3, non compatible avec la règle de licence du projet : rien n'a été copié.
