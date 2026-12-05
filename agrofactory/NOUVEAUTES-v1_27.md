# AgroFactory v1.27 — Niveaux de difficulté et équilibrage

Cette version reprend tout le contenu de la v1.26 et ne supprime rien. Elle ajoute un choix de niveau et corrige l'équilibre de la partie après l'apprentissage.

## Pourquoi ces changements
Avant de modifier quoi que ce soit, j'ai fait jouer un joueur débutant automatique sur 60 jours après l'apprentissage, 20 parties par version. En v1.26, **16 parties sur 20 finissaient en faillite**, le plus souvent vers le jour 14. Les causes trouvées :
- L'apprentissage se terminait par un investissement de 5 000 FCFA. Le joueur restait avec environ 2 500 FCFA et deux salaires à payer.
- La protection s'arrêtait d'un coup, le jour même de la fin de l'apprentissage.
- Juste après, les clients demandaient jusqu'à 100 unités par jour à une entreprise qui ne pouvait en financer que 3. Un seul quota manqué coûtait jusqu'à 58 000 FCFA d'amende.
- Un contrat accepté en fin de journée devait être livré le soir même.
- Une fois la caisse vide, il n'y avait plus aucune issue : impossible même de payer une prospection.

## Choix du niveau au début de chaque partie
| | 🌱 Découverte | ⚖️ Normal | 🔥 Expert |
|---|---|---|---|
| Objectifs guidés + protection pendant l'apprentissage | oui | oui | non (tout est affiché) |
| Rodage après l'apprentissage (coopérative, pas de faillite) | 15 jours | 7 jours | non |
| Faillite après… jours de suite dans le rouge | 7 | 3 | 3 |
| Amendes des contrats | divisées par 2 | normales | normales |
| 1er quota manqué de chaque contrat | pardonné | rupture + amende | rupture + amende |
| Imprévus (hausses de prix, incidents, pertes de stock) | 2 fois moins | normaux | normaux |
| Prêt de la coopérative en cas de coup dur | 6 000 FCFA, sans intérêts | 5 000 FCFA, 6 000 à rendre | non |

- Le mode **Expert** reprend les **règles d'origine** de la v1.24 : tout est disponible, en temps automatique, et la culture d'entreprise se choisit dès le départ.
- On peut passer de Découverte à Normal (et inversement) à tout moment dans **⚙ Paramètres**. L'écran **❓ Aide** rappelle les règles du niveau en cours.

## Équilibrage (Découverte et Normal)
- **Subvention** : la Chambre de commerce rembourse 2 500 FCFA du premier investissement (objectif 11).
- **Période de rodage** après l'apprentissage. Le nombre de jours restants s'affiche dans la barre du haut, puis la fin du rodage est annoncée.
- **Clients à ta mesure** : une nouvelle offre ne dépasse plus ce que ton entreprise peut produire (80 % de la capacité encore libre) et financer (trois tournées d'achat avec ta trésorerie). Quand l'entreprise grandit, les commandes grandissent aussi.
- **Pendant l'apprentissage**, les commandes sont un peu plus grosses (6 à 14 par jour au lieu de 3 à 8), pour que les premiers contrats couvrent les salaires.
- **Contrat signé aujourd'hui** : le premier quota quotidien compte à partir du lendemain.
- **Offre 🔴 risquée** : une confirmation est demandée avant d'accepter.
- **Alerte trésorerie** : dès le premier jour dans le rouge, une fenêtre donne des conseils concrets et propose le prêt de la coopérative.
- **Prêt de la coopérative** : 25 % de chaque livraison sont prélevés jusqu'au remboursement complet. Un seul prêt à la fois. Il est aussi proposé dans « 💡 Que faire maintenant ? ».

## Résultats mesurés
Même joueur automatique, 20 parties de 60 jours après l'apprentissage :

| Version | Faillites |
|---|---|
| v1.26 | 16 / 20 |
| v1.27 Normal | 10 / 20 |
| v1.27 Découverte | 3 / 20 |

En Découverte, les faillites restantes viennent de mauvais choix répétés : des contrats vendus presque à perte pendant une hausse des prix, et des quotas manqués plusieurs fois. Le jeu reste donc un jeu.

## Sauvegardes
- Les parties v1.25 et v1.26 se rechargent au niveau Normal. Elles profitent de l'équilibrage, mais pas du rodage, qui ne concerne que les nouvelles fins d'apprentissage.
- Les parties v1.24 restent entièrement débloquées et en temps automatique, avec l'équilibrage du niveau Normal. Pour retrouver exactement les règles d'origine, il suffit d'activer le mode Expert dans ⚙ Paramètres.
