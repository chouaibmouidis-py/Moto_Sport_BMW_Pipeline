# Blocking cloud operations until permission is documented

`scripts/cloud/configure_motherduck_share.py` refuses configuration when
`config/motherduck_share_authorization.json` is missing or invalid.
This file is intentionally absent: no permission is invented to unlock the
program. No flag, token or environment variable disables the check.

The validator protects three operations with separate evidence under `config/`:

| Operation | File | Exact scope |
| --- | --- | --- |
| Sharing | `motherduck_share_authorization.json` | Fields described below |
| Archival, with or without `--pin` | `motherduck_archive_authorization.json` | `database=bmw_analytics`, `all_source_files=true`, `operations=[cloud_retention]` |
| Gold publication | `motherduck_publication_authorization.json` | `database=bmw_analytics`, `all_gold_contents=true`, `operations=[cloud_retention, derived_statistics_publication]` |

All three files are absent. Evidence fields and Git checks follow the same rules.
Permission for one operation does not imply permission for another.

## Required evidence

The file must be tracked and committed in the project repository. Its working
copy and index state must match `HEAD`. Creating a file or staging it with
`git add` is insufficient. Symbolic paths are rejected.

Required fields for sharing:

| Field | Requirement |
| --- | --- |
| `status` | `granted` |
| `rights_holder` | Rights holder, nonempty text |
| `granted_on` | ISO grant date, not in the future |
| `written_reference` | Written agreement reference, nonempty text |
| `scope.database` | `bmw_analytics` |
| `scope.share` | `bmw_gold` |
| `scope.grantee_role` | `explorer` |
| `scope.all_database_contents` | Boolean `true` |
| `scope.automatic_updates` | Boolean `true` |
| `scope.operations` | Exact list: `cloud_retention`, then `data_sharing` |

This scope is deliberately strict: the current command shares the entire database
and permits automatic updates. An agreement limited to particular tables, one race
or a time period does not authorize this command. The technical scope of the
share and its contract must first be narrowed in that situation. Agreements from
the relevant rights holders must cover every included source; the structural
check does not establish that coverage itself.

Do not publish confidential agreements or personal data in this file. Use an
auditable written reference containing only information suitable for publication.
Checking the agreement's authenticity, scope and current validity remains a human
responsibility. A grant date does not prove continuing validity; an expired or
revoked agreement must never remain declared as `granted`.

## Check order

1. `main()` checks permission before logging setup, token acquisition or connection.
2. `configure_share()` checks again immediately before SQL execution, protecting
   direct calls and changes made between the two checks.
3. Any rejection raises `PermissionError` without executing `CREATE SHARE` or `GRANT`.

The gate protects this command in a conforming checkout. It does not revoke an
existing share or prevent a MotherDuck administrator from acting outside the
program. It also blocks `archive_sources.main()` before manifest loading and
`store_archive_file()` before writes, as well as `publish_motherduck.main()` before
loading the run and `publish_gold()` before reading the mart. Local SQL and
rollback tests explicitly simulate permission; gate tests use the real validator.
Other acquisition and administration tools are outside this scope: this is not
a global block on every network operation.

## Validation

Tests use temporary Git repositories, synthetic permissions and simulated or local
connections. No real MotherDuck permission is restored by the tests.

```sh
uv run --locked --no-sync pytest tests/test_motherduck_share_rights.py tests/test_remote_operation_rights.py tests/test_motherduck_publication.py -q
```
