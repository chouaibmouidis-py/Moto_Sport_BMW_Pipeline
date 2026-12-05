# BMW Motorsport — Traceable Race Analytics

A Python, SQL and DuckDB pipeline that transforms IMSA race reports into
traceable participant and pit-stop datasets. Developed independently of BMW
and IMSA.

> **Demonstration suspended.** Sports-data display and automated publication are
> suspended pending source-use permission clarification. GitHub workflows have
> been removed; cloud retention remains under review. See the
> [current permission status](docs/source_permissions_status.fr.md).

## What the project does

- Ingests JSON, CSV and PDF reports through one source manifest.
- Separates Raw preservation, Bronze extraction, Silver normalization and Gold outputs.
- Checks source fingerprints, keys, relationships and Parquet round trips.
- Preserves missing observations, source discrepancies and correction provenance.
- Keeps the previous active output when candidate validation fails.

Historical scope: **34 races, 1,453 participants and 140 BMW entries**, covering
Daytona 2022 and selected 2023–2025 reports. These are documented results, not a
currently available public data service.

## Architecture

```text
Source manifest → Raw → Bronze → Silver and quality reports → Gold
Python orchestration · DuckDB transformations · Parquet storage
```

## Navigate the repository

| Location | Responsibility |
| --- | --- |
| [src/](src/moto_sport_bmw_pipeline/) | Reusable pipeline logic, validation and publication |
| [scripts/](scripts/README.md) | Commands grouped into pipeline, cloud, diagnostics and legacy helpers |
| [sql/](sql/README.md) | Queries grouped by responsibility, without execution-order numbering |
| [tests/](tests/) | Automated correctness and failure-handling checks |
| [config/](config/README.fr.md) | Source manifest and configuration contracts |
| [docs/](docs/project_overview.md) | Detailed results, measurements, operating instructions and limitations |

## Start locally

With Python 3.12+ and uv, from the repository root:

```bash
uv sync --locked
uv run --locked python run_pipeline.py --help
```

The shared launcher remains at the root. Other commands use
`uv run --locked python -m scripts.<group>.<command>`; see the
[command guide](scripts/README.md). Remote operations retain their authorization checks.

## Read further

[Detailed overview and measured results](docs/project_overview.md) ·
[Execution reference](docs/project_reference.md) ·
[Code map](docs/code_map.md) ·
[Source permissions](docs/source_reuse_inventory.fr.md)

Public documentation is in English; historical `.fr.md` paths remain unchanged.
Original code and documentation: [Apache License 2.0](LICENSE), with scope and
third-party attribution in [NOTICE](NOTICE).
