"""
---------------------------------------------------------
File: MarkdownRenderer.py
Project: MathsPaste

Description:
Converts Markdown into HTML.

Responsibilities:
    • Convert Markdown → HTML
    • Enable useful Markdown extensions
    • Return HTML fragment (NOT full HTML page)

NOTE:
This class does NOT generate a complete HTML document.
HtmlExporter is responsible for wrapping this fragment
inside the final HTML template.
---------------------------------------------------------
"""

import markdown


class MarkdownRenderer:
    """
    Markdown rendering utility.
    """

    # Extensions enabled for Markdown conversion
    EXTENSIONS = [
        "extra",               # Tables, footnotes, etc.
        "codehilite",          # Syntax highlighting
        "fenced_code",         # Triple backtick code blocks
        "tables",              # Markdown tables
        "toc",                 # Table of contents support
        "pymdownx.superfences" # Better fenced code blocks
    ]

    @classmethod
    def render(
        cls,
        markdown_text: str,
    ) -> str:
        """
        Convert Markdown into HTML.

        Parameters
        ----------
        markdown_text : str
            Clean markdown text.

        Returns
        -------
        str
            HTML fragment.
        """

        return markdown.markdown(
            markdown_text,
            extensions=cls.EXTENSIONS,
            output_format="html5",
        )