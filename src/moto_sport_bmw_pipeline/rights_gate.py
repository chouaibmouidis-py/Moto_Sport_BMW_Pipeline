"""Fail closed unless committed evidence covers the exact sharing operation."""

import json
import subprocess
from datetime import date
from pathlib import Path

AUTHORIZATION_PATH = Path("config/motherduck_share_authorization.json")
REQUIRED_SCOPE = {
    "database": "bmw_analytics",
    "share": "bmw_gold",
    "grantee_role": "explorer",
    "all_database_contents": True,
    "automatic_updates": True,
    "operations": ["cloud_retention", "data_sharing"],
}


def require_share_authorization(project_directory):
    """Check versioned evidence, not the legal authenticity of the permission."""
    require_committed_authorization(
        project_directory, AUTHORIZATION_PATH, REQUIRED_SCOPE, "Sharing"
    )


def require_archive_authorization(project_directory):
    require_committed_authorization(
        project_directory,
        Path("config/motherduck_archive_authorization.json"),
        {
            "database": "bmw_analytics",
            "all_source_files": True,
            "operations": ["cloud_retention"],
        },
        "Cloud archive",
    )


def require_publication_authorization(project_directory):
    require_committed_authorization(
        project_directory,
        Path("config/motherduck_publication_authorization.json"),
        {
            "database": "bmw_analytics",
            "all_gold_contents": True,
            "operations": ["cloud_retention", "derived_statistics_publication"],
        },
        "Gold publication",
    )


def require_committed_authorization(
    project_directory, relative_path, required_scope, action
):
    """Validate exact scope and unchanged committed evidence for one operation."""
    root = Path(project_directory).resolve()
    path = root / relative_path
    try:
        if path.resolve() != path or not path.is_file():
            raise ValueError("authorization file missing or symbolic")
        content = path.read_bytes()
        document = json.loads(content)
        if not isinstance(document, dict):
            raise ValueError("authorization must be an object")
        if document.get("status") != "granted":
            raise ValueError("status must be granted")
        for field in ("rights_holder", "written_reference", "granted_on"):
            value = document.get(field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"missing or invalid {field}")
        granted_on = date.fromisoformat(document["granted_on"])
        if granted_on > date.today():
            raise ValueError("grant date is in the future")
        scope = document.get("scope")
        if not isinstance(scope, dict) or scope != required_scope:
            raise ValueError("scope does not cover the exact operation")
        # JSON booleans must not be replaced by integer 1 (True == 1 in Python).
        if any(
            isinstance(value, bool) and scope[key] is not value
            for key, value in required_scope.items()
        ):
            raise ValueError("scope requires explicit boolean consent")
    except (OSError, ValueError, TypeError) as error:
        raise PermissionError(f"{action} blocked: {error}") from error

    try:
        repository = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--show-toplevel"],
            capture_output=True,
            check=True,
        )
        if Path(repository.stdout.decode().strip()).resolve() != root:
            raise ValueError("authorization must belong to this repository")
        committed = subprocess.run(
            ["git", "-C", str(root), "show", f"HEAD:{relative_path.as_posix()}"],
            capture_output=True,
            check=True,
        )
        if committed.stdout != content:
            raise ValueError("file differs from committed evidence")
        subprocess.run(
            [
                "git",
                "-C",
                str(root),
                "diff",
                "--cached",
                "--quiet",
                "HEAD",
                "--",
                relative_path.as_posix(),
            ],
            capture_output=True,
            check=True,
        )
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise PermissionError(
            f"{action} blocked: authorization must match the committed file in this repository"
        ) from error
