"""Sharing is disabled unless an explicit, committed permission covers it."""

import json
import subprocess
from unittest.mock import Mock

import pytest

from scripts.cloud import configure_motherduck_share as sharing


@pytest.fixture
def rights_project(tmp_path, monkeypatch):
    monkeypatch.setattr(sharing, "PROJECT_DIR", tmp_path, raising=False)
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    return tmp_path


@pytest.fixture
def permission():
    return {
        "status": "granted",
        "rights_holder": "Synthetic test rights holder",
        "granted_on": "2026-01-01",
        "written_reference": "Synthetic fixture, not a real authorization",
        "scope": {
            "database": "bmw_analytics",
            "share": "bmw_gold",
            "grantee_role": "explorer",
            "all_database_contents": True,
            "automatic_updates": True,
            "operations": ["cloud_retention", "data_sharing"],
        },
    }


@pytest.fixture
def save_permission(rights_project):
    def save(document, *, commit=True):
        path = rights_project / "config/motherduck_share_authorization.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(document), encoding="utf-8")
        if commit:
            subprocess.run(
                ["git", "-C", str(rights_project), "add", str(path)], check=True
            )
            subprocess.run(
                [
                    "git",
                    "-C",
                    str(rights_project),
                    "-c",
                    "user.name=Rights test",
                    "-c",
                    "user.email=rights@example.invalid",
                    "-c",
                    "commit.gpgsign=false",
                    "commit",
                    "-qm",
                    "Synthetic permission fixture",
                ],
                check=True,
            )
        return path

    return save


def test_missing_permission_refuses_before_token_or_connection(
    rights_project, monkeypatch
):
    prompt = Mock(side_effect=AssertionError("Must not request a token"))
    connect = Mock(side_effect=AssertionError("Must not connect"))
    monkeypatch.delenv("motherduck_token", raising=False)
    monkeypatch.setattr(sharing.getpass, "getpass", prompt)
    monkeypatch.setattr(sharing.duckdb, "connect", connect)
    with pytest.raises(PermissionError, match="Sharing blocked"):
        sharing.main()
    prompt.assert_not_called()
    connect.assert_not_called()


def test_direct_call_cannot_bypass_gate(rights_project):
    connection = Mock()
    with pytest.raises(PermissionError, match="Sharing blocked"):
        sharing.configure_share(connection)
    connection.execute.assert_not_called()


def test_uncommitted_permission_is_rejected(
    rights_project, permission, save_permission
):
    save_permission(permission, commit=False)
    with pytest.raises(PermissionError, match="committed"):
        sharing.configure_share(Mock())


def test_modified_permission_is_rejected(rights_project, permission, save_permission):
    path = save_permission(permission)
    permission["written_reference"] = "Changed locally"
    path.write_text(json.dumps(permission), encoding="utf-8")
    with pytest.raises(PermissionError, match="committed"):
        sharing.configure_share(Mock())


@pytest.mark.parametrize("field", ["rights_holder", "written_reference", "granted_on"])
def test_missing_evidence_is_rejected(
    rights_project, permission, save_permission, field
):
    permission.pop(field)
    save_permission(permission)
    with pytest.raises(PermissionError, match="Sharing blocked"):
        sharing.configure_share(Mock())


@pytest.mark.parametrize(
    "field,value",
    [
        ("database", "another_database"),
        ("share", "another_share"),
        ("grantee_role", "admin"),
        ("all_database_contents", False),
        ("automatic_updates", False),
        ("operations", ["data_sharing"]),
    ],
)
def test_insufficient_scope_is_rejected(
    rights_project, permission, save_permission, field, value
):
    permission["scope"][field] = value
    save_permission(permission)
    connection = Mock()
    with pytest.raises(PermissionError, match="scope"):
        sharing.configure_share(connection)
    connection.execute.assert_not_called()


@pytest.mark.parametrize(
    "field,value",
    [
        ("status", "pending"),
        ("status", "revoked"),
        ("granted_on", "2099-01-01"),
        ("granted_on", "not-a-date"),
        ("rights_holder", " "),
        ("written_reference", " "),
    ],
)
def test_invalid_evidence_is_rejected(
    rights_project, permission, save_permission, field, value
):
    permission[field] = value
    save_permission(permission)
    with pytest.raises(PermissionError, match="Sharing blocked"):
        sharing.configure_share(Mock())


def test_malformed_json_is_rejected(rights_project, save_permission):
    path = save_permission({})
    path.write_text("{", encoding="utf-8")
    subprocess.run(["git", "-C", str(rights_project), "add", str(path)], check=True)
    with pytest.raises(PermissionError, match="Sharing blocked"):
        sharing.configure_share(Mock())


def test_committed_permission_allows_only_expected_share_sql(
    rights_project, permission, save_permission
):
    save_permission(permission)
    connection = Mock()
    sharing.configure_share(connection)
    statements = [call.args[0] for call in connection.execute.call_args_list]
    assert len(statements) == 2
    assert "CREATE SHARE IF NOT EXISTS bmw_gold" in statements[0]
    assert "ACCESS RESTRICTED" in statements[0]
    assert "GRANT READ ON SHARE bmw_gold TO ROLE explorer" in statements[1]
