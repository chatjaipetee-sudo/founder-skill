---
name: conseil-des-cinq
description: >-
  Soumet une décision à cinq conseillers aux points de vue différents, joués par des sous-agents Claude, puis à un président qui tranche et résume les désaccords. À utiliser quand le fondateur hésite entre plusieurs options ou veut une contre-expertise avant de décider. Claude seul : aucun autre fournisseur d'IA, aucune clé, aucun appel réseau. La décision reste au fondateur.
---

# Conseil des cinq

Version écrite par nous (Gorosei), en réponse aux demandes G-035 et G-036. Elle reprend seulement l'idée générale d'un conseil de plusieurs avis. Aucun texte n'est copié d'un dépôt tiers.

## Règles

- Seulement des sous-agents Claude. Aucun autre fournisseur d'IA, aucune clé d'API, aucun appel réseau, aucun outil de recherche web pour les conseillers ni pour le président.
- Chaque conseiller répond seul, à partir du même brief. Les conseillers ne voient pas les réponses des autres.
- Aucun fait inventé. Un fait que le fondateur n'a pas fourni est marqué « à vérifier ».
- Aucun envoi, aucune publication, aucun paiement, aucune modification de fichier. Le résultat est une réponse écrite.
- Le président recommande. La décision revient au fondateur.

## Étapes

1. Reformuler la question en un bloc : décision, options (deux à quatre), échéance, contraintes connues, ce qui est irréversible. Si une information manque et bloque, la demander une seule fois.
2. Lancer les cinq conseillers en parallèle, chacun avec le même brief et son rôle :
   - Le client : ce que le client visé comprend, paie et craint. Il parle d'abord pour lui.
   - Le financier : coût, marge, trésorerie, délai de retour. Sans chiffre sourcé, il écrit « à vérifier ».
   - Le concurrent : ce que ferait un concurrent sérieux, et où l'option se fait battre.
   - Le sceptique : pourquoi l'option échouerait, et quelles hypothèses sont fragiles.
   - L'exécutant : faisabilité pour un fondateur seul, temps réel, dépendances, risque de surcharge.
3. Chaque conseiller rend au plus 120 mots : une recommandation (une seule option), trois raisons, le risque principal, ce qu'il faudrait vérifier.
4. Lancer le président (un sous-agent) avec les cinq réponses. Il rend : la recommandation, les points d'accord, les désaccords (qui pense quoi), le premier pas (une seule action cette semaine), les conditions qui feraient changer d'avis, et la liste « à vérifier ».
5. Présenter le résultat au fondateur en moins de 250 mots, avec la décision à prendre en une phrase.

## Coût

Gratuit : aucun service tiers. Seule dépense : la consommation de jetons Claude, soit six sous-agents par conseil. Ne pas lancer de conseil pour une décision mineure.
