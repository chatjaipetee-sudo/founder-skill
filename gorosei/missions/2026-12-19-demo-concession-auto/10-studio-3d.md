# Studio 3D : démo vidéo pour concessions automobiles (19/12/2026)

Département : Studio 3D. Mission : une présentation réaliste de 15 secondes,
format vertical 9:16, en trois plans de 5 secondes.

Ce fichier contient seulement du texte. Aucun rendu n'a été lancé. Rien n'a été
envoyé, publié ni acheté. Le visuel sera généré par vous, dans Higgsfield, sur
votre téléphone.

## 1. En bref

1. Trois plans de 5 secondes : l'arrivée, les détails, l'intérieur.
2. Une seule voiture générique, sans marque, sans logo, sans plaque.
3. Un seul décor : un showroom moderne et vide, la nuit, lumière douce.
4. Pour chaque plan : un prompt en anglais à coller, et sa traduction.
5. Plan B : les vraies photos d'une concession, avec son accord écrit.

## 2. Règles de cette démo

- **Aucune marque réelle.** Pas de logo, pas de calandre reconnaissable, pas de
  nom de modèle. Une berline sportive générique.
- **Aucune concession réelle nommée.** Le décor est un showroom inventé et
  anonyme. Il ne doit pas ressembler à un lieu connu.
- **Rien d'inventé côté client.** Cette vidéo est une démo de savoir-faire. Elle
  ne montre pas le stock d'une vraie concession. Si on la montre à un prospect, on
  le dit : « exemple généré par IA, véhicule fictif ».
- **Réalisme d'abord** (règle 9 de la passation). Aucune voiture fabriquée en
  code. Le visuel vient de Higgsfield ou des vraies photos du client.
- **Pas de texte dans l'image.** Le texte (nom de la concession, prix, bouton)
  s'ajoute ensuite dans la page web, jamais dans la vidéo générée.

## 3. Réglages dans l'application

Les fiches du dépôt (fiche du 16/12 sur Higgsfield et ligne G-020 du registre)
disent seulement ceci : Higgsfield fait des vidéos et images photoréalistes, de
l'image vers la vidéo, avec des mouvements de caméra, sur le web et sur mobile.
Le prix du forfait n'est pas confirmé (59 $ ou 49 $ par mois selon les sources).

Tout le reste est **à vérifier dans l'application** :

| Réglage | Ce qu'il faut choisir | Statut |
| --- | --- | --- |
| Format | Vertical 9:16 | à vérifier dans l'application |
| Durée par plan | 5 secondes | à vérifier dans l'application |
| Mode | Image vers vidéo de préférence (meilleure continuité), sinon texte vers vidéo | à vérifier dans l'application |
| Modèle vidéo | Le plus réaliste proposé | à vérifier dans l'application |
| Préréglage de mouvement de caméra | Celui qui correspond au plan (voir chaque plan) | à vérifier dans l'application |
| Champ « à éviter » (negative prompt) | Coller la liste « Avoid » de chaque plan | à vérifier dans l'application : s'il n'existe pas, laisser la phrase « Avoid » à la fin du prompt |
| Qualité ou résolution | La plus haute disponible | à vérifier dans l'application |
| Coût en crédits par vidéo | Inconnu | à vérifier dans l'application avant de lancer |

Conseil : regardez le coût en crédits avant chaque génération. Commencez par un
seul essai du plan 1.

## 4. La méthode, étape par étape

1. Générez d'abord **une image fixe** de la voiture dans le showroom (prompt
   « image de référence » ci-dessous). Gardez la meilleure.
2. Utilisez cette même image comme point de départ des trois plans, en mode
   image vers vidéo, si l'application le permet. C'est la meilleure façon de
   garder la même voiture, la même couleur et la même lumière.
3. Générez le plan 1. Vérifiez la liste de contrôle (section 8).
4. Si le plan 1 est bon, faites le plan 2, puis le plan 3.
5. Envoyez-nous les trois vidéos. Le Studio les assemble dans la page.

## 5. Image de référence (à générer en premier)

**Prompt à coller (anglais)**

```
Photorealistic vertical 9:16 photo of a generic modern four-door sport sedan,
no badge, no logo, no emblem, plain smooth grille, no license plate, parked at
a three-quarter front angle in an empty minimalist car showroom at night.
Deep metallic midnight blue paint with fine metallic flake, glossy clear coat,
crisp reflections of long linear ceiling lights along the body. Dark multi-spoke
alloy wheels with brushed finish, visible brake calipers. Polished light grey
concrete floor with soft reflections, large glass wall behind with blurred city
lights. Soft key light from above, cool rim light, gentle haze. Shot on a full
frame camera, 50mm lens, f/4, eye level slightly low, ultra realistic, natural
color grading.
Avoid: any logo, brand emblem, readable text, letters, numbers, license plate,
watermark, people, distorted wheels, warped body panels, extra doors, melted
reflections, cartoon look, CGI plastic look.
```

**Traduction française**

Photo photoréaliste verticale 9:16 d'une berline sportive moderne générique à
quatre portes, sans badge, sans logo, sans emblème, calandre lisse et simple,
sans plaque, garée de trois quarts avant dans un showroom minimaliste vide, la
nuit. Peinture bleu nuit métallisée profonde avec de fines paillettes, vernis
brillant, reflets nets des longues lampes linéaires du plafond sur la
carrosserie. Jantes alliage sombres à rayons multiples, finition brossée, étriers
de frein visibles. Sol en béton gris clair poli avec reflets doux, grande baie
vitrée derrière avec lumières de ville floues. Lumière principale douce venant
du haut, lumière de contour froide, légère brume. Prise avec un appareil plein
format, objectif 50 mm, f/4, à hauteur d'oeil un peu basse, ultra réaliste,
étalonnage naturel.
À éviter : tout logo, emblème de marque, texte lisible, lettres, chiffres, plaque
d'immatriculation, filigrane, personnes, roues déformées, carrosserie tordue,
portes en trop, reflets fondus, aspect dessin animé, aspect plastique de synthèse.

## 6. Les trois plans

### Plan 1 (0 à 5 s) : l'arrivée, vue d'ensemble

- **Cadrage** : plan large, voiture entière de trois quarts avant.
- **Objectif** : 35 mm, à hauteur de hanche.
- **Mouvement** : travelling lent en arc (orbite) de gauche à droite, avec une
  légère avancée. Vitesse constante, sans à-coup.
- **Lumière** : showroom de nuit, lampes linéaires au plafond, contour froid.
- **But** : montrer la silhouette et la peinture.

**Prompt à coller (anglais)**

```
Photorealistic vertical 9:16 cinematic shot, 5 seconds. A generic modern sport
sedan with no badge, no logo and no license plate stands in an empty minimalist
showroom at night. Wide shot, full car visible at a three-quarter front angle,
35mm lens at hip height. The camera performs a slow, smooth orbit from left to
right while gently pushing in, constant speed, stabilized like a gimbal.
Deep metallic midnight blue paint, fine metallic flake, glossy clear coat,
long linear ceiling lights sliding across the body as the camera moves. Dark
brushed multi-spoke alloy wheels, tires stay perfectly round. Polished light
grey concrete floor with soft reflections, glass wall with blurred city lights
behind. Soft overhead key light, cool rim light, light haze. Ultra realistic,
natural color grading, shallow depth of field.
Avoid: logo, emblem, readable text, letters, numbers, license plate, watermark,
people, car changing shape, wheels deforming or spinning, warped panels,
flickering reflections, sudden camera jumps, cartoon or CGI look.
```

**Traduction française**

Plan cinéma photoréaliste vertical 9:16, 5 secondes. Une berline sportive
moderne générique, sans badge, sans logo et sans plaque, se tient dans un
showroom minimaliste vide, la nuit. Plan large, voiture entière de trois quarts
avant, objectif 35 mm à hauteur de hanche. La caméra fait une orbite lente et
fluide de gauche à droite en avançant doucement, vitesse constante, stabilisée
comme sur un gimbal. Peinture bleu nuit métallisée profonde, fines paillettes,
vernis brillant, les lampes linéaires du plafond glissent sur la carrosserie
pendant le mouvement. Jantes alliage sombres brossées à rayons multiples, pneus
parfaitement ronds. Sol en béton gris clair poli avec reflets doux, baie vitrée
avec lumières de ville floues derrière. Lumière douce du haut, contour froid,
légère brume. Ultra réaliste, étalonnage naturel, faible profondeur de champ.
À éviter : logo, emblème, texte lisible, lettres, chiffres, plaque, filigrane,
personnes, voiture qui change de forme, roues qui se déforment ou tournent,
carrosserie tordue, reflets qui clignotent, sauts de caméra, aspect dessin
animé ou image de synthèse.

### Plan 2 (5 à 10 s) : les détails, peinture et jante

- **Cadrage** : gros plan sur l'aile avant et la jante, puis la ligne de
  caisse.
- **Objectif** : 85 mm, proche du sol.
- **Mouvement** : travelling latéral lent le long de la voiture, de l'avant vers
  la portière, avec une légère montée.
- **Lumière** : la même. Un reflet de lampe linéaire traverse la peinture.
- **But** : montrer la qualité de la peinture, des reflets et des jantes.

**Prompt à coller (anglais)**

```
Photorealistic vertical 9:16 cinematic close-up, 5 seconds, same car and same
showroom as before: generic modern sport sedan, no badge, no logo, deep metallic
midnight blue paint. 85mm lens close to the floor. The camera slides slowly and
smoothly sideways along the car, from the front wheel toward the front door,
rising slightly, constant speed. In focus: the dark brushed multi-spoke alloy
wheel, the brake caliper, the tire sidewall without any lettering, then the
sculpted shoulder line of the body. A long linear ceiling light reflection
travels across the metallic paint, revealing the fine flake and the deep glossy
clear coat. Polished concrete floor reflecting the wheel. Night showroom, soft
overhead light, cool rim light. Ultra realistic, macro detail, shallow depth of
field, natural color grading.
Avoid: logo on the wheel center cap, brand emblem, readable text, tire
lettering, numbers, license plate, watermark, people, wheel rotating or
deforming, extra spokes appearing, warped body, flickering reflections, cartoon
or CGI look.
```

**Traduction française**

Gros plan cinéma photoréaliste vertical 9:16, 5 secondes, même voiture et même
showroom qu'avant : berline sportive moderne générique, sans badge, sans logo,
peinture bleu nuit métallisée profonde. Objectif 85 mm proche du sol. La caméra
glisse lentement et en douceur sur le côté, de la roue avant vers la portière
avant, en montant un peu, vitesse constante. Net : la jante alliage sombre
brossée à rayons multiples, l'étrier de frein, le flanc du pneu sans aucune
inscription, puis la ligne d'épaule sculptée de la carrosserie. Un long reflet
de lampe du plafond traverse la peinture métallisée et révèle les fines
paillettes et le vernis profond et brillant. Le sol en béton poli reflète la
roue. Showroom de nuit, lumière douce du haut, contour froid. Ultra réaliste,
détail macro, faible profondeur de champ, étalonnage naturel.
À éviter : logo au centre de la jante, emblème de marque, texte lisible,
inscriptions sur le pneu, chiffres, plaque, filigrane, personnes, roue qui
tourne ou se déforme, rayons qui apparaissent, carrosserie tordue, reflets qui
clignotent, aspect dessin animé ou image de synthèse.

### Plan 3 (10 à 15 s) : l'intérieur, cuir et volant

- **Cadrage** : intérieur vu depuis la portière conducteur ouverte : siège,
  volant, console.
- **Objectif** : 24 mm, à hauteur du siège.
- **Mouvement** : avancée lente (dolly in) vers le siège conducteur, avec une
  légère rotation vers le volant. Fin du plan stable, pour poser le texte de la
  page.
- **Lumière** : lumière chaude et douce dans l'habitacle, showroom froid dehors.
- **But** : montrer le cuir, les coutures et la finition.

**Prompt à coller (anglais)**

```
Photorealistic vertical 9:16 cinematic interior shot, 5 seconds, same generic
modern sport sedan, no badge, no logo. View through the open driver door, 24mm
lens at seat height. The camera slowly dollies in toward the driver seat and
gently pans toward the steering wheel, smooth and stabilized, ending on a calm,
steady frame. Cognac brown leather seats with fine perforation and precise
contrast stitching, soft natural leather grain, matte dark trim, brushed
aluminium details, plain steering wheel with no emblem in the center, dark
screens that are switched off. Warm soft interior light, cool night showroom
light visible through the windows, subtle reflections on the glass. Ultra
realistic, natural color grading, shallow depth of field.
Avoid: any logo or emblem on the steering wheel, readable text, letters,
numbers, screen content, buttons with symbols, license plate, watermark,
people, hands, warped steering wheel, melted seats, extra pedals, cartoon or
CGI look.
```

**Traduction française**

Plan cinéma photoréaliste d'intérieur, vertical 9:16, 5 secondes, même berline
sportive moderne générique, sans badge, sans logo. Vue par la portière
conducteur ouverte, objectif 24 mm à hauteur du siège. La caméra avance
lentement vers le siège conducteur et pivote doucement vers le volant, de façon
fluide et stabilisée, et finit sur une image calme et fixe. Sièges en cuir
cognac finement perforés avec coutures contrastées précises, grain de cuir
naturel et doux, garnitures sombres mates, détails en aluminium brossé, volant
simple sans emblème au centre, écrans sombres éteints. Lumière intérieure chaude
et douce, lumière froide du showroom de nuit visible par les vitres, légers
reflets sur le verre. Ultra réaliste, étalonnage naturel, faible profondeur de
champ.
À éviter : tout logo ou emblème sur le volant, texte lisible, lettres, chiffres,
contenu d'écran, boutons avec symboles, plaque, filigrane, personnes, mains,
volant tordu, sièges fondus, pédales en trop, aspect dessin animé ou image de
synthèse.

## 7. Continuité entre les plans

- **Même voiture partout** : berline sportive générique, bleu nuit métallisé,
  jantes sombres brossées, cuir cognac. Ne changez aucun de ces mots d'un prompt
  à l'autre.
- **Même décor et même lumière** : showroom vide de nuit, lampes linéaires au
  plafond, sol en béton poli, baie vitrée avec ville floue.
- **Même image de départ** si l'application accepte l'image vers vidéo (à
  vérifier dans l'application).
- **Même sens de mouvement** : plan 1 de gauche à droite, plan 2 de l'avant vers
  la portière (même sens), plan 3 vers l'intérieur. L'oeil suit un trajet
  continu : de loin, puis de près, puis dedans.
- **Raccords** : le plan 1 finit plus près de l'avant, le plan 2 commence sur la
  roue avant. Le plan 2 finit vers la portière, le plan 3 commence par la
  portière ouverte.
- **Pas de musique ni de texte dans la vidéo générée.** Le Studio ajoute le texte
  dans la page. Une musique, si vous en voulez une, doit être libre de droits
  (à choisir plus tard).
- **Si une couleur ou une jante change entre deux plans** : régénérez le plan
  fautif, ne le gardez pas.

## 8. Liste de contrôle avant de garder un plan

1. Aucun logo, aucun emblème, aucun texte lisible, aucune plaque.
2. Les roues restent rondes et ne se déforment pas.
3. La carrosserie ne change pas de forme pendant le mouvement.
4. Les reflets glissent sans clignoter.
5. La couleur et les jantes sont les mêmes que dans les autres plans.
6. Le mouvement est lent et régulier, sans saut.
7. La voiture ne ressemble pas à un modèle connu d'une vraie marque. En cas de
   doute, régénérez.

## 9. Plan B : les vraies photos d'une concession

À utiliser si Higgsfield ne donne pas un résultat assez réaliste, ou pour une
maquette faite pour un prospect précis.

1. **Accord écrit d'abord.** La concession accepte par écrit (email suffit)
   qu'on utilise ses photos pour une maquette privée. Sans cet accord, on ne
   touche à rien.
2. **Ses photos seulement.** Photos fournies par la concession, ou prises par
   elle. Pas de photos copiées sur un site ou un réseau social.
3. **Marques et plaques.** Les véhicules d'une concession portent des marques.
   La maquette reste privée. Les plaques doivent être floutées ou absentes. Pour
   une publication, il faut l'accord de la concession et vérifier ses droits
   d'usage des marques (à vérifier avec elle).
4. **Même découpage.** Plan large de trois quarts avant, gros plan jante et
   peinture, intérieur cuir. On demande ces trois angles à la concession.
5. **Mouvement.** Plus tard, un mouvement de caméra Higgsfield sur une vraie
   photo est possible, seulement si la voiture reste exactement la vraie, et avec
   l'accord du client (même règle que pour les fleuristes, playbook offre).
6. **Intégration.** Séquence d'images pilotée par le défilement dans la page,
   façon pages produit Apple (règle 9 de la passation).
7. **Mention.** La maquette reste privée et n'est jamais publiée sans accord.

## 10. Ce que le Studio fera ensuite

- Quand vous aurez les trois vidéos : les intégrer dans une page de démo privée,
  avec le texte posé par-dessus.
- Rien n'est publié sans votre accord explicite.

## 11. Non vérifié

- Tous les réglages de Higgsfield (format 9:16, durée 5 s, image vers vidéo,
  champ « à éviter », préréglages de caméra, qualité) : à vérifier dans
  l'application.
- Le coût en crédits d'une vidéo et le prix du forfait (59 $ ou 49 $ par mois
  selon les sources) : à confirmer dans l'application ou sur la facture.
- La qualité réelle du rendu de ces prompts : aucun essai n'a été fait.
- Le fait que la voiture générée ne ressemble à aucun modèle réel : à juger à
  l'oeil à chaque génération.
- Les droits d'usage des marques par une concession (plan B) : à vérifier avec
  elle.
- Tout ce qui concerne le serveur Debian : Non vérifié (serveur). Cette mission
  n'en a pas besoin.
