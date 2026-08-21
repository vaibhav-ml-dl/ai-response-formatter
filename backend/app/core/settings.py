"""
---------------------------------------------------------
File : settings.py

MathsPaste Backend

Application Settings

All configurable values should be defined here.

Do not hardcode configuration values anywhere else.
---------------------------------------------------------
"""

from pathlib import Path


class Settings:
    """
    Global application settings.
    """

    # --------------------------------------------------
    # Application
    # --------------------------------------------------

    DEBUG = True

    HOST = "127.0.0.1"

    PORT = 8000

    # --------------------------------------------------
    # Export
    # --------------------------------------------------

    EXPORT_ROOT = Path("exports")

    HTML_EXPORT_DIR = EXPORT_ROOT / "html"

    PDF_EXPORT_DIR = EXPORT_ROOT / "pdf"

    DOCX_EXPORT_DIR = EXPORT_ROOT / "docx"

    MARKDOWN_EXPORT_DIR = EXPORT_ROOT / "markdown"

    # --------------------------------------------------
    # Temporary Files
    # --------------------------------------------------

    TEMP_DIRECTORY = Path("temp")

    # --------------------------------------------------
    # Limits
    # --------------------------------------------------

    MAX_INPUT_LENGTH = 2_000_000

    MAX_EXPORT_SIZE_MB = 100

    # --------------------------------------------------
    # Future Features
    # --------------------------------------------------

    ENABLE_PLAYWRIGHT = False

    ENABLE_CACHE = False

    ENABLE_WATERMARK = False

    ENABLE_ANALYTICS = False


settings = Settings()