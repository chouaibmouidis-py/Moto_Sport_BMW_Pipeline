# Repository commands

Run command modules from the repository root after `uv sync --locked`.
The implementation of the reusable data pipeline remains in `src/`.

The root `run_pipeline.py` launcher and `dashboard.py` Streamlit entry point
remain in place. The dashboard still displays only the suspension notice.
Moving commands does not authorize source acquisition, cloud retention or publication.
See [permission status](../docs/source_permissions_status.fr.md).

## Commands by responsibility

| Group | Purpose | Invocation |
| --- | --- | --- |
| Pipeline | Standalone download, Bronze and Gold stages | `uv run python -m scripts.pipeline.build_gold` |
| Cloud | Archival, restoration, migration, publication and sharing | `uv run python -m scripts.cloud.archive_sources --help` |
| Diagnostics | Explicit inspection and resource-measurement helpers | `uv run python -m scripts.diagnostics.inspect_pdf_pair --help` |
| Legacy | Older import helpers retained for focused tests and callers | Import the qualified module; these are not production stages. |

The supported end-to-end entry point is still:

```bash
uv run --locked python run_pipeline.py --help
uv run --locked python -m moto_sport_bmw_pipeline --help
```

The Airflow DAG uses the root launcher for processing stages and qualified
cloud modules for restoration and publication. No scheduled workflow was enabled
by this reorganization. Business SQL execution order is defined by Python calls.

## Verification status

The publication checkout passed the complete standard suite: 448 tests and
97 subtests, including six command-help checks. No test was excluded.
All 38 SQL files retained their original contents. The source-data pipeline and
remote operations were not executed.

## Previous command and import locations

Replace `python <old-file>.py` with `python -m <module>`.
For imports, use the module listed below. These commands are repository tools;
they are not added to the installed package's console entry points.

| Previous root file | Current module | Source |
| --- | --- | --- |
| `download.py` | `scripts.pipeline.download` | [Source](pipeline/download.py) |
| `build_bronze.py` | `scripts.pipeline.build_bronze` | [Source](pipeline/build_bronze.py) |
| `build_classification_bronze.py` | `scripts.pipeline.build_classification_bronze` | [Source](pipeline/build_classification_bronze.py) |
| `build_gold.py` | `scripts.pipeline.build_gold` | [Source](pipeline/build_gold.py) |
| `archive_sources.py` | `scripts.cloud.archive_sources` | [Source](cloud/archive_sources.py) |
| `restore_sources.py` | `scripts.cloud.restore_sources` | [Source](cloud/restore_sources.py) |
| `publish_motherduck.py` | `scripts.cloud.publish_motherduck` | [Source](cloud/publish_motherduck.py) |
| `migrate_motherduck_schema.py` | `scripts.cloud.migrate_motherduck_schema` | [Source](cloud/migrate_motherduck_schema.py) |
| `configure_motherduck_share.py` | `scripts.cloud.configure_motherduck_share` | [Source](cloud/configure_motherduck_share.py) |
| `analyze_bronze.py` | `scripts.diagnostics.analyze_bronze` | [Source](diagnostics/analyze_bronze.py) |
| `analyze_classification.py` | `scripts.diagnostics.analyze_classification` | [Source](diagnostics/analyze_classification.py) |
| `inspect_source.py` | `scripts.diagnostics.inspect_source` | [Source](diagnostics/inspect_source.py) |
| `inspect_manifest.py` | `scripts.diagnostics.inspect_manifest` | [Source](diagnostics/inspect_manifest.py) |
| `inspect_json_sql.py` | `scripts.diagnostics.inspect_json_sql` | [Source](diagnostics/inspect_json_sql.py) |
| `inspect_classification.py` | `scripts.diagnostics.inspect_classification` | [Source](diagnostics/inspect_classification.py) |
| `inspect_classification_csv.py` | `scripts.diagnostics.inspect_classification_csv` | [Source](diagnostics/inspect_classification_csv.py) |
| `inspect_pdf_pair.py` | `scripts.diagnostics.inspect_pdf_pair` | [Source](diagnostics/inspect_pdf_pair.py) |
| `inspect_marts.py` | `scripts.diagnostics.inspect_marts` | [Source](diagnostics/inspect_marts.py) |
| `inspect_quality.py` | `scripts.diagnostics.inspect_quality` | [Source](diagnostics/inspect_quality.py) |
| `memory_probe.py` | `scripts.diagnostics.memory_probe` | [Source](diagnostics/memory_probe.py) |
| `file_integrity.py` | `scripts.legacy.file_integrity` | [Source](legacy/file_integrity.py) |
| `manifest_validation.py` | `scripts.legacy.manifest_validation` | [Source](legacy/manifest_validation.py) |
| `race_metrics.py` | `scripts.legacy.race_metrics` | [Source](legacy/race_metrics.py) |
| `run_publication.py` | `scripts.legacy.run_publication` | [Source](legacy/run_publication.py) |
| `silver_writer.py` | `scripts.legacy.silver_writer` | [Source](legacy/silver_writer.py) |
