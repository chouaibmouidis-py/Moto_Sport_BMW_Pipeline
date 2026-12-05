"""Re-export run-reference helpers through scripts.legacy.run_publication.

The implementations live in src/moto_sport_bmw_pipeline/run_reference.py.
Callers should use the qualified scripts.legacy.run_publication import path.
"""

from pathlib import Path

from moto_sport_bmw_pipeline.run_reference import REQUIRED_OUTPUTS, activate_run, get_current_run
