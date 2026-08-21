"""
---------------------------------------------------------
File : test_math_normalizer.py

MathsPaste Backend

MathNormalizer Test Suite

These tests define the expected behavior of the
MathNormalizer before it is integrated into the
existing formatter pipeline.
---------------------------------------------------------
"""
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1]),
)

import pytest

from app.services.math_normalizer import MathNormalizer


# =========================================================
# BASIC EXISTING MARKDOWN MATH
# =========================================================


def test_existing_inline_math_is_preserved():
    """
    Existing Markdown inline math must remain unchanged.
    """

    text = "Einstein equation is $E = mc^2$."

    result = MathNormalizer.normalize(text)

    assert result == text


def test_existing_display_math_is_preserved():
    """
    Existing Markdown display math must remain unchanged.
    """

    text = """$$
\\int_0^1 x^2 dx = \\frac{1}{3}
$$"""

    result = MathNormalizer.normalize(text)

    assert result == text


# =========================================================
# LATEX DELIMITERS
# =========================================================


def test_parentheses_math_is_normalized():
    """
    Convert \\( ... \\) into inline Markdown math.
    """

    text = r"The result is \(x^2 + y^2 = z^2\)."

    result = MathNormalizer.normalize(text)

    assert result == (
        "The result is $x^2 + y^2 = z^2$."
    )


def test_square_bracket_latex_is_normalized():
    """
    Convert \\[ ... \\] into display Markdown math.
    """

    text = r"""\[
x^2 + y^2 = z^2
\]"""

    result = MathNormalizer.normalize(text)

    assert result == """$$
x^2 + y^2 = z^2
$$"""


# =========================================================
# AI SQUARE-BRACKET MATH
# =========================================================


def test_ai_integral_square_brackets():
    """
    Convert AI-style [ ... ] integral into display math.
    """

    text = r"[ \int x e^x dx ]"

    result = MathNormalizer.normalize(text)

    assert result == """$$
\\int x e^x dx
$$"""


def test_ai_boxed_equation():
    """
    Convert AI-style boxed equation into display math.
    """

    text = (
        r"[ \boxed{\int xe^x dx=e^x(x-1)+C} ]"
    )

    result = MathNormalizer.normalize(text)

    assert result == """$$
\\boxed{\\int xe^x dx=e^x(x-1)+C}
$$"""


def test_ai_fraction():
    """
    Convert AI-style fraction into display math.
    """

    text = (
        r"[ \frac{-b \pm \sqrt{b^2-4ac}}{2a} ]"
    )

    result = MathNormalizer.normalize(text)

    assert result == """$$
\\frac{-b \\pm \\sqrt{b^2-4ac}}{2a}
$$"""


def test_ai_summation():
    """
    Convert AI-style summation into display math.
    """

    text = (
        r"[ \sum_{i=1}^{n} i = "
        r"\frac{n(n+1)}{2} ]"
    )

    result = MathNormalizer.normalize(text)

    assert result == """$$
\\sum_{i=1}^{n} i = \\frac{n(n+1)}{2}
$$"""


def test_ai_limit():
    """
    Convert AI-style limit into display math.
    """

    text = (
        r"[ \lim_{x \to 0} "
        r"\frac{\sin x}{x} = 1 ]"
    )

    result = MathNormalizer.normalize(text)

    assert result == """$$
\\lim_{x \\to 0} \\frac{\\sin x}{x} = 1
$$"""


# =========================================================
# FALSE POSITIVE PROTECTION
# =========================================================


def test_normal_square_brackets_are_preserved():
    """
    Normal square-bracket text must not become math.
    """

    text = "[Important information]"

    result = MathNormalizer.normalize(text)

    assert result == text


def test_normal_input_output_brackets_are_preserved():
    """
    Ordinary [input] and [output] text must remain unchanged.
    """

    text = (
        "The algorithm uses [input] and [output] values."
    )

    result = MathNormalizer.normalize(text)

    assert result == text


def test_markdown_task_list_is_preserved():
    """
    Markdown task-list syntax must not be modified.
    """

    text = """- [ ] Task one
- [x] Task two"""

    result = MathNormalizer.normalize(text)

    assert result == text


# =========================================================
# CODE PROTECTION
# =========================================================


def test_python_code_block_is_protected():
    """
    Math-looking content inside Python code must remain
    completely unchanged.
    """

    text = r'''```python
values = [x^2 for x in numbers]
formula = "[ \\int x dx ]"
```'''

    result = MathNormalizer.normalize(text)

    assert result == text


def test_javascript_code_block_is_protected():
    """
    Math-looking content inside JavaScript code must remain
    completely unchanged.
    """

    text = r'''```javascript
const equation = "[ \\frac{x}{2} ]";
console.log(equation);
```'''

    result = MathNormalizer.normalize(text)

    assert result == text


def test_inline_code_is_protected():
    """
    Math-looking inline code must not be normalized.
    """

    text = r"Use `[ \int x dx ]` in the command."

    result = MathNormalizer.normalize(text)

    assert result == text


# =========================================================
# MIXED CONTENT
# =========================================================


def test_mixed_mathematical_content():
    """
    Mathematical expressions should be normalized while
    surrounding prose remains unchanged.
    """

    text = r"""The solution is:

[ \int x e^x dx ]

Using integration by parts:

$$
\int u\,dv = uv-\int v\,du
$$

The final answer is:

[ \boxed{e^x(x-1)+C} ]"""

    result = MathNormalizer.normalize(text)

    assert (
        r"$$" in result
    )

    assert (
        r"\int x e^x dx" in result
    )

    assert (
        r"\int u\,dv = uv-\int v\,du"
        in result
    )

    assert (
        r"\boxed{e^x(x-1)+C}"
        in result
    )

    assert "The solution is:" in result

    assert "The final answer is:" in result


# =========================================================
# MULTIPLE EQUATIONS
# =========================================================


def test_multiple_equations_remain_separate():
    """
    Multiple square-bracket equations must remain separate.
    """

    text = r"""[ u=x ]

[ du=dx ]

[ dv=e^x dx ]

[ v=e^x ]"""

    result = MathNormalizer.normalize(text)

    assert result.count("$$") == 8

    assert r"\nu=x" not in result

    assert r"u=x" in result
    assert r"du=dx" in result
    assert r"dv=e^x dx" in result
    assert r"v=e^x" in result


# =========================================================
# MULTILINE MATH
# =========================================================


def test_multiline_square_bracket_math():
    """
    Multiline AI-style math must be normalized correctly.
    """

    text = r"""[
\frac{-b \pm \sqrt{b^2 - 4ac}}
{2a}
]"""

    result = MathNormalizer.normalize(text)

    assert result == r"""$$
\frac{-b \pm \sqrt{b^2 - 4ac}}
{2a}
$$"""


# =========================================================
# UNICODE MATH
# =========================================================


def test_unicode_math_is_supported():
    """
    Unicode mathematical expressions should be recognized.
    """

    text = "[ ∫ x² dx = x³/3 + C ]"

    result = MathNormalizer.normalize(text)

    assert result == """$$
∫ x² dx = x³/3 + C
$$"""


# =========================================================
# GREEK LETTERS
# =========================================================


def test_greek_letter_latex_is_preserved():
    """
    Greek-letter LaTeX commands must remain intact.
    """

    text = r"[ \alpha + \beta = \gamma ]"

    result = MathNormalizer.normalize(text)

    assert result == """$$
\\alpha + \\beta = \\gamma
$$"""


# =========================================================
# MATRIX
# =========================================================


def test_matrix_math_is_preserved():
    """
    Matrix LaTeX must remain intact after normalization.
    """

    text = r"""[
\begin{matrix}
1 & 2 \\
3 & 4
\end{matrix}
]"""

    result = MathNormalizer.normalize(text)

    assert result == r"""$$
\begin{matrix}
1 & 2 \\
3 & 4
\end{matrix}
$$"""


# =========================================================
# EMPTY INPUT
# =========================================================


def test_empty_input():
    """
    Empty input must return empty output.
    """

    result = MathNormalizer.normalize("")

    assert result == ""


# =========================================================
# IDEMPOTENCY
# =========================================================


def test_normalization_is_idempotent():
    """
    Running normalization twice must produce the same result
    as running it once.
    """

    text = r"[ \int x e^x dx ]"

    first = MathNormalizer.normalize(text)

    second = MathNormalizer.normalize(first)

    assert second == first


# =========================================================
# NO CONTENT LOSS
# =========================================================


def test_non_mathematical_content_is_preserved():
    """
    Normalization must not silently remove ordinary content.
    """

    text = """# Integration

This is an explanation.

- First step
- Second step

> Important note

[ \int x dx ]

Final answer."""

    result = MathNormalizer.normalize(text)

    assert "# Integration" in result
    assert "This is an explanation." in result
    assert "- First step" in result
    assert "- Second step" in result
    assert "> Important note" in result
    assert "Final answer." in result
    assert r"\int x dx" in result


# =========================================================
# REAL-WORLD INTEGRATION RESPONSE
# =========================================================


def test_real_world_integration_response():
    """
    Regression test based on the real AI integration response
    that previously failed in the PDF export pipeline.
    """

    text = r"""### Example:

[ \int x e^x,dx ]

Isme Integration by Parts lagega.

### Step 1: Formula yaad rakho

Integration by Parts ka formula:

[ \int u,dv = uv-\int v,du ]

### Step 2: (u) aur (dv) choose karo

Hamare paas:

[ x e^x ]

Usually polynomial (x) ko (u) lete hain aur exponential ko (dv):

[ u=x ]

[ dv=e^x dx ]

### Step 3: (du) aur (v) nikalo

(u=x) ko differentiate karo:

[ du=dx ]

(dv=e^x dx) ko integrate karo:

[ v=e^x ]

### Final Answer

[ \boxed{\int xe^x dx=e^x(x-1)+C} ]"""

    result = MathNormalizer.normalize(text)

    assert "### Example:" in result
    assert "Integration by Parts lagega." in result
    assert "### Step 1: Formula yaad rakho" in result
    assert "### Step 2: (u) aur (dv) choose karo" in result
    assert "### Step 3: (du) aur (v) nikalo" in result
    assert "### Final Answer" in result

    assert r"\int x e^x,dx" in result
    assert r"\int u,dv = uv-\int v,du" in result
    assert r"u=x" in result
    assert r"du=dx" in result
    assert r"dv=e^x dx" in result
    assert r"v=e^x" in result
    assert r"\boxed{\int xe^x dx=e^x(x-1)+C}" in result