# Méthode

## Comment cela a été fait

1. **Le Coran a été lu en entier pour ses arguments.** Six lecteurs ont parcouru les 6,236 versets dans la traduction de Pickthall et
   noté chaque endroit où le texte donne une raison à une affirmation : 333 arguments, chacun avec ses prémisses, dites et sous-entendues.
   Quarante-quatre autres ont été ajoutés plus tard : pour des étapes trop peu soutenues, et à partir de deux livres arabes sur les arguments du Coran. Avec 66
   tirés des hadiths, cela fait 443.
2. **Hadiths.** Les fiches de passages du musée et les Quarante de al-Nawawi ont donné la première couche. Les six livres et le Muwatta (35,982
   récits avec texte) ont ensuite été fouillés par programme, et les rédacteurs ont lu les chapitres qui touchent à leurs étapes.
3. **Étapes et voies.** Les arguments qui avaient la même conclusion sont devenus une seule étape. Chaque étape a reçu ses voies : ce que
   liste une voie est nécessaire ensemble, et une voie suffit.
4. **Épreuves.** Le premier dessin a été mis à l'épreuve face à des commentaires arabes, des ouvrages de credo, un second étiquetage à l'aveugle, et une
   tentative indépendante d'un autre modèle d'IA ([independent-check.md](independent-check.md)). Il a été redessiné plusieurs fois.
   La plupart des flèches d'origine ont changé.
5. **Les livres propres aux écoles** ont été lus sur les points où la chaîne se divise : les comptes rendus sont dans `data/checks/`.
6. **Les chapitres** ont été écrits à partir des sources, et ont de nouveau corrigé le dessin là où les preuves l'exigeaient.
7. **Relecture.** Le texte achevé a été attaqué sur sa logique, ses citations ont été vérifiées contre les sources, et il
   a été lu comme pourraient le lire un savant traditionnel, un savant chiite et un historien sceptique.

L'Écriture n'est jamais tapée ni générée. Les versets sont cités par leur numéro, vérifiés contre le texte figé du dépôt d'islam.museum,
et paraphrasés.

## Ce qui a été vérifié, et ce qui ne l'a pas été

| Vérifié | Non vérifié |
|---|---|
| Chaque numéro de verset et de hadith cité existe (par programme) | Que chaque citation de verset et de hadith soit bien comprise : 270 ont été vérifiées par sondage. Les citations de livres de savants ont été vérifiées une à une quand le livre pouvait être ouvert |
| Aucun cercle dans aucune lecture (par programme) | Qu'un savant tracerait ces flèches |
| Accord avec un second étiquetage à l'aveugle sur 80 arguments : 78 % sur la racine principale (kappa 0.69), 81 % sur le besoin d'une autre prémisse (kappa 0.55) | Accord avec des lecteurs humains |
| Versets clés confrontés à des commentaires arabes | Chaque verset confronté à un commentaire |
| Chapitres des livres de hadiths qui touchent aux étapes | Tout le corpus des hadiths, ligne à ligne |

Beaucoup de livres arabes ont été lus à travers des numérisations lues par machine, qui contiennent des erreurs. Les chapitres disent quand une source n'a été vue qu'à travers
un autre auteur, et signalent les rares affirmations pour lesquelles aucune source n'a été trouvée.

## Ce qui l'améliorerait le plus

- **La relecture par des savants**, de plus d'une école. Rien d'autre ne compte autant.
- Une lecture chiite tirée de ses propres œuvres, avec l'imamat à sa place.
- Les arguments relus à partir de l'arabe.
- L'arabe et les autres langues du musée.

Le site est publié sur theory.islam.museum quand le fondateur lance un déploiement.
