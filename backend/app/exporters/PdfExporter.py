"""
---------------------------------------------------------
File : PdfExporter.py

MathsPaste Backend

Professional PDF Exporter

Uses Playwright to generate production-quality PDFs.
---------------------------------------------------------
"""

from pathlib import Path
from uuid import uuid4

from playwright.sync_api import Page

from app.core.constants import PDF_EXPORT_DIRECTORY
from app.core.playwright import PlaywrightManager
from app.exporters.BaseExporter import BaseExporter
from app.schemas.export import ExportContext
from app.schemas.export_result import ExportResult
from app.utils.temp_file import TempFile


class PdfExporter(BaseExporter):
    """
    Professional PDF Exporter.
    """

    EXPORT_DIRECTORY = Path(
        PDF_EXPORT_DIRECTORY
    )

    def __init__(self):
        """
        Create export directory.
        """

        self.EXPORT_DIRECTORY.mkdir(
            parents=True,
            exist_ok=True,
        )

    def export(
        self,
        context: ExportContext,
    ) -> ExportResult:
        """
        Main PDF export pipeline.
        """

        html = self._build_document(
            context,
        )

        temp_html = TempFile.create(
            suffix=".html",
            content=html,
        )

        output_pdf = (
            self.EXPORT_DIRECTORY
            / f"{context.file_name}_{uuid4().hex}.pdf"
        )

        try:
            self._render_pdf(
                temp_html,
                output_pdf,
                context,
            )

            return ExportResult(
                file_path=output_pdf,
                file_name=output_pdf.name,
                mime_type="application/pdf",
                file_size=output_pdf.stat().st_size,
            )

        finally:
            TempFile.delete(
                temp_html,
            )

    def _render_pdf(
        self,
        html_file: Path,
        output_pdf: Path,
        context: ExportContext,
    ):
        """
        Render HTML into PDF using Playwright.
        """

        page = PlaywrightManager.new_page()

        try:
            self._prepare_page(
                page,
                html_file,
            )

            self._generate_pdf(
                page,
                output_pdf,
                context,
            )

        finally:
            page.close()

    def _prepare_page(
        self,
        page: Page,
        html_file: Path,
    ):
        """
        Prepare Playwright page before PDF rendering.
        """

        page.set_viewport_size(
            {
                "width": 1440,
                "height": 2200,
            }
        )

        page.emulate_media(
            media="print",
        )

        page.goto(
            html_file.resolve().as_uri(),
            wait_until="networkidle",
        )

        page.wait_for_timeout(
            300,
        )

        page.add_style_tag(
            content="""
html {
    background: white;
}

body {
    background: white;
    margin: 0;
    padding: 0;
    print-color-adjust: exact;
    -webkit-print-color-adjust: exact;
}

/*
---------------------------------------------------------
Export-only UI controls

Elements marked with data-export-ignore="true"
remain visible in the website preview but are hidden
when generating the PDF.
---------------------------------------------------------
*/

[data-export-ignore="true"] {
    display: none !important;
}

img {
    max-width: 100%;
    height: auto;
    page-break-inside: avoid;
}

table {
    page-break-inside: auto;
}

tr {
    page-break-inside: avoid;
}

pre {
    page-break-inside: avoid;
    overflow: hidden;
}

code {
    white-space: pre-wrap;
}

blockquote {
    page-break-inside: avoid;
}

h1,
h2,
h3,
h4,
h5,
h6 {
    page-break-after: avoid;
}
"""
        )

    def _generate_pdf(
        self,
        page: Page,
        output_pdf: Path,
        context: ExportContext,
    ):
        """
        Generate professional PDF.
        """

        options = self._pdf_options(
            context,
        )

        page.pdf(
            path=str(output_pdf),
            **options,
        )

    def _build_document(
        self,
        context: ExportContext,
    ) -> str:
        """
        Build complete HTML document used by Playwright.
        """

        return f"""<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">

<meta
    name="viewport"
    content="width=device-width, initial-scale=1.0"
>

<title>{context.title}</title>

<style>

@page {{
    size: A4;
    margin: 20mm 15mm;
}}

html {{
    background: white;
}}

body {{
    margin: 0;
    padding: 0;
    color: #1e293b;
    background: white;
    font-family:
        Inter,
        Arial,
        Helvetica,
        sans-serif;
    font-size: 16px;
    line-height: 1.8;
}}

img {{
    max-width: 100%;
    height: auto;
}}

table {{
    width: 100%;
    border-collapse: collapse;
    margin: 24px 0;
}}

th,
td {{
    border: 1px solid #d1d5db;
    padding: 10px;
}}

pre {{
    overflow-x: auto;
    border-radius: 12px;
    padding: 16px;
    background: #0f172a;
    color: white;
}}

code {{
    font-family:
        Consolas,
        monospace;
}}

blockquote {{
    margin: 24px 0;
    padding-left: 16px;
    border-left: 4px solid #2563eb;
    color: #475569;
}}

hr {{
    border: none;
    border-top: 1px solid #e5e7eb;
    margin: 32px 0;
}}

footer {{
    margin-top: 60px;
    padding-top: 20px;
    border-top: 1px solid #e5e7eb;
    color: #64748b;
    font-size: 13px;
}}

</style>

</head>

<body>

{context.html}

<footer>

Generated by MathsPaste

<br>

Version:
{context.app_version}

<br>

Created:
{context.created_at.strftime("%Y-%m-%d %H:%M:%S")}

</footer>

</body>

</html>
"""

    def _header_template(
        self,
        title: str,
    ) -> str:
        """
        PDF header template.
        """

        return f"""
<div
style="
width: 100%;
font-size: 10px;
padding: 0 20px;
color: #64748b;
display: flex;
justify-content: space-between;
align-items: center;
border-bottom: 1px solid #e5e7eb;
">

<span>{title}</span>

<span>MathsPaste</span>

</div>
"""

    def _footer_template(
        self,
    ) -> str:
        """
        PDF footer template.
        """

        return """
<div
style="
width: 100%;
font-size: 10px;
padding: 0 20px;
color: #64748b;
display: flex;
justify-content: center;
">

<span>
Page
<span class="pageNumber"></span>
of
<span class="totalPages"></span>
</span>

</div>
"""

    def _pdf_options(
        self,
        context: ExportContext,
    ) -> dict:
        """
        Centralized Playwright PDF options.
        """

        return {
            "format": "A4",
            "print_background": True,
            "prefer_css_page_size": True,
            "display_header_footer": True,
            "header_template": self._header_template(
                context.title,
            ),
            "footer_template": self._footer_template(),
            "margin": {
                "top": "22mm",
                "bottom": "22mm",
                "left": "15mm",
                "right": "15mm",
            },
            "outline": False,
        }