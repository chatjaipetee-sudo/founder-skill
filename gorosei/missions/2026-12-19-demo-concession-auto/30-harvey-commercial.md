# Démo concession auto : le commercial (Harvey)

Statut : Brouillon. Rien n'a été envoyé.

Écrit le 19/12/2026 par Harvey, directeur commercial du Gorosei. Aucun
prospect réel n'est choisi. Ce fichier contient un modèle de courriel J0,
une proposition commerciale d'une page et un argumentaire avec 5
objections. Vous relisez, vous choisissez, vous envoyez vous-même.

Véhicule : une voiture générique, sans logo, sans marque. Aucune concession
réelle n'est nommée.

Sources lues : `CLAUDE.md`, `gorosei/organisation.md`,
`gorosei/PASSATION.md` (section 1, offre et cibles),
`.claude/skills/harvey/SKILL.md`, `gorosei/commercial/playbook-prix.md`,
`gorosei/commercial/playbook-objections.md`,
`gorosei/missions/2026-12-19-demo-concession-auto/20-marketing.md`.

## 1. En bref

1. Le modèle J0 passe la porte de contrôle : résultat exact `OK []`.
2. Le détail d'ouverture doit être vérifié sur le site de la concession,
   le jour même. Sans détail vérifié, on n'envoie pas.
3. Le premier message ne contient ni prix, ni lien de démo, ni maquette
   promise comme « déjà prête » : aucune maquette de concession n'existe
   dans `gorosei/maquettes/` (seul `akiko-usami.html` s'y trouve).
4. Prix connus dans le dépôt : plancher 500 € (votre décision du
   31/10/2026). Le reste est « à fixer par le fondateur ».
5. Rien n'est promis en chiffres : 0 client et 0 site livré à ce jour.

## 2. Le modèle de courriel J0

### 2.1 Comment le remplir

Le courriel tient en 4 phrases. Seule la phrase 2 change d'une concession à
l'autre.

1. Phrase 1, fixe : on dit tout de suite que c'est de la prospection.
2. Phrase 2, à écrire pour chaque concession : (détail vérifié sur le site
   de la concession). Un fait que vous avez vu vous-même sur leur site,
   le jour de l'envoi. Exemples de ce qu'on peut chercher : le nombre de
   photos par véhicule d'occasion, une page qui charge lentement sur
   téléphone, un stock sans vidéo, une page d'accueil sans aucune voiture.
3. Phrase 3, la pique : elle reprend le défaut de la phrase 2. Si la
   phrase 2 change, la phrase 3 change avec elle. Sans preuve, pas de
   pique : on retire la phrase 3.
4. Phrase 4, fixe : qui nous sommes, puis une seule question.

Contact : seulement l'adresse générique publiée par la concession sur son
site (par exemple une adresse « contact » ou « accueil »). Jamais
l'adresse personnelle d'un vendeur ou du gérant, jamais une adresse
devinée.

### 2.2 Exemple de corps complet

Attention : le détail de la phrase 2 est un exemple, pas un fait. Il
décrit une concession imaginaire. Avant tout envoi, remplacez-le par un
détail vérifié, et adaptez la phrase 3.

Objet : vos voitures en ligne

```
Bonjour,

C'est un message de prospection.

Sur votre site, chaque véhicule d'occasion n'a qu'une seule photo, prise sur le parking.

Je me demandais comment une concession indépendante donne envie d'une voiture avec si peu d'images.

Nous sommes l'équipe de Maison Vitura : des pages d'accueil animées, avec vos propres photos.

Seriez-vous curieux de voir une maquette, 5 minutes, jeudi ou vendredi ?

L'équipe de Maison Vitura
support.maisonvitura@gmail.com

Pour ne plus recevoir de message de ma part, répondez simplement « stop ».
```

### 2.3 Vérification des règles de Harvey

| Règle | Résultat |
| --- | --- |
| J0 de moins de 75 mots | 62 mots jusqu'à la question (compte `wc -w`, ponctuation isolée comprise). 80 avec la signature et la ligne « stop ». |
| Détail réel en ouverture | Emplacement prévu (phrase 2). Dans l'exemple, détail imaginaire à remplacer. |
| Une seule question | Oui, la dernière phrase. |
| Objet de 2 à 5 mots, minuscules, sans nom | « vos voitures en ligne » : 4 mots. |
| Pas de lien de démo, pas de prix | Oui. |
| Pas de puces, gras, tiret long, point d'exclamation | Oui, texte brut. |
| Pas d'adoucissant (« je me permets », « peut-être ») | Oui. |
| Signature et ligne « stop » | Oui. |
| Pas de « J'ai déjà préparé » | Oui : aucune maquette de concession n'existe. |

### 2.4 Résultat de la porte de contrôle

Commande lancée le 19/12/2026, depuis `gorosei/harvey`, sur le corps
ci-dessus (fichier temporaire hors du dépôt) :

```
python3 -c "...pre_send_check..." "contact@exemple.fr" "vos voitures en ligne" <fichier temporaire>
```

Résultat exact :

```
OK []
```

À relancer sur chaque version finale, une fois le détail réel écrit.

## 3. Proposition commerciale d'une page

Document à remettre après l'appel de 5 minutes, jamais dans le premier
message. Montants hors taxes. Statut TVA de Maison Vitura : à vérifier.

### Proposition : un site animé pour votre concession

Pour : (nom de la concession, après accord pour un échange)
De : L'équipe de Maison Vitura, support.maisonvitura@gmail.com

**Ce que vous voyez d'abord.** Une maquette gratuite de votre page
d'accueil, faite avec vos propres photos de véhicules et de votre
showroom. Vous la regardez. Vous ne payez rien pour la voir.

**Ce que nous construisons.**

1. Une page d'accueil animée au défilement : vos voitures, vos photos,
   des plans vidéo générés avec Higgsfield si vous le souhaitez. Aucune
   voiture fabriquée en 3D par du code. Aucun logo de constructeur sans
   votre droit de l'utiliser.
2. Pensée d'abord pour le téléphone.
3. Un bouton d'appel et un formulaire de demande d'essai ou de reprise.
4. Les bases du référencement local : titre, description, adresse.
5. Un lien vers votre stock en ligne si vous en avez déjà un. Le
   raccordement automatique à un logiciel de stock n'est pas inclus : à
   étudier au cas par cas.

**Le prix.**

| Formule | Prix | Source |
| --- | --- | --- |
| Page d'accueil animée | à partir de 500 € | Plancher fixé par le fondateur le 31/10/2026 (`PASSATION.md`, section 1) |
| Site complet | à fixer par le fondateur | La passation donne une valeur par défaut du DG (5 000 à 15 000 €), jamais validée |
| Maintenance mensuelle | à fixer par le fondateur | Valeur par défaut du DG : 150 à 500 € par mois, jamais validée |

**Le délai.** Objectif de 14 jours après réception de vos photos (valeur
par défaut de la passation, à confirmer par le fondateur). Aucune garantie
« livré ou remboursé » : elle n'a jamais été validée.

**Ce que nous ne promettons pas.** Aucun chiffre de ventes, de visites ou
de contacts. Nous n'avons encore aucun client à montrer.

**La suite.** Vous dites oui à la maquette. Nous la préparons avec vos
photos. Vous décidez ensuite, sans engagement.

## 4. Argumentaire de vente

### 4.1 L'idée en une phrase

Le gérant soigne son showroom. Son site, que ses clients regardent sur
leur téléphone, ne lui ressemble pas toujours. Nous lui montrons, avec ses
propres photos, à quoi il pourrait ressembler.

Pourquoi les concessions : elles font partie des cibles listées dans la
passation (section 1, « concessions auto et moto »). Aucune étude de
marché propre aux concessions n'existe dans le dépôt : à faire avant
d'aller plus loin.

### 4.2 Cinq objections et des réponses honnêtes

Méthode du playbook des objections : reprendre le mot exact du prospect,
commencer par « D'accord. » ou « Entendu. » sans s'excuser, ramener vers
un petit pas, finir sur une question à deux options.

**1. « On a déjà un site, fourni par le constructeur ou par notre logiciel
de stock. »**

Entendu. Un site fourni, c'est pratique, et nous ne vous demandons pas de
le quitter. Une page d'accueil animée peut s'ajouter devant, avec un lien
vers votre stock. Si votre contrat interdit de toucher au site, nous vous
le dirons franchement et nous n'irons pas plus loin. Vous préférez qu'on
regarde ça avant l'ouverture ou après la fermeture ?

(À vérifier dans chaque cas : ce que permet le contrat de la concession.
Nous ne le savons pas d'avance.)

**2. « C'est combien ? »**

C'est à partir de 500 € pour la page d'accueil. Le prix exact dépend de
ce que vous voulez y mettre : nous vous le donnons quand on regarde la
maquette ensemble. La regarder ne vous coûte rien. 5 minutes, jeudi ou
vendredi ?

**3. « Ça va vraiment me faire vendre plus de voitures ? »**

D'accord. Honnêtement, nous ne pouvons pas vous le promettre. Nous n'avons
pas encore de client concession, donc pas de chiffre à vous montrer. Ce
que nous pouvons faire : vous montrer la maquette avec vos photos, et vous
jugez vous-même si elle donne plus envie que votre page actuelle. On la
regarde jeudi ou vendredi ?

**4. « La 3D, c'est un gadget, et ça ralentit le site. »**

Gadget, je comprends le mot. Nous ne fabriquons pas de voiture en 3D par
ordinateur : nous animons vos vraies photos et des vidéos. Le poids de la
page sur téléphone se mesure. Nous le mesurerons sur la maquette, devant
vous, avant toute décision. Vous voulez qu'on fasse ce test ensemble,
5 minutes ?

(Pas de chiffre de vitesse promis : aucune mesure n'existe encore.)

**5. « Je n'ai pas le temps, et pas de photos. »**

D'accord. Vous n'avez rien à préparer pour la maquette : nous partons des
photos déjà publiées sur votre site, avec votre accord. Pour le vrai site,
il faudra vos photos, ou une séance photo (non incluse). Le premier pas
prend 5 minutes. Plutôt en début ou en fin de semaine ?

(À vérifier : l'accord écrit de la concession avant d'utiliser ses
photos, même pour une maquette.)

## 5. Ce qui reste à faire par vous

1. Choisir une concession indépendante réelle, avec une adresse de contact
   publiée sur son site.
2. Lire son site sur votre téléphone et noter un détail vrai.
3. Demander à Harvey de réécrire les phrases 2 et 3, puis de relancer la
   porte de contrôle.
4. Fixer les prix du site complet et de la maintenance pour les
   concessions.
5. Envoyer vous-même, depuis la boîte Gmail, après relecture.

## 6. Non vérifié

1. Le détail de l'exemple J0 (une photo par véhicule d'occasion) :
   imaginaire, à remplacer.
2. L'effet d'un site animé sur les ventes d'une concession : aucune
   donnée.
3. Ce que permettent les contrats entre concessions, constructeurs et
   logiciels de stock : non étudié.
4. Le prix du site complet et de la maintenance pour une concession : à
   fixer par le fondateur.
5. Le délai de 14 jours : valeur par défaut, jamais confirmée.
6. Le statut TVA de Maison Vitura : à vérifier.
7. Le poids et la vitesse d'une page animée sur téléphone : jamais
   mesurés.
8. Le serveur Debian du fondateur : Non vérifié (serveur), sans objet ici.
