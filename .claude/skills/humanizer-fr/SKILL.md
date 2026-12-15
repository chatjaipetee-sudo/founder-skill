---
name: humanizer-fr
description: "Enlève les marques d'écriture produite par une IA dans un texte français (emails, messages, pages) sans changer les faits. Use when un texte, surtout un email de prospection ou une séquence de Harvey, sonne généré, ou quand le fondateur demande de le rendre plus naturel, plus humain ou plus simple."
---

# Humaniser un texte français

Objectif : réécrire pour qu'un lecteur ne reconnaisse pas une rédaction automatique, sans rien inventer ni retirer ce qui est obligatoire.

## Ce qui ne change jamais
- Les faits, chiffres, dates, prix, noms de commerces et noms propres.
- Les espaces réservés comme [Prénom] ou [Téléphone] : on les garde tels quels.
- La ligne de désinscription, mot pour mot : « Pour ne plus recevoir de message de ma part, répondez simplement « stop ». » (règle 2 du CLAUDE.md).
- L'identité de l'expéditeur.
- Aucun point d'exclamation dans un message de prospection (PASSATION, règle 12).

## Marques à repérer et corriger
1. Ouvertures creuses : « J'espère que ce message vous trouve bien », « Je me permets de », « En tant que passionné de ».
2. Compliments vagues sans fait vérifiable : « votre site est magnifique », « un travail remarquable ». Remplacer par un fait public et sourcé, ou supprimer.
3. Mots de renfort : « crucial », « essentiel », « révolutionnaire », « incroyable », « à l'ère de », « dans un monde où ».
4. Triplets systématiques : trois adjectifs ou trois bénéfices alignés par réflexe. Garder ce qui sert.
5. Construction « ce n'est pas X, c'est Y » répétée d'un paragraphe à l'autre.
6. Conclusions de remplissage : « En résumé », « Au final », « N'hésitez pas à me contacter pour en discuter ».
7. Tirets longs en série, gras répétés, listes à puces là où une phrase suffit.
8. Précautions en chaîne : « il semble que », « il pourrait être intéressant de ».
9. Questions rhétoriques d'accroche : « Et si je vous disais que... ? ».

## Méthode
1. Lire le texte en entier et noter les marques trouvées (citation ou ligne).
2. Réécrire phrase par phrase : phrases courtes, un verbe concret, un seul message par paragraphe.
3. Vérifier chaque fait. Sans source publique indiquée : « à vérifier » ou retirer (règle 5 du CLAUDE.md).
4. Relire à voix haute. Une phrase qu'une personne ne dirait pas est à reprendre.

## Format de réponse
- Le texte réécrit, prêt à coller.
- Trois à six changements principaux, une phrase chacun.
- Une ligne « À vérifier : ... » s'il reste un fait non sourcé.

## Limites
- Ce skill corrige la forme. Il n'ajoute aucun argument commercial : pour une séquence, utiliser /harvey.
- Il n'envoie rien. Le fondateur relit et envoie lui-même (règle 1 du CLAUDE.md).
