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
- Correction : un ancien surlignage « Montre-moi » pouvait rester allumé à côté de la vraie cible de l'objectif.

## 4. Mesures
MESURES_A_COMPLETER

## Sauvegardes
- **Les parties déjà commencées gardent tout ce qui était débloqué.** Une partie v1.25 à v1.27 qui avait déjà la Qualité garde aussi le registre, l'audit et les certifications ISO/Bio. Une partie qui avait l'équipe RH garde les autres contrats et le bien-être. La négociation reste disponible partout.
- Les nouveaux chapitres plus fins concernent seulement les **nouvelles parties**.
- Les parties v1.24 restent entièrement débloquées.
