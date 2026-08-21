"""
---------------------------------------------------------
File : ExportService.py

MathsPaste Backend

Export Service
---------------------------------------------------------
"""

from app.exporters.DocxExporter import DocxExporter
from app.exporters.HtmlExporter import HtmlExporter
from app.exporters.MarkdownExporter import MarkdownExporter
from app.exporters.PdfExporter import PdfExporter
from app.schemas.export import ExportContext
from app.schemas.export_result import ExportResult


class ExportService:

    _exporters = {
        "html": HtmlExporter(),
        "pdf": PdfExporter(),
        "docx": DocxExporter(),
        "markdown": MarkdownExporter(),
    }

    @classmethod
    def export(
        cls,
        export_type: str,
        context: ExportContext,
    ) -> ExportResult:

        exporter = cls._exporters.get(
            export_type
        )

        if exporter is None:
            raise ValueError(
                f"Unsupported export type: {export_type}"
            )

        return exporter.export(context)