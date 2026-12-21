# Expériences

```bash
python3 scripts/check.py --museum ../islam-museum     # structure, circles, verses; writes layers.md and the figures
python3 scripts/check_text.py --museum ../islam-museum --hadith <folder of hadith data>   # every citation in the chapters
python3 scripts/analyse.py                            # what every reading needs; how much rests on single arrows
./.venv/bin/python scripts/logic.py                   # do key steps follow from their premises? (Z3 solver)
```

## Structure (81 étapes, 443 arguments, six lectures)

- **Aucun cercle** dans aucune lecture, et chaque étape peut être atteinte dans chaque lecture.
- **Nécessaire à la charnière dans toutes les lectures :** la perception, un monde ordonné qui aurait pu être autrement, un Créateur avec la
  science et la puissance de le faire, qui a une volonté et peut s'adresser aux hommes, qu'il a récité le texte et formulé l'affirmation, que le texte peut être
  compris, et qu'aucun autre agent caché ne l'a produit.
- **Les deux troncs sont indépendants.** Rejeter le Créateur ne touche pas au fait qu'il a récité le texte et formulé l'affirmation,
  et inversement. Rejeter le premier fait tomber 51 des 80 autres étapes, le second 37 ; 32 ont besoin des deux.
- **Sensibilité.** Chaque étape nécessaire a été retirée à tour de rôle de chaque voie (181 à 198 essais dans chaque lecture). Le Créateur porte encore
  au moins 43 étapes dans quatre des six lectures. Dans la lecture ash'arite et pour un lecteur d'aujourd'hui, un seul retrait peut ramener
  son poids à 10 ou 13, parce que d'autres preuves prennent alors le relais. Les chiffres du texte et de la charnière sont plus fragiles : une
  seule flèche retirée à l'endroit étroit, de *il a été envoyé* à *ce qu'il a transmis est vrai*, les ramène presque à rien. C'est ce que veut dire une charnière.

## Logique

Sept inférences clés ont été écrites sous forme de propositions et éprouvées. Toutes sont valides, et dans chacune toutes les prémisses sont nécessaires. Cela
ne dit rien de la vérité des prémisses. Cela montre lesquelles un contradicteur doit nier.

| Inférence | La prémisse la plus sous pression |
|---|---|
| Un Créateur (52:35) | rien ne vient de rien |
| Un seul Créateur (21:22) | deux dieux entreraient en conflit |
| Un compte à rendre, par la justice (45:21) | un Créateur juste qui laisse des comptes ouverts doit les régler plus tard |
| Un compte à rendre, par le but (23:115) | sans retour, la création serait sans but |
| La charnière, par le signe (2:23, 17:88) | il n'est l'œuvre d'aucun autre agent caché |
| De envoyé à vrai (4:87) | il a transmis le message tel qu'il l'a reçu |
| Ne trompe pas | tromper est un défaut, et celui à qui rien ne manque n'en a aucun |
