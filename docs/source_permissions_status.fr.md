# État des permissions et de la suspension

Mise à jour du 29 novembre 2026. Ce document décrit les actions réalisées et les
points encore ouverts ; il ne constitue pas une conclusion juridique.

## Application et automatisation

Les trois workflows GitHub (`ci.yml`, `extract.yml`, `publish_gold.yml`) ont été
retirés de `main`. L'historique Git a été réécrit et poussé lors de la suspension.
Cela ne retire pas les copies déjà téléchargées, forks ou caches externes.

Le 29 novembre, l'inventaire GitHub a recensé 26 anciennes exécutions Actions
et deux artefacts de logs. Ils ont été supprimés via l'API authentifiée ; les
contrôles suivants retournent zéro exécution, zéro artefact et zéro cache Actions.
Aucun fork ni release n'est listé par l'API. Une pull request fermée (#1)
conserve une référence GitHub en lecture seule vers un ancien commit. Sa purge
et celle des vues de commits mises en cache relèvent du support GitHub : la
demande nº 5073592 a été envoyée le 29 novembre et son statut est ouvert.
La demande expose les faits sans alléguer une fuite de secrets ; son envoi ne
signifie ni acceptation de la purge ni suppression effectuée. Les clones tiers ne sont pas effaçables
depuis ce dépôt. L'absence de cache Actions ne prouve pas l'absence de vues de
commits mises en cache.

Lors de l'inspection distante au commit `904f472`, `dashboard.py` définissait
encore `render_dashboard()`, mais `main()` ne l'appelait pas. Le correctif actuel
retire entièrement le renderer, le chargement de snapshot, l'accès aux secrets
et la connexion MotherDuck de cette application. Le fichier ne contient plus
que le message de suspension. Une sauvegarde du renderer est conservée localement
hors Git. La présence du correctif sur `main` est à vérifier après le push ;
l'état du déploiement Streamlit se vérifie séparément.

## Révocation effective de l'accès MotherDuck

Un garde-fou logiciel bloque désormais `configure_motherduck_share.py` avant
toute demande de token ou connexion, ainsi que les appels directs à sa fonction
de configuration, tant qu'une autorisation conforme et committée est absente.
Le fichier requis est volontairement absent. Voir le
[contrat du garde-fou](rights_gate.fr.md). Ce contrôle ne constitue pas une
autorisation et ne remplace pas la vérification des accords.

L'inventaire administratif a identifié `bmw_gold`, partage de `bmw_analytics`
détenu par le compte technique `bmw_pipeline`. Il était restreint avec un droit
accordé au rôle `explorer`.

Après autorisation explicite d'utiliser la session du propriétaire technique,
le droit `explorer` a été retiré. L'interface confirme désormais un partage
restreint sans utilisateur ni rôle bénéficiaire. L'objet partage existe encore :
il n'a pas été supprimé. La session privilégiée a été fermée après l'opération.

Vérification réelle avec le token existant du dashboard : après
`REFRESH DATABASES`, la lecture de
`bmw_analytics.main.race_car_summary` échoue avec
`CatalogException: Share does not exist 'bmw_analytics'!`.
Le compte de consultation ne peut donc plus lire cette publication par ce partage.
Cette vérification ne repose pas seulement sur l'interface ou sur le README.

## Archive et données cloud encore conservées

Les fichiers sources précédemment collectés sont toujours conservés dans
l'archive MotherDuck sous le contrôle du compte propriétaire. Cette conservation
cloud existait avant la démarche de clarification. Aucune autorisation de
conservation cloud n'est établie dans notre dossier : le statut est en attente
de clarification, et non « autorisé ».

L'archive et les tables transformées distantes n'ont pas été effacées. Leur
renouvellement automatique et leur publication sont arrêtés. La révocation du
partage retire la consultation accordée aux consommateurs ; elle ne supprime
ni les données du propriétaire ni les copies précédemment récupérées.

Les données locales sont conservées. Ni l'arrêt d'une automatisation ni un
téléchargement manuel ne constituent une autorisation de réutilisation.

## Demande et points ouverts

Une demande écrite a été préparée sur la collecte, la conservation, la
transformation et la publication. Ce document ne vaut ni preuve d'envoi ni
accord des détenteurs des droits. Les éléments consultés et les incertitudes
figurent dans [l'inventaire des sources](source_reuse_inventory.fr.md).

La conservation cloud et tout usage futur restent à clarifier. Nous ne présentons
pas le projet comme « intégralement arrêté » : l'affichage sportif, les workflows
GitHub et les accès consommateurs sont suspendus ; des données restent conservées
localement et chez MotherDuck. Le code de développement reste présent.
