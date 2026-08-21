# Rendering Engine

Version: 1.0.0

---

# Overview

The Rendering Engine converts formatted Markdown into a rich, interactive document preview.

It is responsible only for rendering.

No formatting or export logic exists inside the rendering layer.

---

# Responsibilities

The Rendering Engine is responsible for:

- Markdown Rendering
- Syntax Highlighting
- Mathematical Equations
- Tables
- Images
- Links
- Block Quotes
- Lists
- Live Preview

---

# Rendering Flow

```
Raw AI Response

↓

Formatter API

↓

Formatted Markdown

↓

React Markdown

↓

Custom Renderers

↓

Live Preview
```

---

# Technologies

- React Markdown
- Remark GFM
- Remark Math
- Rehype KaTeX
- React Syntax Highlighter

---

# Renderer Components

Current renderer components:

- Heading
- CodeBlock
- InlineCode
- MarkdownTable
- BlockQuote
- Link

Future renderers:

- Image
- Video
- Mermaid
- Alert Box
- Callout
- Footnote
- Emoji
- Diagram

---

# Preview Component

The Preview component acts as the rendering container.

Responsibilities

- Receive Markdown
- Render HTML
- Display Live Preview
- Provide Export Source

---

# Live Preview

The preview updates automatically.

```
User Input

↓

Debounce

↓

Formatter API

↓

Markdown

↓

Preview
```

---

# Supported Markdown

- Headings
- Paragraphs
- Bold
- Italic
- Lists
- Tables
- Links
- Images
- Inline Code
- Code Blocks
- Block Quotes
- Horizontal Rules
- Task Lists
- Mathematical Equations

---

# Design Principles

- Component Driven
- Reusable
- Stateless Rendering
- High Performance
- Easy to Extend

---

# Future Improvements

- Mermaid Diagrams
- Flowcharts
- Mind Maps
- Interactive Tables
- Copy Code Button
- Line Numbers
- Code Folding
- Theme Switching
- Dark Mode Rendering

---

# Current Status

Markdown Rendering

✅ Complete

Syntax Highlighting

✅ Complete

Math Rendering

✅ Complete

Tables

✅ Complete

Live Preview

✅ Complete

Rendering Engine

✅ Stable