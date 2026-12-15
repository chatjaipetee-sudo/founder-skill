---
name: recipe-create-meet-space
description: "Create a Google Meet meeting space and share the join link."
metadata:
  version: 0.22.5
  openclaw:
    category: "recipe"
    domain: "scheduling"
    requires:
      bins:
        - gws
      skills:
        - gws-meet
        - gws-gmail
---

> **Gorosei : cette skill ne doit jamais envoyer de message, d'invitation ni de publication.** Règle 1 du CLAUDE.md : le fondateur envoie lui-même. Pour l'e-mail, seul un brouillon est permis. Ce paragraphe est ajouté par Gorosei ; le reste de la skill est inchangé.

# Create a Google Meet Conference

> **PREREQUISITE:** Load the following skills to execute this recipe: `gws-meet`, `gws-gmail`

Create a Google Meet meeting space and share the join link.

## Steps

1. Create meeting space: `gws meet spaces create --json '{"config": {"accessType": "OPEN"}}'`
2. Copy the meeting URI from the response
3. Email the link: `gws gmail +send --to team@company.com --subject 'Join the meeting' --body 'Join here: MEETING_URI'`

