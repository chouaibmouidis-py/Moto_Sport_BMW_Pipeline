"""Validate source pairing, parent links and participant preservation; build quality views."""

from pathlib import Path


def validate_entry_links(connection, project_directory: Path):

    matched_driver_count = connection.sql("""
        SELECT COUNT(*)
        FROM silver_driver_entries AS drivers
        JOIN silver_car_entries AS cars
            ON drivers.source_id = cars.source_id
            AND drivers.bronze_sha256 = cars.bronze_sha256
            AND drivers.source_entry_index = cars.source_entry_index
    """).fetchone()[0]

    expected_driver_count = connection.table(
        "silver_driver_entries"
    ).count("*").fetchone()[0]

    if matched_driver_count != expected_driver_count:
        raise ValueError(
            "Silver rejected: drivers do not match car entries"
        )

    matched_stops_query_path = (
        project_directory
        / "sql"
        / "quality/check_matched_pit_stops.sql"
    )

    matched_stop_count = connection.sql(
        matched_stops_query_path.read_text(encoding="utf-8")
    ).fetchone()[0]

    expected_stop_count = connection.table(
        "silver_pit_stops"
    ).count("*").fetchone()[0]

    if matched_stop_count != expected_stop_count:
        raise ValueError(
            "Silver rejected: pit stops do not match car entries"
        )

    return matched_driver_count, matched_stop_count

def build_session_quality(connection, project_directory: Path):
    query_path = (
        project_directory / "sql" / "quality/session_quality_summary.sql"
    )

    session_quality = connection.sql(
        query_path.read_text(encoding="utf-8")
    )
    session_quality.create_view("session_quality_summary")

    return session_quality

def build_total_duration_quality(connection, project_directory: Path):
    query_path = (
        project_directory / "sql" / "quality/total_pit_duration_quality.sql"
    )

    total_duration_quality = connection.sql(
        query_path.read_text(encoding="utf-8")
    )
    total_duration_quality.create_view("total_pit_duration_quality")

    return total_duration_quality

def build_source_pairs(connection, project_directory: Path):
    source_pairs_path = (
        project_directory
        / "sql"
        / "quality/classification_pit_stop_sources.sql"
    )

    source_pairs = connection.sql(
        source_pairs_path.read_text(encoding="utf-8")
    )
    source_pairs.create_view("classification_pit_stop_sources")

    ambiguous_pairs = connection.sql("""
        SELECT
            classification_source_id,
            COUNT(*) AS candidate_count
        FROM classification_pit_stop_sources
        GROUP BY classification_source_id
        HAVING COUNT(*) > 1
    """).fetchall()

    if ambiguous_pairs:
        raise ValueError(
            f"Source pairing rejected: multiple pit-stop reports "
            f"for the same classification: {ambiguous_pairs}"
        )
    missing_pairs = connection.sql("""
        SELECT sources.source_id
        FROM source_sessions AS sources
        LEFT JOIN classification_pit_stop_sources AS pairs
            ON sources.source_id = pairs.classification_source_id
        WHERE sources.document_type = 'classification'
            AND pairs.classification_source_id IS NULL
    """).fetchall()

    if missing_pairs:
        raise ValueError(
            f"Source pairing rejected: missing pit-stop report "
            f"for classifications: {missing_pairs}"
        )
    return source_pairs

def validate_pit_stop_classification_links(connection, classification_view: str) -> None:
    """Reject stops absent from the classification paired with their report."""
    quoted_classification = '"' + classification_view.replace('"', '""') + '"'
    orphan_stops = connection.sql(f"""
        SELECT DISTINCT counts.source_id, counts.car_number
        FROM pit_stop_counts_by_car AS counts
        LEFT JOIN classification_pit_stop_sources AS pairs
            ON counts.source_id = pairs.pit_stop_source_id
        LEFT JOIN {quoted_classification} AS classification
            ON classification.source_id = pairs.classification_source_id
            AND classification.car_number = counts.car_number
        WHERE classification.source_id IS NULL
        ORDER BY counts.source_id, counts.car_number
    """).fetchall()

    if orphan_stops:
        raise ValueError(
            f"Pit-stop links rejected: stops without classification: {orphan_stops}"
        )


def validate_race_car_summary(connection) -> None:
    missing_key_count = connection.sql("""
        SELECT COUNT(*)
        FROM race_car_summary
        WHERE source_id IS NULL
           OR bronze_sha256 IS NULL
           OR car_number IS NULL
    """).fetchone()[0]

    if missing_key_count > 0:
        raise ValueError(
            "Race car summary rejected: missing key values"
        )

    duplicate_keys = connection.sql("""
        SELECT
            source_id,
            bronze_sha256,
            car_number,
            COUNT(*) AS occurrence_count
        FROM race_car_summary
        GROUP BY source_id, bronze_sha256, car_number
        HAVING COUNT(*) > 1
    """).fetchall()

    if duplicate_keys:
        raise ValueError(
            "Race car summary rejected: duplicate keys"
        )

    missing_participants, unexpected_participants = connection.sql("""
        WITH missing AS (
            SELECT source_id, bronze_sha256, car_number
            FROM silver_classification
            EXCEPT
            SELECT source_id, bronze_sha256, car_number
            FROM race_car_summary
        ),
        unexpected AS (
            SELECT source_id, bronze_sha256, car_number
            FROM race_car_summary
            EXCEPT
            SELECT source_id, bronze_sha256, car_number
            FROM silver_classification
        )
        SELECT
            (SELECT COUNT(*) FROM missing),
            (SELECT COUNT(*) FROM unexpected)
    """).fetchone()

    if missing_participants > 0 or unexpected_participants > 0:
        raise ValueError(
            "Race car summary rejected: participant keys differ"
        )

    missing_context_count = connection.sql("""
        SELECT COUNT(*)
        FROM race_car_summary
        WHERE NULLIF(TRIM(championship), '') IS NULL
           OR season IS NULL
           OR NULLIF(TRIM(event_id), '') IS NULL
           OR NULLIF(TRIM(session_id), '') IS NULL
    """).fetchone()[0]

    if missing_context_count > 0:
        raise ValueError(
            "Race car summary rejected: missing session context"
        )

def validate_classification_keys(connection, source_view="classification_csv"):
    """Reject missing or duplicate cleaned car numbers in one classification."""
    quoted_view = '"' + source_view.replace('"', '""') + '"'
    missing_count = connection.sql(f"""
        SELECT COUNT(*)
        FROM {quoted_view}
        WHERE NULLIF(TRIM(NUMBER), '') IS NULL
    """).fetchone()[0]

    if missing_count > 0:
        raise ValueError(
            "Classification CSV rejected: missing car number"
        )

    duplicate_count = connection.sql(f"""
        WITH duplicate_numbers AS (
            SELECT NULLIF(TRIM(NUMBER), '') AS car_number
            FROM {quoted_view}
            GROUP BY car_number
            HAVING COUNT(*) > 1
        )
        SELECT COUNT(*)
        FROM duplicate_numbers
    """).fetchone()[0]

    if duplicate_count > 0:
        raise ValueError(
            "Classification CSV rejected: duplicate car numbers"
        )

def validate_pdf_pit_stop_keys(connection):
    """Reject missing provenance or duplicate versioned PDF stop keys."""
    missing_count = connection.sql("""
        SELECT COUNT(*)
        FROM silver_pdf_pit_stops
        WHERE NULLIF(TRIM(source_id), '') IS NULL
           OR NULLIF(TRIM(pdf_sha256), '') IS NULL
           OR NULLIF(TRIM(bronze_sha256), '') IS NULL
           OR NULLIF(TRIM(car_number), '') IS NULL
           OR pit_number IS NULL
    """).fetchone()[0]

    if missing_count > 0:
        raise ValueError("PDF Silver rejected: missing key or provenance")

    duplicate_count = connection.sql("""
        WITH duplicate_keys AS (
            SELECT
                source_id,
                bronze_sha256,
                car_number,
                pit_number
            FROM silver_pdf_pit_stops
            GROUP BY source_id, bronze_sha256, car_number, pit_number
            HAVING COUNT(*) > 1
        )
        SELECT COUNT(*)
        FROM duplicate_keys
    """).fetchone()[0]

    if duplicate_count > 0:
        raise ValueError("PDF Silver rejected: duplicate stop keys")

def validate_gold_participant_keys(connection):
    """Reject missing or duplicated versioned participant keys."""
    missing_count = connection.sql("""
        SELECT COUNT(*)
        FROM gold_race_car_summary
        WHERE NULLIF(TRIM(source_id), '') IS NULL
           OR NULLIF(TRIM(bronze_sha256), '') IS NULL
           OR NULLIF(TRIM(car_number), '') IS NULL
    """).fetchone()[0]

    if missing_count > 0:
        raise ValueError("Gold rejected: missing participant keys")

    duplicates = connection.sql("""
        SELECT
            source_id,
            bronze_sha256,
            car_number
        FROM gold_race_car_summary
        GROUP BY source_id, bronze_sha256, car_number
        HAVING COUNT(*) > 1
    """).fetchall()

    if duplicates:
        raise ValueError("Gold rejected: duplicate participant keys")

def validate_classification_gaps(connection) -> None:

    filter_gap = connection.sql("""
        SELECT
            COUNT(*) FROM silver_classification_csv
        WHERE
        gap_previous_kind = 'time'
        AND(
            gap_previous_seconds IS NULL
            OR gap_previous_laps IS NOT NULL
            )
        OR
        (
            gap_previous_kind = 'laps'
            AND (
                gap_previous_laps IS NULL
                OR gap_previous_seconds IS NOT NULL
            )
        )
        OR
        (
            gap_previous_kind IN ('missing', 'marker')
            AND (
                gap_previous_seconds IS NOT NULL
                OR gap_previous_laps IS NOT NULL
            )
        )
        OR
        gap_first_kind = 'time'
        AND(
            gap_first_seconds IS NULL
            OR gap_first_laps IS NOT NULL
            )
        OR
        (
            gap_first_kind = 'laps'
            AND (
                gap_first_laps IS NULL
                OR gap_first_seconds IS NOT NULL
            )
        )
        OR
        (
            gap_first_kind IN ('missing', 'marker')
            AND (
                gap_first_seconds IS NOT NULL
                OR gap_first_laps IS NOT NULL
            )
        )
    """).fetchone()[0]

    if filter_gap > 0:
        raise ValueError(f"Classification gaps rejected: {filter_gap} inconsistent rows")

def build_classification_gap_issues(connection):

    gap_issues = connection.sql("""
        SELECT
            source_id,
            bronze_sha256,
            car_number,
            'GAP_FIRST' AS field_name,
            gap_first_raw AS raw_value,
            'unrecognized_gap_format' AS issue_type
        FROM
            silver_classification_csv
        WHERE
            gap_first_kind = 'unrecognized'
        UNION ALL
        SELECT
            source_id,
            bronze_sha256,
            car_number,
            'GAP_PREVIOUS' AS field_name,
            gap_previous_raw AS raw_value,
            'unrecognized_gap_format' AS issue_type
        FROM
            silver_classification_csv
        WHERE
            gap_previous_kind = 'unrecognized'
        """)

    return gap_issues
