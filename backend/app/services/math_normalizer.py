"""
---------------------------------------------------------
File : math_normalizer.py

MathsPaste Backend

Math Normalizer

Responsible for detecting and normalizing common
AI-generated mathematical notation.

Important:
- Existing Markdown math is preserved.
- LaTeX delimiters are normalized.
- AI-style [ ... ] mathematical expressions are
  converted to display math.
- Fenced code blocks are protected exactly.
- Inline code is protected.
- Normal square-bracket text is preserved.
- Simple mathematical assignments such as [u=x]
  are supported.
- Normalization is idempotent.
---------------------------------------------------------
"""

import re


class MathNormalizer:
    """
    Normalize mathematical notation found in raw AI
    responses.
    """

    _MATH_INDICATOR_PATTERN = re.compile(
        r"""
        \\(?:frac|sqrt|int|sum|prod|lim|boxed|
        alpha|beta|gamma|delta|theta|lambda|mu|pi|
        sigma|omega|sin|cos|tan|log|ln|
        begin|end|left|right)
        |
        [∫∑∏√∞±≤≥≠≈]
        |
        [\^_]
        """,
        re.IGNORECASE | re.VERBOSE,
    )

    _MATH_ASSIGNMENT_PATTERN = re.compile(
        r"""
        ^\s*
        [A-Za-z]
        [A-Za-z0-9]*
        \s*=\s*
        .+
        $
        """,
        re.VERBOSE,
    )

    @classmethod
    def normalize(
        cls,
        text: str,
    ) -> str:
        """
        Normalize mathematical notation.

        The method does not modify FormatterService.
        """

        if not text:
            return ""

        # -------------------------------------------------
        # Protect fenced code blocks.
        #
        # The original block is stored exactly and restored
        # exactly at the end.
        # -------------------------------------------------

        protected_blocks: list[str] = []

        def protect_code_block(
            match: re.Match[str],
        ) -> str:
            index = len(protected_blocks)

            protected_blocks.append(
                match.group(0)
            )

            return (
                f"@@MATHSPASTE_CODE_BLOCK_{index}@@"
            )

        text = re.sub(
            r"```[^\n]*\n[\s\S]*?```",
            protect_code_block,
            text,
        )

        # -------------------------------------------------
        # Protect inline code.
        # -------------------------------------------------

        protected_inline_code: list[str] = []

        def protect_inline_code(
            match: re.Match[str],
        ) -> str:
            index = len(protected_inline_code)

            protected_inline_code.append(
                match.group(0)
            )

            return (
                f"@@MATHSPASTE_INLINE_CODE_{index}@@"
            )

        text = re.sub(
            r"`[^`\n]+`",
            protect_inline_code,
            text,
        )

        # -------------------------------------------------
        # Normalize \[ ... \]
        # to $$ ... $$
        # -------------------------------------------------

        text = re.sub(
            r"\\\[\s*([\s\S]*?)\s*\\\]",
            cls._convert_display_math,
            text,
        )

        # -------------------------------------------------
        # Normalize \( ... \)
        # to $...$
        # -------------------------------------------------

        text = re.sub(
            r"\\\(\s*([\s\S]*?)\s*\\\)",
            cls._convert_inline_math,
            text,
        )

        # -------------------------------------------------
        # Normalize AI-style [ ... ] math.
        # -------------------------------------------------

        text = re.sub(
            r"\[\s*([\s\S]*?)\s*\]",
            cls._convert_square_bracket_math,
            text,
        )

        # -------------------------------------------------
        # Restore inline code exactly.
        # -------------------------------------------------

        def restore_inline_code(
            match: re.Match[str],
        ) -> str:
            index = int(match.group(1))

            return protected_inline_code[index]

        text = re.sub(
            r"@@MATHSPASTE_INLINE_CODE_(\d+)@@",
            restore_inline_code,
            text,
        )

        # -------------------------------------------------
        # Restore fenced code blocks exactly.
        # -------------------------------------------------

        def restore_code_block(
            match: re.Match[str],
        ) -> str:
            index = int(match.group(1))

            return protected_blocks[index]

        text = re.sub(
            r"@@MATHSPASTE_CODE_BLOCK_(\d+)@@",
            restore_code_block,
            text,
        )

        return text

    @staticmethod
    def _convert_display_math(
        match: re.Match[str],
    ) -> str:
        """
        Convert \\[ ... \\] into $$ ... $$.
        """

        content = match.group(1).strip()

        return (
            "$$\n"
            f"{content}\n"
            "$$"
        )

    @staticmethod
    def _convert_inline_math(
        match: re.Match[str],
    ) -> str:
        """
        Convert \\( ... \\) into $...$.
        """

        content = match.group(1).strip()

        return f"${content}$"

    @classmethod
    def _convert_square_bracket_math(
        cls,
        match: re.Match[str],
    ) -> str:
        """
        Convert [ ... ] into display math only when
        the content contains a strong mathematical signal
        or a mathematical assignment.
        """

        content = match.group(1).strip()

        if not content:
            return match.group(0)

        if not cls._looks_like_math(content):
            return match.group(0)

        return (
            "$$\n"
            f"{content}\n"
            "$$"
        )

    @classmethod
    def _looks_like_math(
        cls,
        content: str,
    ) -> bool:
        """
        Determine whether square-bracket content is
        sufficiently mathematical to normalize.
        """

        # Strong LaTeX / mathematical indicators.
        if cls._MATH_INDICATOR_PATTERN.search(
            content
        ):
            return True

        # Simple mathematical assignments:
        #
        # u=x
        # du=dx
        # dv=e^x dx
        # v=e^x
        #
        # This does NOT classify ordinary text such as:
        #
        # [Important]
        # [input]
        # [output]
        #
        if cls._MATH_ASSIGNMENT_PATTERN.match(
            content
        ):
            return True

        return False