"""Expose the standalone download command and its compatibility exports.

Download logic lives in src/moto_sport_bmw_pipeline/raw_download.py.
Running this file calls that module's main function; importing it re-exports
the existing functions and constants through scripts.pipeline.download.
"""

import requests

from moto_sport_bmw_pipeline.raw_download import (
    BASE_URL, RAW_DIR, BRONZE_DIR, SOURCE_FILENAME, download, main,
)


if __name__ == "__main__":
    main()
