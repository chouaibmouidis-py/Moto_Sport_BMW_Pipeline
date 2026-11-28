# Clarification des droits et retrait des workflows

État local du 28 novembre 2026.

Le projet prépare une demande écrite concernant les droits de collecte, conservation, transformation et publication. Les clauses consultées et leurs incertitudes de portée figurent dans [l'inventaire des sources](source_reuse_inventory.fr.md). Aucune conclusion juridique définitive sur les usages existants n'est établie.

## Étape actuelle

Les trois workflows GitHub sont retirés du checkout à la demande de Chouaib, dans le cadre du nettoyage du dépôt.

- ci.yml, tests et contrôles locaux exécutés sur GitHub.
- extract.yml, téléchargement de contrôle manuel.
- publish_gold.yml, construction et publication planifiées.

Le retrait inclut la CI pour respecter le périmètre demandé sur les workflows. Une future réintroduction de tests synthétiques seuls pourra être décidée séparément.

Une copie locale des fichiers retirés est conservée hors dépôt. Le retrait sera effectif sur la branche distante après commit et push. Une exécution déjà lancée ou un déclencheur externe demande une vérification distincte.

Le dashboard et le pointeur d'archive sont rétablis à leur état précédent après annulation des modifications préparées trop largement. Les correctifs Raw et leurs tests restent dans le travail local. Leur disponibilité technique ne constitue pas une validation des droits des données.

## Étapes ultérieures à cadrer

L'historique Git, les artefacts GitHub, les partages distants et les données publiées nécessitent un inventaire précis avant de décider de leur nettoyage. Aucun historique n'a été réécrit et aucune donnée distante n'a été supprimée à cette étape.

Un téléchargement manuel reste soumis aux conditions de la source. Les permissions de transformation, publication et redistribution doivent être examinées séparément. La demande d'autorisation est rédigée et aucun message n'a été envoyé.

## Suspension de l'affichage sportif

Le point d'entrée du dashboard affiche désormais un message d'attente d'autorisation et n'appelle plus render_dashboard. Cette modification locale doit être déployée pour suspendre effectivement le service hébergé. Les données MotherDuck ne sont pas effacées et les partages existants restent à vérifier séparément.
