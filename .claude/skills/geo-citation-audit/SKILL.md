---
name: geo-citation-audit
description: "Audite à la main la capacité d'un site à être cité par ChatGPT, Perplexity et les aperçus IA (accès des robots, données structurées, passages citables, identité de marque) et propose un plan d'action, sans outil payant ni connexion. Use when le fondateur veut être cité par les IA, ou qu'un client demande pourquoi sa marque n'apparaît pas dans les réponses des IA."
---

# Audit de citabilité par les IA

Limite annoncée : aucune méthode ne garantit une citation. Ce skill donne une grille de contrôle et un protocole de test manuel.

## 1. Accès des robots (fichier robots.txt)
- Vérifier que le fichier robots.txt ne bloque pas les robots d'exploration des moteurs de recherche et des IA. Les noms de robots changent : les confirmer sur la documentation de chaque éditeur avant de conclure (« à vérifier »).
- Vérifier que les pages importantes répondent sans blocage ni boucle de redirection.

## 2. Identité de marque
- Même nom, même adresse et même téléphone sur le site, la fiche Google et les annuaires publics.
- Une page « à propos » qui dit qui fait quoi, depuis quand, dans quelle ville. Nommer des personnes seulement si le client accepte de les publier.

## 3. Données structurées
- Balisage JSON-LD cohérent avec ce qui est visible sur la page (Organization, LocalBusiness, Service, Article).
- FAQPage seulement si les questions et réponses sont réellement affichées sur la page.

## 4. Passages citables
- Une réponse directe en tête de section, en deux ou trois phrases.
- Chaque chiffre ou fait a sa source et sa date. Sans source : « à vérifier » ou retiré.
- Titres formulés comme les questions des acheteurs.

## 5. Fichier llms.txt (facultatif)
- Présent ou non, avec la liste des pages utiles. Ce n'est pas une garantie de citation.

## 6. Protocole de test manuel (fait par le fondateur, sur son téléphone)
1. Écrire dix questions qu'un acheteur du client poserait (par exemple : « meilleur fleuriste à [ville] avec livraison »).
2. Poser chaque question dans la version gratuite de ChatGPT et de Perplexity, sans connecter de compte au nom de la marque.
3. Noter : la marque est-elle citée ? Quelles sources sont citées ? Quel concurrent apparaît à sa place ?
4. Refaire le test chaque mois, dans un tableau daté.
Aucune automatisation. Claude ne crée aucun compte.

## 7. Résultat
- La grille des six points ci-dessus, chacun en « conforme », « à corriger » ou « à vérifier », avec la preuve.
- Un plan d'action de cinq actions au maximum, dans l'ordre.
- Le tableau du protocole de test, à remplir.
