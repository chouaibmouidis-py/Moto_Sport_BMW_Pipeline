"""Configure dashboard sharing separately from Gold data publication."""

from moto_sport_bmw_pipeline.paths import PROJECT_DIR

import getpass
import logging
import os
from pathlib import Path

import duckdb

from moto_sport_bmw_pipeline.logging_config import configure_logging, log_operation
from moto_sport_bmw_pipeline.rights_gate import require_share_authorization

logger = logging.getLogger("moto_sport_bmw_pipeline.configure_motherduck_share")



def configure_share(connection):
    """Create the share if absent and grant the dashboard role read access."""
    require_share_authorization(PROJECT_DIR)
    connection.execute("""
        CREATE SHARE IF NOT EXISTS bmw_gold
        FROM bmw_analytics (
            ACCESS RESTRICTED,
            VISIBILITY DISCOVERABLE,
            UPDATE AUTOMATIC
        )
    """)
    connection.execute("""
        GRANT READ ON SHARE bmw_gold TO ROLE explorer
    """)


def main():
    require_share_authorization(PROJECT_DIR)
    configure_logging()
    if not os.environ.get("motherduck_token"):
        os.environ["motherduck_token"] = getpass.getpass("Token MotherDuck : ").strip()
    with log_operation(
        logger,
        "Configure MotherDuck dashboard share",
        stage="motherduck_sharing",
        source_id="-",
    ):
        with duckdb.connect("md:bmw_analytics") as connection:
            configure_share(connection)


if __name__ == "__main__":
    main()
