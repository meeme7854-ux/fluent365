# AgroFactory v1.29 — Fin de partie et mobile

Cette version reprend toute la v1.28 et ne supprime rien. Elle vise deux choses : la **suite de la partie**, après la PME et jusqu'au palier Leader, et le **confort sur téléphone**. Elle est accompagnée d'une **fiche pour tester le jeu avec de vrais joueurs** (`FICHE-TEST-JOUEURS.html`).

## 1. La fin de partie, mesurée de bout en bout
Le joueur automatique de la v1.28 s'arrêtait à la PME. Il joue maintenant **jusqu'au palier 🏆 Leader**, comme un joueur appliqué :
- il embauche quand l'usine ne suit plus ;
- il traite ses non-conformités dans le registre qualité ;
- il répond aux inspecteurs ;
- il passe les certifications dès qu'elles sont ouvertes.

Les mesures ont fait apparaître plusieurs pièges, corrigés ci-dessous.

### Opérateur absent : la chute brutale
Un opérateur produit environ 780 unités par jour, le fondateur seul une trentaine. Quand l'**unique opérateur tombe malade**, la capacité de l'usine s'effondre sans que le joueur le voie : le soir même, **tous les contrats sont rompus d'un coup** (amendes et réputation −10 à −14 chacun), ce qui menait souvent à la faillite.
- **Alerte le matin** : « ⚠️ Capacité du jour : X unités au maximum pour Y demandées par tes contrats (un opérateur absent) ». Un message s'affiche aussi et le conseiller « 💡 Que faire maintenant ? » propose d'aller embaucher.
- **Le client accepte le retard une fois par contrat** quand un opérateur absent empêche de produire assez : « 🤒 Opérateur absent : X accepte le retard cette fois ». Ensuite, la règle normale s'applique.
- Ces aides sont valables en Découverte et en Normal. En **Expert, rien ne change**.

### Renouvellements à la mesure de l'usine
En fin de contrat, un client propose de renouveler avec **+10 % de volume**, sans tenir compte de la capacité. Quand ce volume dépasse ce que l'usine peut produire, la proposition est maintenant **ramenée à ce qui est faisable**, et le journal l'indique.

### Réputation qui ne remontait jamais
- **Audits qualité des clients** : la chance de réussite était égale à la réputation. À réputation 0, l'audit échouait donc toujours, avec −3 de réputation et une amende, et on ne pouvait plus remonter. Hors Expert, il y a maintenant **au moins une chance sur deux**.
- **Non-conformités** : leur détection retirait de la réputation sans le dire. Le journal l'indique maintenant, par exemple « … → ID NC-0003 (réputation −4) ».
- **Conseiller** : « 📋 N non-conformité(s) à traiter dans le registre qualité », avec un bouton qui ouvre directement le registre.
- **Malus affiché exact** : sans manager, un quota manqué coûte −14 de réputation, alors que le journal annonçait −10. Le journal donne maintenant le vrai chiffre.
- **Produits fictifs** : les non-conformités pouvaient citer des produits qui n'existent pas dans le jeu (« Confiture », « Sirops »). Elles ne citent plus que tes produits.

### Résultats
Sur 10 parties automatiques par niveau, en v1.29 : **0 faillite en Découverte** (1 en v1.28) et **1 en Normal** (2 en v1.28). Il n'y a plus de faillite après la PME. Le détail est dans la section 4.

## 2. Confort sur téléphone
Toutes les vues ont été vérifiées sur des écrans de 320, 360, 390 et 768 px de large :
- l'accueil, la production, la fenêtre Clients ;
- les 3 sous-onglets Stratégie et les 5 sous-onglets RH ;
- le journal et la fiche d'une autorité.

Corrections :
- **La page glissait de côté sur les téléphones de 360 px**, comme beaucoup d'Android. Les écrans principaux dépassaient de 8 px, c'est corrigé.
- **Sous-onglets RH coupés** : sur petit écran, « Anciens » était à moitié caché, sans indication qu'on pouvait faire défiler. Les sous-onglets passent maintenant à la ligne.
- **Boutons trop petits pour le doigt** : sur écran tactile, tous les boutons font au moins 36 px de haut. C'était le cas de « Chercher », « Embaucher », des filtres du journal et de « Activer ».
- **Touchers perdus dans le conseiller** : les boutons de « 💡 Que faire maintenant ? » étaient redessinés à chaque rafraîchissement, et un toucher pouvait tomber dans le vide. Ils ne sont redessinés que si leur contenu change.

## 3. Fiche de test avec de vrais joueurs
`FICHE-TEST-JOUEURS.html` est une page à ouvrir ou à imprimer. Elle contient :
- la préparation et le texte à lire au joueur ;
- les règles de l'observateur : ne pas aider, noter les mots exacts ;
- une feuille d'observation par joueur avec les moments clés à chronométrer (première vente, fin de l'apprentissage, Petite usine), les blocages, des cases à cocher, 6 questions de fin et 4 notes de 1 à 5.

Deux ou trois joueurs suffisent : les endroits où **au moins deux personnes bloquent** sont les priorités de la prochaine version.

## 4. Mesures
10 parties par niveau et par version, jouées par le joueur automatique jusqu'au palier Leader. Les temps sont des médianes, en jours de jeu et en minutes réelles.

| | v1.28 Normal | v1.29 Normal | v1.28 Découverte | v1.29 Découverte |
|---|---|---|---|---|
| Faillites | 2 (1 avant, 1 après la PME) | 1 (avant la PME) | 1 (avant la PME) | **0** |
| 🏭 PME | 9/10 · j13 · 18 min | 9/10 · j12 · 21 min | 9/10 · j10 · 18 min | **10/10** · j10 · 18 min |
| 🏗️ Industrie | 9/10 · j18 · 29 min | 9/10 · j22 · 32 min | 9/10 · j15 · 23 min | **10/10** · j16 · 23 min |
| 🌍 Exportateur | 8/10 · j39 · 57 min | **9/10** · j60 · 72 min | 9/10 · j37 · 49 min | **10/10** · j40 · 53 min |
| 🏆 Leader | 8/10 · j73 · 110 min | **9/10** · j92 · 133 min | 9/10 · j70 · 99 min | **10/10** · j77 · 103 min |
| Réputation finale (médiane) | 8,5 | 3 | 6 | 7,5 |

Dans les quatre cas : première vente vers **3 min**, fin de l'apprentissage vers **9 min**, aucun écran bloquant dans les 15 premières minutes, aucune erreur JavaScript.

À lire honnêtement :
- **Plus de parties arrivent au bout**, mais en Normal la médiane du Leader est plus lente (92 jours contre 73). Les parties qui survivaient de justesse et faisaient faillite en v1.28 vont maintenant au bout, plus lentement, et tirent la médiane vers le haut.
- **Les faillites restantes** (environ 1 partie sur 10 en Normal) arrivent juste après la fin du rodage, avant la PME. Elles viennent de l'économie du début de partie, qui n'a pas changé dans cette version.
- **La réputation reste basse en fin de partie** : des non-conformités BPF reviennent régulièrement quand l'équipe n'est pas formée.
- **La trésorerie dépasse largement** les 200 000 FCFA comptés dans le score : passé ce point, l'argent ne fait plus monter de palier.
- Ces chiffres viennent d'un joueur automatique, pas de vraies personnes. La fiche de test sert à vérifier avec de vrais joueurs.

## 5. Tests
Tous passent sur la version finale :
- tests propres à la v1.29 : 33/33 (opérateur absent, renouvellements plafonnés, audits clients, conseiller qualité, malus affiché, produits cités, mobile) ;
- tests de la v1.28 : 41/41 ;
- comparaison avec la v1.27 : 30/30, identique à la v1.28 ;
- parcours complet de l'apprentissage, scénarios et vérifications visuelles ;
- mobile : 320, 360, 390 et 768 px, sans débordement ni bouton trop petit.

## Sauvegardes
Aucun changement de format. Les parties v1.24 à v1.28 se chargent telles quelles.
