# Frontend Documentation

Version: 1.0.0

---

# Purpose

The frontend provides a fast, responsive interface for formatting AI-generated content and exporting professional documents.

---

# Technology Stack

- React 19
- TypeScript
- Vite
- Tailwind CSS
- React Markdown
- Remark GFM
- Remark Math
- Rehype KaTeX
- React Syntax Highlighter

---

# Folder Structure

```text
src/

components/

pages/

core/

services/

hooks/

types/

utils/
```

---

# Components

Responsible for

- UI
- Rendering
- User Interaction

---

# Pages

Responsible for

- Application Screens
- State Management
- Component Composition

---

# Core

Contains

- ExportManager
- ExportContext
- ExportTypes
- Exporters

---

# Services

Responsible for

- Backend Communication
- HTTP Requests

---

# Rendering Engine

Supports

- Heading
- Paragraph
- Lists
- Tables
- Images
- Links
- Math
- Code Highlighting
- Block Quotes

---

# Export Flow

```text
Paste

↓

Preview

↓

ExportButtons

↓

ExportManager

↓

Backend
```

---

# Current Status

Frontend

✅ Stable