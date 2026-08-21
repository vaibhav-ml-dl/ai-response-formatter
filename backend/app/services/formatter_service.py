"""
---------------------------------------------------------
File : formatter_service.py

MathsPaste Backend

Formatter Service

Responsible for cleaning raw AI responses and passing
mathematical notation through the dedicated MathNormalizer.
---------------------------------------------------------
"""

import re

from app.services.math_normalizer import MathNormalizer


class FormatterService:
    """
    Service responsible for cleaning and normalizing
    raw AI responses.
    """

    @staticmethod
    def clean(
        text: str,
    ) -> str:
        """
        Clean raw AI response.

        Processing order:

        1. Normalize line endings.
        2. Normalize mathematical notation.
        3. Remove excessive blank lines.
        4. Remove trailing spaces.
        5. Return cleaned text.
        """

        if not text:
            return ""

        # -------------------------------------------------
        # Normalize line endings.
        # -------------------------------------------------

        text = text.replace(
            "\r\n",
            "\n",
        )

        text = text.replace(
            "\r",
            "\n",
        )

        # -------------------------------------------------
        # Normalize mathematical notation.
        #
        # MathNormalizer is isolated and independently
        # tested before being used here.
        # -------------------------------------------------

        text = MathNormalizer.normalize(
            text
        )

        # -------------------------------------------------
        # Remove extra blank lines.
        # -------------------------------------------------

        text = re.sub(
            r"\n{3,}",
            "\n\n",
            text,
        )

        # -------------------------------------------------
        # Remove trailing spaces.
        # -------------------------------------------------

        text = "\n".join(
            line.rstrip()
            for line in text.split("\n")
        )

        return text.strip()