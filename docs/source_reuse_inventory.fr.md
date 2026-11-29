# Inventaire métier et droits de réutilisation

Vérification du 28 novembre 2026. Ce registre prépare le périmètre du livrable BMW et la qualification des nouvelles sources. Les statuts décrivent les preuves disponibles. Ils ne constituent pas une autorisation ni un avis juridique sur les droits applicables aux faits sportifs.

## Périmètre existant

Le manifeste config/sources.json contient 68 rapports activés provenant de imsa.results.alkamelcloud.com, en JSON, CSV et PDF. Ils couvrent 34 courses, dont Daytona 2022 et onze courses par saison pour 2023, 2024 et 2025. Une qualification de schéma ou un test réussi établit un comportement technique. L'autorisation de réutilisation doit avoir sa propre preuve.

Les données Silver des arrêts incluent déjà les numéros d'arrêt, heures d'entrée/sortie, pilotes et durées distinctes. Leur publication détaillée Gold reste à concevoir avec grain, définitions et critères d'acceptation. La clarification des droits concerne aussi les données déjà intégrées et les résultats dérivés déjà exposés.

## Preuves consultées

| Référence | Document et portée observée | Conséquence pour la qualification |
| --- | --- | --- |
| A | [Portail Al Kamel](https://imsa.alkamelsystems.com/), mention de propriété et de consentement préalable à la diffusion | La redistribution doit être clarifiée avec le titulaire compétent. La portée sur l'autre hôte et les analyses dérivées demande confirmation. |
| B | [Archives IMSA Al Kamel](https://imsa.results.alkamelcloud.com/) | Accès public et catalogue de rapports établis. Aucune licence ouverte identifiée dans les pages examinées. |
| C | [Conditions NASCAR Digital Media Network](https://www.nascar.com/ndmnetworktermsofuse?mobileFooter=0&mobileHeader=0), version effective du 8 juillet 2025, reliées depuis le pied de page IMSA | Les sections Intellectual Property Rights et Prohibited Use doivent être examinées pour chaque usage. Le téléchargement expressément permis est limité à l'usage personnel non commercial dans la clause consultée, avec réserves légales. Applicabilité au flux CloudFront et aux archives à confirmer. |
| D | [Interface publique de télémétrie](https://d3aqeo5txo0gzi.cloudfront.net/) | Interface et code consommateur accessibles. Aucun message réel capturé ni autorisation de collecte/réutilisation établie. |
| E | [Présentation technique AWS](https://aws.amazon.com/jp/blogs/mobile/enduring-race-pace-how-imsa-delivers-real-time-gtp-telemetry-to-the-fans/) | Présentation du dispositif GTP. Ne fournit pas à elle seule une licence sur les données. |
| F | [Contact officiel IMSA](https://www.imsa.com/contact-us) | Demande initiale envoyée à info@imsa.com le 28 novembre 2026 à 21 h 41 ; réponse attendue. Voir le registre des permissions pour son périmètre. |

## Réservoir candidat

Pour toutes les lignes suivantes, la collecte automatisée, la conservation durable, la transformation, l'affichage public, la redistribution brute et l'usage commercial restent à qualifier séparément. Aucun de ces usages n'est marqué autorisé par ce registre.

| Famille | Preuve de disponibilité | Données et questions à couvrir | Qualification restante |
| --- | --- | --- | --- |
| Classement et arrêts existants | 68 rapports du manifeste, provenance officielle | Participations, classes, pilotes, heures, durées, comparaisons BMW/classe | Droits existants à réunir, statut de chaque rapport, grain détaillé Gold et conservation des champs Silver |
| Tours et secteurs | [Catalogue officiel Sebring 2022](https://imsa.alkamelsystems.com/?evvent=05_Sebring+International+Raceway&season=22_2022), Time Cards, Analysis by Lap, Best Sector Times, CSV and Replay | Rythme pilote, secteurs déficitaires, tendance par relais | Export et schéma exacts à ouvrir, invalidations et tours aux stands à identifier, couverture course par course |
| Relais | [Daytona 2022 après 18 h](https://imsa.results.alkamelcloud.com/Results/22_2022/02_Daytona%20International%20Speedway/01_IMSA%20WeatherTech%20SportsCar%20Championship/202201291340_Race/18_Hour%2018/20_Drive%20Time_Race_Unofficial.PDF), contenu consulté | Pilote, tours/heures début-fin, périodes TRACK/PIT, cumuls de conduite | Rapport intermédiaire non officiel, version finale et règles de segmentation à qualifier |
| Drapeaux | [Daytona 2022 après 24 h](https://imsa.results.alkamelcloud.com/Results/22_2022/02_Daytona%20International%20Speedway/01_IMSA%20WeatherTech%20SportsCar%20Championship/202201291340_Race/24_Hour%2024/25_FlagsAnalysis_Race.PDF), contenu consulté | Horaires, temps écoulé, durées, tour associé, arrêts sous vert/neutralisation | Raccordement temporel, passage à minuit, couverture et versions |
| Météo | [Essais 2 Daytona 2022](https://imsa.results.alkamelcloud.com/Results/22_2022/02_Daytona%20International%20Speedway/01_IMSA%20WeatherTech%20SportsCar%20Championship/202201271520_Practice%202/26_Weather_Practice%202.PDF), rapport consulté | Air/piste, humidité, pression, vent, association avec rythme | Série numérique de course, fréquence, unités, fuseau et couverture à vérifier |
| Messages de direction de course | Source exploitable non encore vérifiée | Pénalités, motifs, voiture et heure | Trouver un document ou flux officiel, identifier annulations/corrections et règles de réutilisation |
| Points et règlements | [Règlements IMSA](https://www.imsa.com/competitors/2026-imsa-rules-regulations/) et catalogue des points | Points par course, règles de conduite et conformité des relais | Ouvrir documents exacts des saisons concernées, distinguer course/championnat/endurance, suivre amendements et pénalités |
| Télémétrie publique | Interface D, code public examiné | Régime, vitesse, rapport, commandes référencées par le code, énergie, états stands, classement et session | Autorisation du flux à établir avant collecte, connexion/messages réels, schéma, unités, catégories, horodatages, latence, doublons et pertes. Historique non établi. |
| Pneus, carburant, réglages, maintenance, coûts | Aucune source publique adéquate vérifiée | Dégradation attribuée, risque de casse, rentabilité d'une évolution | Chercher une source autorisée ou un partenariat. Conserver ces questions sans produire de mesures inventées. |

## Passage d'une source au livrable

1. Identifier le producteur, le distributeur, les URL exactes et la couverture.
2. Consigner les conditions explicites et leur date pour chacun des six usages indiqués plus haut. Conserver la référence de toute autorisation écrite et ses restrictions.
3. Si nécessaire, préparer une demande portant sur collecte à fréquence définie, conservation privée, analyses dérivées, dashboard public et éventuelle redistribution. Faire préciser attribution, durée, révocation et usage commercial. L'envoi demande une instruction explicite de Chouaib.
4. Après clarification, qualifier un échantillon autorisé, inventorier tous ses champs, unités, clés, valeurs manquantes et limites.
5. Associer chaque champ à une question métier, un contrôle ou une provenance. Justifier chaque donnée encore inexploitable.
6. Définir les contrats Silver et Gold, écrire les tests, vérifier les rapprochements et publier uniquement dans le périmètre autorisé.

## État de la décision

La provenance officielle est établie pour plusieurs familles. Aucune nouvelle source n'a encore un dossier complet d'autorisation de réutilisation dans cet inventaire. L'affichage public d'une source et la présence d'une bibliothèque tierce ne suffisent pas à valider les droits. Une licence du code du projet ne transfère pas les droits des producteurs de données.

Les documents historiques source_inventory.fr.md restent des observations techniques datées du 6 novembre. Ce registre ne certifie pas une couverture exhaustive par course et par champ. La prochaine étape est de réunir les éventuelles autorisations déjà existantes puis de faire clarifier les usages par les titulaires compétents. Les tests synthétiques et l'inventaire des colonnes locales permettent de poursuivre la conception pendant cette clarification.
