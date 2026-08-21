# MathsPaste MathNormalizer Test Contract

## Purpose

MathNormalizer ka kaam raw AI responses me mathematical
notation ko detect aur normalize karna hai.

MathNormalizer ko existing Markdown, code, text, tables,
links aur other content ko unnecessarily modify nahi karna
chahiye.

---

# 1. Core Principle

MathNormalizer must:

- Detect common AI-generated math delimiters.
- Normalize equivalent math formats into one canonical format.
- Preserve already-correct Markdown math.
- Never modify code blocks.
- Never convert ordinary square-bracket text into math.
- Preserve surrounding prose.
- Preserve mathematical LaTeX commands.
- Never silently delete user content.

Canonical display-math format:

$$
mathematical expression
$$

Canonical inline-math format:

$mathematical expression$

---

# 2. Test Categories

The MathNormalizer must pass all of the following categories:

1. Existing Markdown math
2. LaTeX parentheses
3. LaTeX square brackets
4. AI square-bracket math
5. Inline AI math
6. Display AI math
7. Complex LaTeX
8. Mathematical symbols
9. Normal square brackets
10. Code block protection
11. Inline code protection
12. Mixed content
13. Multiple equations
14. Multiline equations
15. Already-normalized content
16. Invalid/ambiguous content
17. Empty input
18. Unicode mathematical content

---

# 3. Already Correct Inline Math

## Input

Text:

Einstein equation is $E = mc^2$.

## Expected

Text:

Einstein equation is $E = mc^2$.

## Rule

Existing inline math must remain unchanged.

---

# 4. Already Correct Display Math

## Input

$$
\int_0^1 x^2 dx = \frac{1}{3}
$$

## Expected

$$
\int_0^1 x^2 dx = \frac{1}{3}
$$

## Rule

Existing display math must remain unchanged.

---

# 5. LaTeX Parentheses

## Input

The result is \(x^2 + y^2 = z^2\).

## Expected

The result is:

$x^2 + y^2 = z^2$

## Rule

Inline LaTeX parentheses must be normalized to
canonical inline Markdown math.

---

# 6. LaTeX Square Brackets

## Input

\[
x^2 + y^2 = z^2
\]

## Expected

$$
x^2 + y^2 = z^2
$$

## Rule

`\[ ... \]` represents display math.

---

# 7. AI Square-Bracket Math

This is the most important real-world test.

## Input

[ \int x e^x dx ]

## Expected

$$
\int x e^x dx
$$

## Rule

Square brackets containing clear LaTeX/math syntax must be
recognized as mathematical display content.

---

# 8. AI Boxed Equation

## Input

[ \boxed{\int xe^x dx=e^x(x-1)+C} ]

## Expected

$$
\boxed{\int xe^x dx=e^x(x-1)+C}
$$

## Rule

LaTeX commands such as `\boxed` must be preserved.

---

# 9. AI Fraction

## Input

[ \frac{-b \pm \sqrt{b^2-4ac}}{2a} ]

## Expected

$$
\frac{-b \pm \sqrt{b^2-4ac}}{2a}
$$

## Rule

Nested LaTeX expressions must remain intact.

---

# 10. AI Integral

## Input

[ \int_0^1 x^2 dx = \frac{1}{3} ]

## Expected

$$
\int_0^1 x^2 dx = \frac{1}{3}
$$

---

# 11. AI Summation

## Input

[ \sum_{i=1}^{n} i = \frac{n(n+1)}{2} ]

## Expected

$$
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$

---

# 12. AI Limit

## Input

[ \lim_{x \to 0} \frac{\sin x}{x} = 1 ]

## Expected

$$
\lim_{x \to 0} \frac{\sin x}{x} = 1
$$

---

# 13. Normal Square Brackets

This must NOT become math.

## Input

[Important information]

## Expected

[Important information]

## Rule

Ordinary square brackets must remain ordinary text.

---

# 14. Normal List Syntax

This must NOT become math.

## Input

- [ ] Task one
- [x] Task two

## Expected

- [ ] Task one
- [x] Task two

## Rule

Markdown task-list syntax must never be converted.

---

# 15. Code Block Protection

This is critical.

## Input

```python
values = [x^2 for x in numbers]
formula = "[ \\int x dx ]"