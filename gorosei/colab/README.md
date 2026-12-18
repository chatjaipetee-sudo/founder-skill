# Google Colab : mode d'emploi de l'équipe

Colab prête une machine de Google, avec une carte graphique, depuis un navigateur. Le fondateur l'utilise depuis son iPhone. L'équipe prépare les carnets dans ce dossier.

Les faits vérifiés, les limites et les risques sont dans `gorosei/fiches/2026-12-18-google-colab.md`.

## Comment ça marche

1. L'équipe écrit un carnet dans ce dossier et teste dans sa session tout ce qui peut l'être sans Colab.
2. Elle donne au fondateur un lien qui pointe un commit précis.
3. Le fondateur ouvre le lien dans Safari et se connecte à son compte Google. Il touche « Run all » (peut-être « Tout exécuter » si Colab est en français), puis « Run anyway » sur l'avertissement : c'est normal pour un carnet venu de GitHub.
4. À la fin, il renvoie le bilan affiché.

## Les règles

- Seul le fondateur ouvre et lance les carnets, avec son compte Google. Aucun code de connexion et aucun jeton dans la conversation ni dans le dépôt.
- La formule gratuite d'abord. Aucun achat sans son accord.
- Jamais sur Colab : un serveur ou un service en ligne, un tunnel, le pilotage à distance, une interface web de génération en gratuit, un second compte pour doubler le quota, une voix clonée ou un visage réel animé.
- Aucune donnée de client sans son accord écrit. Rien de confidentiel dans l'assistant Gemini de Colab.
- Les carnets du dépôt sont enregistrés sans résultats : le dépôt est public.
- Une clé, s'il en faut une un jour, va dans le coffre « Secrets » de Colab, saisie par le fondateur.
- Chaque lien pointe un commit relu par l'équipe, jamais la branche : son nom contient une barre oblique, qui casse probablement le lien (déduit du code de Colab, pas encore vérifié).

Format du lien :

```
https://colab.research.google.com/github/chatjaipetee-sudo/founder-skill/blob/IDENTIFIANT_COMPLET_DU_COMMIT/gorosei/colab/NOM_DU_CARNET.ipynb
```

## Les carnets

| Carnet | But | État |
|---|---|---|
| `01-controle-et-transcription.ipynb` | Premier essai : regarder la machine prêtée, envoyer une courte vidéo, en tirer le texte, récupérer le fichier, afficher un bilan | Code testé dans la session de l'équipe, sans carte graphique, dans cinq situations (cas normal, pas de fichier, envoi en échec, son illisible, modèle en échec), puis relu contre le code officiel de Colab. Jamais lancé sur Colab |

## Lien du premier essai

https://colab.research.google.com/github/chatjaipetee-sudo/founder-skill/blob/bfdb344d785153884e918bcfa4afc4e976fd8a93/gorosei/colab/01-controle-et-transcription.ipynb

Version du carnet relue le 18/12/2026 (commit bfdb344).

## Si quelque chose bloque sur l'iPhone

- **Le lien ne s'ouvre pas** : il passe par GitHub, qui limite les demandes par heure sur un même réseau. Réessayer en Wi-Fi, ou attendre jusqu'à une heure.
- **Rien ne s'affiche sous les étapes** : Colab a besoin des cookies tiers. Le réglage en cause est « Empêcher le suivi intersite » (Réglages, Apps, Safari). Le couper baisse la protection de Safari sur tous les sites, pas seulement Colab. C'est une décision du fondateur, et il peut le remettre juste après l'essai.
- **Le fichier ne se télécharge pas** : le texte reste affiché à l'étape 3, on peut le copier. Sinon, cocher la case Drive de l'étape 4 et relancer cette étape : cela ouvre tout le Drive au carnet.
- **La page se coupe** : garder l'écran allumé (Réglages, « Luminosité et affichage », « Verrouillage automatique ») et rester sur l'onglet Colab. En gratuit, le calcul s'arrête quand on cesse d'utiliser la page, après un délai que Google ne publie pas. Si la question « Are you still there? » apparaît, y répondre. Rien ne garantit que cela suffise.
- **Le modèle ne se charge pas** : le téléchargement depuis le site Hugging Face a échoué (cause non vérifiée : réseau ou site). Réessayer plus tard, et envoyer le bilan à l'équipe.
- **Une fenêtre dit qu'aucune carte graphique n'est libre** : toucher « Connect without GPU ». Le carnet marche aussi sans carte, en plus lent.

Dans tous les cas, le bilan de l'étape 5 dit ce qui a marché : il suffit de le copier et de l'envoyer à l'équipe.

## Ce que l'équipe fait sans Colab

La transcription du son d'une vidéo marche aussi dans la session de l'équipe, sans carte graphique : 43 secondes de son transcrites en 35 secondes avec le modèle Whisper « small » (essai du 18/12/2026). Colab sert donc d'abord aux calculs qui demandent une carte graphique.
