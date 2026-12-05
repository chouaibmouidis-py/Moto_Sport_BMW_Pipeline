"""Check relocated command entry points without reading sports data."""

from pathlib import Path
import subprocess
import sys

import pytest


@pytest.mark.parametrize(
    "module",
    [
        "scripts.pipeline.build_gold",
        "scripts.cloud.archive_sources",
        "scripts.cloud.restore_sources",
        "scripts.diagnostics.analyze_bronze",
        "scripts.diagnostics.inspect_json_sql",
        "scripts.diagnostics.inspect_pdf_pair",
    ],
)
def test_command_help_runs_from_repository_root(module):
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, "-m", module, "--help"],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=20,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "usage:" in result.stdout.lower()
