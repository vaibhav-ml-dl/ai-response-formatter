"""
---------------------------------------------------------
File : DocxExporter.py

MathsPaste Backend

DOCX Exporter

Placeholder implementation.
---------------------------------------------------------
"""

from app.exporters.BaseExporter import BaseExporter
from app.schemas.export import ExportContext


class DocxExporter(BaseExporter):
    """
    DOCX Exporter
    """

    def export(
        self,
        context: ExportContext,
    ):
        raise NotImplementedError(
            "DOCX Exporter is not implemented yet."
        )