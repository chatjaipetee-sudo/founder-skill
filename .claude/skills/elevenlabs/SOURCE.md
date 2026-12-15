# Source : elevenlabs

- Nom : ElevenLabs, voix off (registre G-058)
- Statut : (2) opérationnel après clé
- Dépôt officiel : https://github.com/elevenlabs/skills (éditeur ElevenLabs ; le paquet PyPI elevenlabs-mcp a des auteurs à adresse elevenlabs.io)
- Commit : 19f67eb4da5a6f66466f2f57baf01909d137241f
- Licence : MIT (fichier LICENSE lu, Copyright 2024 ElevenLabs)
- Coût : gratuit limité, 10 000 crédits par mois (https://elevenlabs.io/pricing, USD). Plans payants : Starter 6 $ par mois, Creator 22 $ par mois, Pro 99 $ par mois. Accès API du plan gratuit non confirmé par la page : à vérifier. Étape payante décrite dans SKILL.md.
- Date : 2026-12-15
- Fichiers copiés : text-to-speech/SKILL.md, text-to-speech/references/installation.md, text-to-speech/references/voice-settings.md, text-to-speech/references/streaming.md
- Adaptations locales (documentées) :
  - SKILL.md : la consigne « onboard init » (connexion au compte) est remplacée par les règles du Gorosei (pas de connexion, pas de clé dans le chat, service payant, rien d'installé sans accord).
  - references/installation.md : la section « Getting an API Key » ne lance plus onboard init et ne renvoie plus au skill setup-api-key.
  - Le bloc des règles du Gorosei a reçu une ligne sur le coût et les plans payants (voir SKILL.md).
  - Rien d'autre n'est modifié.
- Éléments non copiés : les autres skills du dépôt (agents, dubbing, migration, music, realtime, onboarding, setup-api-key, sound-effects, speech-engine, speech-to-text, voice-changer, voice-isolator), le dossier .agents, les scripts, la configuration, le serveur MCP elevenlabs-mcp.
- Clé : formulaire sécurisé ouvert pour api.elevenlabs.io (en-tête xi-api-key). Refusé par le fondateur ; ne pas redemander. La clé se saisit plus tard dans les réglages de l'environnement, si le fondateur le décide.
