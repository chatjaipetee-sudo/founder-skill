---
name: google-ads-plan
description: Prépare et relit des campagnes Google Ads (recherche, mots-clés, budget, annonces) en brouillon à partir d'exports fournis. Aucune connexion au compte Google Ads, aucune dépense, aucune publication. À utiliser pour planifier ou relire une campagne Google Ads.
---

# Campagnes Google Ads en brouillon (sans connexion)

## Règles du Gorosei

1. Connexion non activée par règle : le connecteur officiel googleads/google-ads-mcp demande un compte Google Ads et un jeton développeur. Il n'est pas configuré, et aucune clé ni aucun compte n'est demandé à ce stade.
2. Aucune dépense réelle sans client et budget validés (registre G-061).
3. Aucune modification de campagne, aucune publication.
4. Aucun chiffre inventé. Les volumes de recherche et les coûts par mot-clé sont à vérifier dans l'outil du client.

## Relecture d'un export

- Mots-clés négatifs : termes qui déclenchent des clics sans conversion.
- Type de correspondance : trop large ou trop étroit.
- Enchères et budget : campagne limitée par le budget ou par l'enchère.
- Annonces : au moins deux ou trois annonces par groupe, messages distincts.
- Pages d'arrivée : même promesse que l'annonce.

## Brief de campagne (brouillon)

Objectif unique, zone, groupes de mots-clés proposés (à vérifier dans l'outil), budget journalier proposé comme hypothèse, trois annonces, critères d'arrêt. Le fondateur lance la campagne lui-même, après validation du client.

## Coût et étape payante

- Ce skill est gratuit : il ne se connecte à rien.
- Serveur officiel googleads/google-ads-mcp : logiciel libre (Apache-2.0). À installer seulement avec accord.
- API Google Ads : frais non précisés par la page officielle des niveaux d'accès (https://developers.google.com/google-ads/api/docs/access-levels), à vérifier. Volumes : 15 000 opérations par jour au niveau Basic, 2 880 par jour en production au niveau Explorer, illimité au niveau Standard (limites propres à chaque service).
- Étape payante : la dépense publicitaire, jamais sans client et budget validés (registre G-061).

## Origine

Écrit par le Gorosei. Référence fonctionnelle : le connecteur officiel googleads/google-ads-mcp (éditeur Google Ads Developer Relations selon PyPI). Aucun texte copié.
