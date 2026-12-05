"""Exercise data transactions locally, independently of share provisioning."""

from pathlib import Path
from unittest.mock import Mock

import duckdb
import pytest

from scripts.cloud import configure_motherduck_share as sharing
from scripts.cloud.configure_motherduck_share import configure_share
from scripts.cloud.publish_motherduck import publish_gold

pytestmark = pytest.mark.usefixtures("local_cloud_operation_permissions")


def test_publishes_data_without_share_commands(tmp_path, connection):
    directory = tmp_path
    connection.execute("ATTACH ':memory:' AS bmw_analytics")
    path = Path(directory) / "summary.parquet"
    connection.sql("SELECT '04' AS car_number").write_parquet(str(path))
    publish_gold(connection, path, "run-a")
    publish_gold(connection, path, "run-a")
    assert connection.sql(
        "SELECT car_number, publication_run_id FROM bmw_analytics.main.race_car_summary"
    ).fetchall() == [("04", "run-a")]


def test_publication_failure_rolls_back_data_and_reference(tmp_path, connection):
    directory = tmp_path
    connection.execute("ATTACH ':memory:' AS bmw_analytics")
    path = Path(directory) / "summary.parquet"
    connection.sql("SELECT '04' AS car_number").write_parquet(str(path))
    publish_gold(connection, path, "run-a")
    # A table blocks replacement by a view, after the candidate was inserted.
    connection.execute("DROP VIEW bmw_analytics.main.race_car_summary")
    connection.execute(
        "CREATE TABLE bmw_analytics.main.race_car_summary (blocked INTEGER)"
    )
    with pytest.raises(duckdb.Error):
        publish_gold(connection, path, "run-b")
    assert connection.sql(
        "SELECT * FROM bmw_analytics.main.current_gold_run"
    ).fetchall() == [("run-a",)]
    assert connection.sql(
        "SELECT DISTINCT publication_run_id FROM bmw_analytics.main.gold_history"
    ).fetchall() == [("run-a",)]


def test_share_configuration_has_no_data_publication_commands(monkeypatch):
    # SQL-only test: the real permission gate has its own temporary-Git tests.
    monkeypatch.setattr(sharing, "require_share_authorization", Mock())
    connection = Mock()
    configure_share(connection)
    commands = [call.args[0].strip() for call in connection.execute.call_args_list]
    assert len(commands) == 2
    assert commands[0].startswith("CREATE SHARE IF NOT EXISTS bmw_gold")
    assert commands[1] == "GRANT READ ON SHARE bmw_gold TO ROLE explorer"


def test_share_failure_is_propagated(monkeypatch):
    monkeypatch.setattr(sharing, "require_share_authorization", Mock())
    connection = Mock()
    connection.execute.side_effect = RuntimeError("Share access denied")
    with pytest.raises(RuntimeError, match="Share access denied"):
        configure_share(connection)
