# Blocage des opérations cloud soumises à autorisation

Le script `configure_motherduck_share.py` refuse la configuration tant que le
fichier `config/motherduck_share_authorization.json` est absent ou non conforme.
Ce fichier est volontairement absent : aucune autorisation n'est inventée pour
débloquer le programme. Aucun paramètre, token ou variable d'environnement ne
désactive le contrôle.

Le validateur protège trois opérations avec des preuves distinctes sous `config/` :

| Opération | Fichier | Périmètre exact |
| --- | --- | --- |
| Partage | `motherduck_share_authorization.json` | Champs décrits ci-dessous |
| Archive, avec ou sans `--pin` | `motherduck_archive_authorization.json` | `database=bmw_analytics`, `all_source_files=true`, `operations=[cloud_retention]` |
| Publication Gold | `motherduck_publication_authorization.json` | `database=bmw_analytics`, `all_gold_contents=true`, `operations=[cloud_retention, derived_statistics_publication]` |

Les trois fichiers sont absents. Les champs de preuve et les contrôles Git sont
identiques. Une autorisation ne se déduit pas de celle d'une autre opération.

## Preuve requise

Le fichier doit être suivi et committé dans le dépôt du projet. Son contenu local
et son état dans l'index doivent correspondre à `HEAD`. Un fichier simplement
créé ou ajouté avec `git add` ne suffit pas. Les chemins symboliques sont refusés.

Les champs obligatoires sont :

| Champ | Condition |
| --- | --- |
| `status` | `granted` |
| `rights_holder` | Titulaire des droits, texte non vide |
| `granted_on` | Date d'octroi ISO, non future |
| `written_reference` | Référence écrite de l'accord, texte non vide |
| `scope.database` | `bmw_analytics` |
| `scope.share` | `bmw_gold` |
| `scope.grantee_role` | `explorer` |
| `scope.all_database_contents` | Booléen `true` |
| `scope.automatic_updates` | Booléen `true` |
| `scope.operations` | Liste exacte `cloud_retention`, puis `data_sharing` |

Ce périmètre est volontairement strict : la commande actuelle partage toute la
base et autorise ses mises à jour automatiques. Un accord limité à certaines
tables, une course ou une période ne suffit pas à autoriser cette commande. Il
faudra alors réduire techniquement le partage et adapter son contrat avant de
l'activer. Toutes les sources présentes doivent être couvertes par les accords
des titulaires concernés ; ce contrôle structurel ne vérifie pas ce fait à leur place.

Ne pas publier de document confidentiel ou de données personnelles dans ce
fichier. Utiliser une référence écrite auditable avec les éléments publiables.
La vérification de l'authenticité, de la portée et de la validité actuelle de
l'accord reste une responsabilité humaine. Une date d'octroi ne prouve pas
qu'un accord est encore valide ; une autorisation expirée ou révoquée ne doit
jamais rester déclarée `granted`.

## Ordre des contrôles

1. `main()` vérifie les droits avant logging, demande de token et connexion.
2. `configure_share()` les revérifie juste avant les commandes SQL, afin de
   protéger aussi les appels directs et un changement intervenu entre-temps.
3. Tout refus lève `PermissionError`, sans exécuter `CREATE SHARE` ni `GRANT`.

Ce garde-fou protège cette commande dans un checkout conforme. Il ne révoque
pas un partage déjà accordé et n'empêche pas un administrateur MotherDuck d'agir
hors du programme. Il bloque aussi `archive_sources.main()` avant lecture du
manifeste et `store_archive_file()` avant écriture, ainsi que
`publish_motherduck.main()` avant lecture du run et `publish_gold()` avant
chargement du mart. Les tests SQL et rollback locaux simulent explicitement
l'autorisation ; les tests du garde-fou utilisent le vrai validateur.
Les autres outils de collecte et d'administration ne sont pas couverts :
ce contrôle n'est pas un verrou global de toute activité réseau.

## Validation

Les tests utilisent uniquement des dépôts Git temporaires, des autorisations
synthétiques et des connexions simulées. Aucun droit MotherDuck réel n'est
rétabli par les tests.

```sh
uv run --locked --no-sync pytest tests/test_motherduck_share_rights.py tests/test_remote_operation_rights.py tests/test_motherduck_publication.py -q
```
