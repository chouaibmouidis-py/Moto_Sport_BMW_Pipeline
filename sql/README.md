# SQL query map

Queries are grouped by responsibility. Filenames describe their purpose; their
order in a directory does not define execution order. The Python pipeline creates
the prerequisite views and executes the appropriate queries.

| Directory | Responsibility |
| --- | --- |
| `common/` | Shared duration-parsing macro |
| `diagnostics/` | Raw inspection and standalone sample queries |
| `silver/` | Source normalization |
| `quality/` | Key checks, source pairing and discrepancy reports |
| `reference/` | Manufacturer evidence and resolution |
| `marts/` | Participant and pit-stop summaries and enrichment |
| `gold/` | Final cross-season participant schema |

The duration macro in [common/create_duration_parser.sql](common/create_duration_parser.sql)
must be registered on the same DuckDB connection before dependent queries run.
The existing Python builders own this setup.

## Query index and previous filenames

| Previous filename | Current query | Purpose |
| --- | --- | --- |
| `01_inspect_raw.sql` | [diagnostics/inspect_raw.sql](diagnostics/inspect_raw.sql) | Inspect Raw pit stops using the shared duration parser. |
| `03_profile_cars.sql` | [diagnostics/profile_cars.sql](diagnostics/profile_cars.sql) | Profile car attributes and nested driver and pit-stop counts in raw_document. |
| `04_test_text_cleaning.sql` | [diagnostics/test_text_cleaning.sql](diagnostics/test_text_cleaning.sql) | Demonstrate whitespace trimming and empty-string normalization on sample values. |
| `05_test_duration_coverage.sql` | [diagnostics/test_duration_coverage.sql](diagnostics/test_duration_coverage.sql) | Demonstrate duration coverage and averages on synthetic pit-stop data. |
| `06_pit_stop_summary.sql` | [marts/pit_stop_summary.sql](marts/pit_stop_summary.sql) | Summarize stop counts, duration averages and coverage by source, version and car. |
| `07_silver_pit_stops.sql` | [silver/pit_stops.sql](silver/pit_stops.sql) | Flatten Bronze pit-stop entries and normalize durations, clocks and driver references. |
| `08_check_missing_pit_stop_keys.sql` | [quality/check_missing_pit_stop_keys.sql](quality/check_missing_pit_stop_keys.sql) | Count Silver pit stops with missing required key values. |
| `09_check_duplicate_pit_stop_keys.sql` | [quality/check_duplicate_pit_stop_keys.sql](quality/check_duplicate_pit_stop_keys.sql) | Count duplicated pit-stop key groups in Silver. |
| `10_silver_car_entries.sql` | [silver/car_entries.sql](silver/car_entries.sql) | Flatten Bronze car entries while retaining source, version and entry index. |
| `11_check_missing_car_entry_keys.sql` | [quality/check_missing_car_entry_keys.sql](quality/check_missing_car_entry_keys.sql) | Count Silver car entries with missing required key values. |
| `12_check_duplicate_car_entry_keys.sql` | [quality/check_duplicate_car_entry_keys.sql](quality/check_duplicate_car_entry_keys.sql) | Count duplicated Silver car-entry key groups. |
| `13_check_matched_pit_stops.sql` | [quality/check_matched_pit_stops.sql](quality/check_matched_pit_stops.sql) | Count pit stops linked to car entries from the same source and Bronze version. |
| `14_silver_driver_entries.sql` | [silver/driver_entries.sql](silver/driver_entries.sql) | Flatten nested drivers into Silver entries with their parent car provenance. |
| `15_check_driver_entry_keys.sql` | [quality/check_driver_entry_keys.sql](quality/check_driver_entry_keys.sql) | Report missing and duplicate Silver driver-entry keys. |
| `16_silver_sessions.sql` | [silver/sessions.sql](silver/sessions.sql) | Normalize Bronze session metadata, dates and weather into Silver sessions. |
| `17_check_session_keys.sql` | [quality/check_session_keys.sql](quality/check_session_keys.sql) | Report missing and duplicate Silver session keys. |
| `18_session_quality_summary.sql` | [quality/session_quality_summary.sql](quality/session_quality_summary.sql) | Summarize session field quality by source, Bronze version and field. |
| `19_check_pit_stop_driver_links.sql` | [quality/check_pit_stop_driver_links.sql](quality/check_pit_stop_driver_links.sql) | Identify missing, unmatched or ambiguous incoming and outgoing driver references. |
| `20_enriched_pit_stops.sql` | [marts/enriched_pit_stops.sql](marts/enriched_pit_stops.sql) | Enrich pit stops with incoming and outgoing driver names using versioned links. |
| `21_create_duration_parser.sql` | [common/create_duration_parser.sql](common/create_duration_parser.sql) | Define the shared duration parser; return seconds or NULL for invalid input. |
| `22_check_missing_total_pit_durations.sql` | [quality/check_missing_total_pit_durations.sql](quality/check_missing_total_pit_durations.sql) | List unconverted total pit durations and distinguish missing from invalid values. |
| `23_total_pit_duration_quality.sql` | [quality/total_pit_duration_quality.sql](quality/total_pit_duration_quality.sql) | Count missing and invalid total pit durations by source and Bronze version. |
| `24_compare_total_pit_durations.sql` | [quality/compare_total_pit_durations.sql](quality/compare_total_pit_durations.sql) | Compare summed stop durations with the last reported cumulative duration per car. |
| `25_silver_classification.sql` | [silver/classification.sql](silver/classification.sql) | Normalize JSON classification and qualify gaps without mixing seconds and laps. |
| `26_check_missing_classification_keys.sql` | [quality/check_missing_classification_keys.sql](quality/check_missing_classification_keys.sql) | Count classification entries with missing required key values. |
| `27_check_duplicate_classification_keys.sql` | [quality/check_duplicate_classification_keys.sql](quality/check_duplicate_classification_keys.sql) | Count duplicated classification key groups. |
| `28_pit_stop_counts_by_car.sql` | [marts/pit_stop_counts_by_car.sql](marts/pit_stop_counts_by_car.sql) | Count observed pit stops by source, Bronze version and car number. |
| `29_classification_pit_stop_sources.sql` | [quality/classification_pit_stop_sources.sql](quality/classification_pit_stop_sources.sql) | Pair classification and pit-stop sources using shared session metadata. |
| `30_classification_pit_stop_comparison.sql` | [quality/classification_pit_stop_comparison.sql](quality/classification_pit_stop_comparison.sql) | Compare declared and observed stop counts while preserving every classification entry. |
| `31_race_car_summary.sql` | [marts/race_car_summary.sql](marts/race_car_summary.sql) | Enrich participants with declared session context and versioned stop statistics. |
| `32_classification_count_quality.sql` | [quality/classification_count_quality.sql](quality/classification_count_quality.sql) | Summarize count mismatches and their percentage by classification source and version. |
| `33_silver_classification_csv.sql` | [silver/classification_csv.sql](silver/classification_csv.sql) | Normalize CSV classification and qualify gaps without mixing seconds and laps. |
| `34_silver_pdf_pit_stops.sql` | [silver/pdf_pit_stops.sql](silver/pdf_pit_stops.sql) | Convert PDF stop durations while preserving provenance and extraction locations. |
| `35_csv_pdf_race_summary.sql` | [marts/csv_pdf_race_summary.sql](marts/csv_pdf_race_summary.sql) | Preserve CSV participants and attach counts from their paired PDF source version. |
| `36_manufacturer_reference.sql` | [reference/manufacturer_reference.sql](reference/manufacturer_reference.sql) | Resolve unique manufacturer names and flag ambiguous or unnamed identifiers. |
| `37_manufacturer_reference_input.sql` | [reference/manufacturer_reference_input.sql](reference/manufacturer_reference_input.sql) | Extract explicit manufacturer ID/name evidence from Silver reports. |
| `38_enrich_csv_pdf_manufacturers.sql` | [marts/enrich_csv_pdf_manufacturers.sql](marts/enrich_csv_pdf_manufacturers.sql) | Enrich CSV/PDF participants with evidence-based manufacturer names. |
| `39_gold_race_car_summary.sql` | [gold/race_car_summary.sql](gold/race_car_summary.sql) | Stack season participants using explicit, compatible columns. |
