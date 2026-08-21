"""
---------------------------------------------------------
File : export.py

MathsPaste Backend

Export Schemas

Pydantic models used by the export system.
---------------------------------------------------------
"""

from datetime import datetime

from pydantic import BaseModel, Field


class ExportContext(BaseModel):
    """
    Shared export context used by all exporters.
    """

    html: str = Field(
        ...,
        description="Rendered HTML content."
    )

    file_name: str = Field(
        default="mathspaste",
        description="Output file name without extension."
    )

    title: str = Field(
        default="MathsPaste Export",
        description="Document title."
    )

    app_version: str = Field(
        default="1.0.0",
        description="Application version."
    )

    created_at: datetime = Field(
        default_factory=datetime.now,
        description="Export creation time."
    )