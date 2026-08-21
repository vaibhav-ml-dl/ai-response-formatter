"""
---------------------------------------------------------
File : export_result.py

MathsPaste Backend

Export Result Schema

Represents the result returned by every exporter.
---------------------------------------------------------
"""

from datetime import datetime
from pathlib import Path

from pydantic import BaseModel, Field


class ExportResult(BaseModel):
    """
    Standard export result returned by all exporters.
    """

    file_path: Path = Field(
        ...,
        description="Absolute or relative path of the exported file.",
    )

    file_name: str = Field(
        ...,
        description="Exported file name.",
    )

    mime_type: str = Field(
        ...,
        description="File MIME type.",
    )

    file_size: int = Field(
        ...,
        description="File size in bytes.",
    )

    created_at: datetime = Field(
        default_factory=datetime.now,
        description="Export creation timestamp.",
    )

    success: bool = Field(
        default=True,
        description="Whether export completed successfully.",
    )