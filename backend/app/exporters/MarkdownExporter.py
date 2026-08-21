"""
---------------------------------------------------------
File : MarkdownExporter.py

MathsPaste Backend

Markdown Exporter

Placeholder implementation.
---------------------------------------------------------
"""

from app.exporters.BaseExporter import BaseExporter
from app.schemas.export import ExportContext


class MarkdownExporter(BaseExporter):
    """
    Markdown Exporter
    """

    def export(
        self,
        context: ExportContext,
    ):
        raise NotImplementedError(
            "Markdown Exporter is not implemented yet."
        )