"""Re-export file verification through scripts.legacy.file_integrity.

The SHA-256 verification implementation lives in
src/moto_sport_bmw_pipeline/integrity.py. Edit that file to change behavior.
"""

from moto_sport_bmw_pipeline.integrity import verify_local_file
