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
demande nº 5073592 a été envoyée le 29 novembre. Le support l'a d'abord clôturée
en invoquant l'absence d'une offre payante donnant accès à cette assistance.
Un complément avec la liste figée ci-dessous et une demande d'orientation a
été envoyé ; l'interface confirme trois commentaires et le statut rouvert.
La demande expose les faits sans alléguer une fuite de secrets ; son envoi ne
signifie ni acceptation de la purge ni suppression effectuée. Les clones tiers ne sont pas effaçables
depuis ce dépôt. L'absence de cache Actions ne prouve pas l'absence de vues de
commits mises en cache.

Lors de l'inspection distante au commit `904f472`, `dashboard.py` définissait
encore `render_dashboard()`, mais `main()` ne l'appelait pas. Le correctif actuel
retire entièrement le renderer, le chargement de snapshot, l'accès aux secrets
et la connexion MotherDuck de cette application. Le fichier ne contient plus
que le message de suspension. Une sauvegarde du renderer est conservée localement
hors Git. Vérification du 29 novembre : le push de `2dda73c`, puis celui de
l'historique nettoyé `0e7bfa2`, ont été confirmés par Git ; `git ls-remote`
a confirmé la tête distante nettoyée. L'application hébergée a été ouverte dans
un navigateur et son arbre d'accessibilité présentait uniquement le titre et la
notice de suspension, sans tableau sportif.

## Révocation effective de l'accès MotherDuck

Un garde-fou logiciel bloque désormais `configure_motherduck_share.py` avant
toute demande de token ou connexion, ainsi que les appels directs à sa fonction
de configuration, tant qu'une autorisation conforme et committée est absente.
Le fichier requis est volontairement absent. Voir le
[contrat du garde-fou](rights_gate.fr.md). Ce contrôle ne constitue pas une
autorisation et ne remplace pas la vérification des accords.

Ce même contrôle est étendu à `archive_sources.py`, avec ou sans `--pin`, et à
`publish_motherduck.py`, y compris leurs fonctions d'écriture directes. Chaque
opération requiert sa propre preuve committée. Les fichiers sont absents.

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

La demande initiale a été envoyée le **28 novembre 2026 à 21 h 41**, à
**info@imsa.com**, objet commençant par « Permission request for IMSA timing data
use in an independent… ». Les captures de la boîte d'envoi fournies pendant la
revue établissent cet envoi. Statut : **en attente de réponse**.

Son périmètre comprend les rapports historiques et futurs, la collecte planifiée
et limitée en débit, la conservation privée locale ou cloud, les transformations
et statistiques dérivées, les graphiques et observations attribués sur un
dashboard gratuit, la télémétrie publique sous conditions et la redistribution
uniquement si séparément autorisée. L'envoi ne constitue pas un accord.

Un projet de suivi restreint aux rapports historiques, stockage privé,
statistiques dérivées et graphiques gratuits a été rédigé ensuite. Son envoi
n'est pas établi dans les pièces disponibles ; il ne remplace pas le périmètre
de la demande initiale dans ce registre. Les éléments consultés et les incertitudes
figurent dans [l'inventaire des sources](source_reuse_inventory.fr.md).

La conservation cloud et tout usage futur restent à clarifier. Nous ne présentons
pas le projet comme « intégralement arrêté » : l'affichage sportif, les workflows
GitHub et les accès consommateurs sont suspendus ; des données restent conservées
localement et chez MotherDuck. Le code de développement reste présent.

## Historique Git : périmètre figé transmis au support

Aucun nouveau force-push n'est prévu. Les modifications suivantes passent par
des commits normaux. Liste figée à examiner avec GitHub : `f19c775`, `2dda73c`,
`904f472`, `813b919`, `4560a07`, `ae974d34`, ainsi que `refs/pull/1` (notamment
`refs/pull/1/head`). Le ticket nº 5073592 porte sur les références résiduelles et
les vues mises en cache ; aucune suppression de ces références n'est déclarée
tant que le support ne l'a pas effectuée.

## Documents de qualification

Les rapports détaillés de qualification et de couverture saisonnière sont retirés
du contenu courant public et remplacés par des notices. Le rapport de benchmark
réel par source est également retiré. Les originaux sont conservés localement
dans le répertoire ignoré `data/private_documentation_backup/2026-11-29/`.
La décision et ses limites sont dans
[le registre dédié](qualification_publication_decision.fr.md).
