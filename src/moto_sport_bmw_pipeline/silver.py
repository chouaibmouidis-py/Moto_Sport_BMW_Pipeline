"""Transform Bronze documents and reject invalid Silver keys using existing SQL."""

from pathlib import Path
from .quality import validate_classification_keys, validate_pdf_pit_stop_keys, validate_classification_gaps


def transform_sessions(connection, project_directory: Path):

    sessions_query_path = (
        project_directory / "sql" / "silver/sessions.sql"
    )

    sessions = connection.sql(
        sessions_query_path.read_text(encoding="utf-8")
    )
    sessions.create_view("silver_sessions")

    session_key_check_path = (
        project_directory / "sql" / "quality/check_session_keys.sql"
    )

    missing_session_keys, duplicate_session_keys = connection.sql(
        session_key_check_path.read_text(encoding="utf-8")
    ).fetchone()

    if missing_session_keys > 0:
        raise ValueError("Silver sessions rejected: missing key values")

    if duplicate_session_keys > 0:
        raise ValueError("Silver sessions rejected: duplicate keys")

    return sessions

def transform_car_entries(connection, project_directory: Path):

    car_entries_query_path = (
        project_directory / "sql" / "silver/car_entries.sql"
    )

    car_entries = connection.sql(
        car_entries_query_path.read_text(encoding="utf-8")
    )
    car_entries.create_view("silver_car_entries")

    car_entry_key_check_path = (
        project_directory
        / "sql"
        / "quality/check_missing_car_entry_keys.sql"
    )

    missing_car_entry_key_count = connection.sql(
        car_entry_key_check_path.read_text(encoding="utf-8")
    ).fetchone()[0]

    if missing_car_entry_key_count > 0:
        raise ValueError("Silver car entries rejected: missing key values")

    car_entry_duplicate_check_path = (
        project_directory
        / "sql"
        / "quality/check_duplicate_car_entry_keys.sql"
    )

    duplicate_car_entry_key_count = connection.sql(
        car_entry_duplicate_check_path.read_text(encoding="utf-8")
    ).fetchone()[0]

    if duplicate_car_entry_key_count > 0:
        raise ValueError("Silver car entries rejected: duplicate keys")
    return car_entries

def transform_driver_entries(connection, project_directory: Path):

    driver_entries_query_path = (
        project_directory / "sql" / "silver/driver_entries.sql"
    )

    driver_entries = connection.sql(
        driver_entries_query_path.read_text(encoding="utf-8")
    )
    driver_entries.create_view("silver_driver_entries")


    driver_key_check_path = (
        project_directory / "sql" / "quality/check_driver_entry_keys.sql"
    )

    missing_driver_keys, duplicate_driver_keys = connection.sql(
        driver_key_check_path.read_text(encoding="utf-8")
    ).fetchone()

    if missing_driver_keys > 0:
        raise ValueError("Silver drivers rejected: missing key values")

    if duplicate_driver_keys > 0:
        raise ValueError("Silver drivers rejected: duplicate keys")

    return driver_entries

def transform_pit_stops(connection, project_directory: Path):
    silver_query_path = (
        project_directory / "sql" / "silver/pit_stops.sql"
    )

    converted = connection.sql(
        silver_query_path.read_text(encoding="utf-8")
    )
    converted.create_view("silver_pit_stops")

    key_check_path = (
        project_directory / "sql" / "quality/check_missing_pit_stop_keys.sql"
    )

    invalid_key_count = connection.sql(
        key_check_path.read_text(encoding="utf-8")
        ).fetchone()[0]

    if invalid_key_count > 0:
        raise ValueError("Silver rejected: missing key values")

    duplicate_check_path = (
        project_directory / "sql" / "quality/check_duplicate_pit_stop_keys.sql"
    )

    duplicate_key_count = connection.sql(
        duplicate_check_path.read_text(encoding="utf-8")
        ).fetchone()[0]

    if duplicate_key_count > 0:
        raise ValueError("Silver rejected: duplicate keys")

    return converted

def transform_classification(connection, project_directory):
    query_path = (
        project_directory / "sql" / "silver/classification.sql"
    )
    query = query_path.read_text(encoding="utf-8")

    parser_path = project_directory / "sql" / "common/create_duration_parser.sql"
    connection.execute(parser_path.read_text(encoding="utf-8"))

    classification = connection.sql(query)

    classification.create_view("silver_classification")

    checks = (
        (
            "quality/check_missing_classification_keys.sql",
            "Classification rejected: missing key values",
        ),
        (
            "quality/check_duplicate_classification_keys.sql",
            "Classification rejected: duplicate keys",
        ),
    )

    for filename, error_message in checks:
        check_path = project_directory / "sql" / filename
        check_query = check_path.read_text(encoding="utf-8")
        issue_count = connection.sql(check_query).fetchone()[0]

        if issue_count > 0:
            raise ValueError(error_message)

    return classification


def transform_classification_csv(connection, project_directory: Path):
    """Normalize fields from the loaded classification CSV Bronze relation."""

    validate_classification_keys(
        connection,
        source_view="bronze_classification_csv",
    )

    query_path = (
        project_directory
        / "sql"
        / "silver/classification_csv.sql"
    )

    connection.execute(
        (
        project_directory
        / "sql"
        / "common/create_duration_parser.sql"
        ).read_text(encoding="utf-8")
    )

    classification = connection.sql(
        query_path.read_text(encoding="utf-8")
    )

    classification.create_view("silver_classification_csv")

    validate_classification_gaps(connection)

    return classification

def transform_pdf_pit_stops(connection, project_directory: Path):
    """Convert Bronze PDF stop durations while retaining provenance and locations."""
    parser_path = (
        project_directory
        / "sql"
        / "common/create_duration_parser.sql"
    )
    connection.execute(parser_path.read_text(encoding="utf-8"))

    query_path = (
        project_directory
        / "sql"
        / "silver/pdf_pit_stops.sql"
    )
    stops = connection.sql(
        query_path.read_text(encoding="utf-8")
    )
    stops.create_view("silver_pdf_pit_stops")
    validate_pdf_pit_stop_keys(connection)

    return stops
