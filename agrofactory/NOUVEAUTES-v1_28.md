# AgroFactory v1.28 — Chapitres et finitions

Cette version termine la refonte prévue. Elle reprend tout le contenu de la v1.27 et ne supprime rien. Certaines fonctions arrivent seulement un peu plus tard, quand l'entreprise est assez grande pour en avoir besoin.

## 1. Des chapitres plus fins
Chaque palier apporte un petit nombre de nouveautés, avec une fenêtre « 🔓 Nouveau ! » qui explique quoi faire. Tant qu'un chapitre n'est pas ouvert, il est **caché à l'écran** et **ses mécanismes sont en veille** : rien ne se passe en coulisses sans que le joueur le voie.

| Palier | Ce qui s'ouvre |
|---|---|
| 🏚 Artisan | Achat, production, clients, RH (équipe + embauche en CDI) |
| 🏭 Petite usine | 💬 Négociation avec les clients (dès le premier commercial embauché) |
| 🏢 PME | 📝 Autres contrats de travail (CDD, intérim, freelance) · 😊 Bien-être de l'équipe · 🎓 Formation & stages · 🏛️ HACCP, autorités et contrôles sanitaires |
| 🏬 Industrie | 🏭 MES · 🚚 Approvisionnement · 📊 RH avancées (tableau de bord, médecine du travail) · 📋 Registre qualité & audit interne |
| 🌍 Exportateur | 🌍 ISO 22000 et Label Bio · 🤝 Lobbying · 🏛️ Organigramme & anciens |
| 🏆 Leader | ⚙️ Gestion automatique |

### Mécanismes qui ne tournent plus en cachette
En vérifiant le code, j'ai trouvé plusieurs systèmes qui agissaient chez le débutant alors qu'il ne pouvait ni les voir ni les régler. Ils attendent maintenant leur chapitre :
- **MES** : la nuit, il fabriquait automatiquement pour les contrats, facturait l'énergie et les pannes (jusqu'à 120 000 FCFA), et pouvait bloquer une livraison à cause d'un lot non conforme.
- **Bien-être** : des jauges invisibles modifiaient le coût de production et pouvaient déclencher grèves, démissions et inspections du travail.
- **Non-conformités et escalade des clients** : un quota manqué faisait monter un client vers la suspension puis la rupture. Pour l'éviter, il fallait clôturer des non-conformités dans un registre encore caché. Avant l'Industrie, un quota manqué donne maintenant une simple réclamation (satisfaction du client −8).
- **Approvisionnement** : événements fournisseurs dans le journal.

## 2. Des imprévus à la taille de l'entreprise
| Palier | Imprévus |
|---|---|
| Artisan / Petite usine | Petits imprévus seulement : maladie courte, hausse de prix, incident de stock. Pas d'accident du travail, pas d'absence injustifiée, pas de grève. |
| PME | En plus : accidents du travail (amende réduite de moitié), absences, contrôles sanitaires. |
| Industrie et au-delà | Tout, aux montants d'origine. |

- **Amendes des autorités proportionnées** : à la PME, la moitié du montant, et jamais plus de la moitié de la trésorerie (minimum 5 000 FCFA). Avant cette version, une PME pouvait recevoir une amende de 800 000 FCFA. Le journal indique le montant d'origine et le montant payé.
- Le palier retenu pour les imprévus est le **plus haut atteint**, pour éviter les allers-retours si le score baisse un moment.
- **Mode Expert : rien ne change**, règles d'origine.

## 3. Finitions de l'interface
- **Sections avancées repliées** : « Afficher le détail ▾ ». Elles concernent le bien-être, le tableau de bord RH, l'inspection sanitaire, le lobbying et l'audit interne. Le jeu retient ce que tu as ouvert ou fermé. En mode Expert, elles sont ouvertes par défaut.
- **Bulles ⓘ** à côté du vocabulaire technique : Marge, Quota, CDD, Intérim, HACCP, ISO 22000, MES, NC, CAPA, KPI. Un toucher affiche la définition, un toucher ailleurs la ferme. Les définitions sont celles du petit lexique de l'Aide, qui a été complété.
- **Choix du niveau plus court** : une phrase par niveau. Le détail des règles reste dans ❓ Aide.
- La ligne « Protection débutant » ne se répète plus à chaque objectif. Elle s'affiche au premier objectif, puis quand la caisse baisse.
- Correction : l'objectif 3 parlait d'un bouton « Lancer la recherche », qui s'appelle « 🔎 Chercher des clients » depuis la v1.26.
- Le niveau Normal indique maintenant : « 7 jours de rodage (la coopérative t'aide encore, 1er quota manqué pardonné) ».
- Correction : un ancien surlignage « Montre-moi » pouvait rester allumé à côté de la vraie cible de l'objectif.

## 4. Équilibrage du début de partie
Les mesures ci-dessous montraient encore beaucoup de faillites juste après l'apprentissage. J'ai trouvé quatre causes et je les ai corrigées.
- **Contrat de l'apprentissage peu rentable** : il pouvait payer 1 200 FCFA une tisane qui en coûte environ 1 150. Pendant l'apprentissage, une offre rapporte maintenant au moins **30 % de plus que le prix de revient**.
- **Impasse pendant le rodage** : la coopérative remontait la caisse à 1 500 FCFA. Or il en faut environ 2 800 pour repartir avec un stock vide (racheter, produire, prospecter). Pendant le rodage, elle laisse maintenant **de quoi relancer l'activité**, soit environ 3 800 FCFA selon le prix des plantes. Pendant l'apprentissage, l'aide reste à 1 500 FCFA.
- **Rodage = apprentissage** : pendant le rodage, le **1er quota manqué de chaque contrat est pardonné**, en Normal aussi. En Découverte, c'était déjà le cas pendant toute la partie.
- **Renouvellements** : un contrat renouvelé en fin de journée devait être livré le soir même. Il compte maintenant à partir du lendemain, comme un nouveau contrat, et peut de nouveau bénéficier du pardon du 1er oubli. Un contrat renouvelé n'avait pas non plus de type, si bien que le calcul des besoins en opérateurs l'ignorait : c'est corrigé.

## 5. Mesures
J'ai mesuré avec un **joueur automatique au rythme d'un humain**. Il clique vraiment sur ce que l'apprentissage met en valeur. L'horloge est virtuelle : 2 à 4 secondes par geste, plus un temps de lecture de 20 caractères par seconde pour chaque fenêtre et chaque nouvel objectif. Après l'apprentissage, il joue comme un débutant prudent : livrer, prospecter, accepter les offres rentables, prendre le prêt si besoin. Il y a eu 20 parties par niveau, chaque version jouée par le même joueur.

| | v1.27 Découverte | **v1.28 Découverte** | v1.27 Normal | **v1.28 Normal** |
|---|---|---|---|---|
| Première vente (médiane) | 3,7 min | **3,1 min** | 3,7 min | **3,1 min** |
| Fin de l'apprentissage (médiane) | 9,9 min | **8,8 min** | 9,8 min | **8,9 min** |
| Écran bloquant pendant les 15 premières minutes | 0 | **0** | 0 | **0** |
| Palier PME atteint | 4 / 20 | **17 / 20** | 5 / 20 | **15 / 20** |
| Temps pour la PME (médiane) | 24,6 min | **16,3 min** | 17,5 min | **16,6 min** |
| Faillites | 16 / 20 | **3 / 20** | 15 / 20 | **5 / 20** |
| Erreurs JavaScript | 0 | **0** | 0 | **0** |

Résultats par rapport aux objectifs :
- **Première vente en moins de 3 minutes** : 3,1 minutes (au plus 3,2). C'est presque atteint. Le temps restant est surtout de la lecture : choix du niveau, accueil et cinq objectifs. J'ai préféré ne pas couper davantage dans les explications.
- **Aucun écran bloquant pendant 15 minutes** : atteint dans les 80 parties.
- **PME en environ 1 heure** : atteint largement. La PME arrive en 16 à 22 minutes de jeu actif, plus vite que prévu. Comme chaque palier n'ouvre que quelques nouveautés, cela reste digeste. Avec le temps automatique (1 jour = 2 minutes), compte plutôt de 20 à 60 minutes, selon le nombre de jours.

Les faillites restantes viennent des mêmes erreurs répétées que le joueur automatique commet : quotas manqués plusieurs fois, réputation tombée à 0, puis plus aucun client. Le jeu reste donc un jeu.

## 6. Tests
- **41 nouveaux tests v1.28**, tous réussis : chaque chapitre arrive au bon palier, et pas avant. Il n'y a aucune sanction cachée avant son chapitre (MES, non-conformités, escalade des clients, bien-être, accidents, absences). Les amendes sont proportionnées. Le mode Expert reste à l'identique. Une sauvegarde v1.27 garde tout. Les sections repliées sont mémorisées, et les bulles ⓘ s'ouvrent et se ferment sans déclencher le bouton qui les contient.
- **Tests des versions précédentes**, tous réussis : apprentissage complet, sauvegardes v1.24 → v1.28, mode Expert, et 30 tests v1.27 (niveaux, rodage, prêt, pardon, offres). Un seul test v1.27 a été adapté, celui qui vérifiait l'ancien montant du filet (1 500 FCFA).

## Sauvegardes
- **Les parties déjà commencées gardent tout ce qui était débloqué.** Une partie v1.25 à v1.27 qui avait déjà la Qualité garde aussi le registre, l'audit et les certifications ISO/Bio. Une partie qui avait l'équipe RH garde les autres contrats et le bien-être. La négociation reste disponible partout.
- Les nouveaux chapitres plus fins concernent seulement les **nouvelles parties**.
- Les parties v1.24 restent entièrement débloquées.
