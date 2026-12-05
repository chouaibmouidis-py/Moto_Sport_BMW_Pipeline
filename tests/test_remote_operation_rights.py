"""Remote retention and publication fail before acquiring or modifying data."""

import json
import subprocess
from unittest.mock import Mock

import pytest

from scripts.cloud import archive_sources
from scripts.cloud import publish_motherduck
from moto_sport_bmw_pipeline.rights_gate import (
    require_archive_authorization,
    require_publication_authorization,
)


@pytest.mark.parametrize(
    "validator,filename,scope",
    [
        (
            require_archive_authorization,
            "motherduck_archive_authorization.json",
            {
                "database": "bmw_analytics",
                "all_source_files": True,
                "operations": ["cloud_retention"],
            },
        ),
        (
            require_publication_authorization,
            "motherduck_publication_authorization.json",
            {
                "database": "bmw_analytics",
                "all_gold_contents": True,
                "operations": ["cloud_retention", "derived_statistics_publication"],
            },
        ),
    ],
)
@pytest.mark.parametrize("case", ["accepted", "wrong_scope", "uncommitted", "modified"])
def test_operation_requires_its_own_committed_scope(
    tmp_path, validator, filename, scope, case
):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    path = tmp_path / "config" / filename
    path.parent.mkdir()
    if case == "wrong_scope":
        scope = {**scope, "database": "different_database"}
    document = {
        "status": "granted",
        "rights_holder": "Synthetic test holder",
        "written_reference": "Synthetic fixture only",
        "granted_on": "2026-01-01",
        "scope": scope,
    }
    path.write_text(json.dumps(document), encoding="utf-8")
    if case != "uncommitted":
        subprocess.run(["git", "-C", str(tmp_path), "add", str(path)], check=True)
        subprocess.run(
            [
                "git",
                "-C",
                str(tmp_path),
                "-c",
                "user.name=Rights test",
                "-c",
                "user.email=rights@example.invalid",
                "-c",
                "commit.gpgsign=false",
                "commit",
                "-qm",
                "Synthetic operation permission",
            ],
            check=True,
        )
    if case == "modified":
        path.write_text(
            json.dumps({**document, "written_reference": "Changed"}), encoding="utf-8"
        )
    if case == "accepted":
        assert validator(tmp_path) is None
    else:
        with pytest.raises(PermissionError, match="blocked"):
            validator(tmp_path)


@pytest.mark.parametrize("argv", [[], ["--pin"]])
def test_archive_refuses_before_manifest_token_or_connection(
    tmp_path, monkeypatch, argv
):
    monkeypatch.setattr(archive_sources, "PROJECT_DIR", tmp_path)
    prompt = Mock(side_effect=AssertionError("Token must not be requested"))
    connect = Mock(side_effect=AssertionError("Connection must not open"))
    monkeypatch.setattr(archive_sources.getpass, "getpass", prompt)
    monkeypatch.setattr(archive_sources.duckdb, "connect", connect)
    with pytest.raises(PermissionError, match="blocked"):
        archive_sources.main(argv)
    prompt.assert_not_called()
    connect.assert_not_called()


def test_publication_refuses_before_local_run_token_or_connection(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(publish_motherduck, "PROJECT_DIR", tmp_path)
    prompt = Mock(side_effect=AssertionError("Token must not be requested"))
    connect = Mock(side_effect=AssertionError("Connection must not open"))
    monkeypatch.setattr(publish_motherduck.getpass, "getpass", prompt)
    monkeypatch.setattr(publish_motherduck.duckdb, "connect", connect)
    with pytest.raises(PermissionError, match="blocked"):
        publish_motherduck.main()
    prompt.assert_not_called()
    connect.assert_not_called()


def test_direct_archive_write_is_blocked(tmp_path, monkeypatch):
    monkeypatch.setattr(archive_sources, "PROJECT_DIR", tmp_path)
    connection = Mock()
    with pytest.raises(PermissionError, match="blocked"):
        archive_sources.store_archive_file(connection, {})
    connection.execute.assert_not_called()


def test_direct_publication_is_blocked(tmp_path, monkeypatch):
    monkeypatch.setattr(publish_motherduck, "PROJECT_DIR", tmp_path)
    connection = Mock()
    with pytest.raises(PermissionError, match="blocked"):
        publish_motherduck.publish_gold(connection, tmp_path / "missing.parquet", "run")
    connection.read_parquet.assert_not_called()
    connection.execute.assert_not_called()
