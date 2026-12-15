---
name: remotion-motion
description: Écrit des animations abstraites en code Remotion (titres animés, particules, lumière, typographie, transitions) rendues en vidéo MP4. À utiliser quand le fondateur demande une motion graphique faite en code. Jamais de produit réaliste fabriqué en code.
---

# Motion graphique en code (Remotion)

Ce skill fait écrire du code React avec Remotion pour des animations abstraites. Il a été écrit par le Gorosei, sans copier le texte d'un tiers (voir SOURCE.md).

## Règles du Gorosei

1. Réalisme 3D d'abord : ne jamais fabriquer en code un produit, un objet ou une personne d'aspect réaliste. Réservé à l'abstrait : particules, lumière, typographie, formes simples, transitions. Pour un visuel produit, la source est Higgsfield (généré par le fondateur sur son téléphone), les photos du client, ou Blender plus tard.
2. Rien n'est installé, lancé ou publié sans l'accord du fondateur. Les commandes ci-dessous sont à proposer au fondateur, pas à exécuter.
3. Licence : le dépôt officiel remotion-dev/skills ne contient pas de fichier LICENSE, et la licence de Remotion n'est pas standard. Avant tout usage commercial, le fondateur vérifie la licence sur remotion.dev. Ne jamais acheter de licence ni ouvrir de paiement sans accord explicite.
4. Vérifier chaque nom d'API ci-dessous dans la documentation officielle (remotion.dev) avant de livrer le code, car les versions changent.

## Démarrage (à proposer)

- Créer un projet : `npx create-video@latest`
- Prévisualiser : `npx remotion studio`
- Rendre une vidéo : `npx remotion render <point d'entrée> <id de la composition> out/<nom>.mp4`

Le rendu MP4 se lance seulement sur demande du fondateur.

## Structure

- Un composant racine qui déclare chaque `<Composition>` avec `id`, `component`, `durationInFrames`, `fps`, `width` et `height`.
- Un point d'entrée enregistré avec `registerRoot`.
- Format vertical pour les Reels : 1080 x 1920. Cadence de 30 images par seconde, à confirmer selon le besoin.

## Outils courants

- `useCurrentFrame()` : numéro de l'image en cours.
- `useVideoConfig()` : fps, largeur, hauteur, durée.
- `interpolate(frame, [entrée], [sortie], options)` : transition entre deux valeurs. Borner avec `extrapolateLeft: "clamp"` et `extrapolateRight: "clamp"`.
- `spring({ frame, fps })` : mouvement à ressort.
- `<Sequence from={...} durationInFrames={...}>` : découper en scènes.
- `<AbsoluteFill>` : calque plein écran.

## Coût et étape payante

- Gratuit limité : gratuit pour les particuliers et les équipes d'au plus 3 personnes (https://www.remotion.dev/docs/license/pricing).
- Étape payante, à ne lancer qu'avec l'accord du fondateur : au-delà de 3 personnes, la licence Creators coûte 25 $ par mois et par siège. Le tarif par rendu (0,01 $ par rendu, minimum 100 $ par mois) concerne l'offre Automators, c'est-à-dire l'automatisation. L'offre Entreprise commence à 500 $ par mois. La page indique « $ » sans code de devise.
- Le coût d'un rendu dans le cloud n'est pas indiqué par la source : ne pas l'utiliser sans chiffre vérifié.
- Ne jamais acheter de licence ni ouvrir de paiement sans accord explicite du fondateur.

## Livraison

Donner au fondateur : le code des fichiers, la commande de rendu, la durée et le format, et les points à vérifier. Ne rien publier.
