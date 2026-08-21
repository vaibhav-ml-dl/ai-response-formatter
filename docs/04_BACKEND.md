# Backend Documentation

Version: 1.0.0

---

# Purpose

The backend is responsible for formatting, validation, export processing and document generation.

---

# Technology Stack

- Python
- FastAPI
- Pydantic
- Uvicorn

Future

- Playwright
- python-docx

---

# Folder Structure

```text
app/

api/

services/

exporters/

schemas/

core/

utils/
```

---

# API Layer

Responsible for

- HTTP Requests
- Validation
- File Responses

Contains no business logic.

---

# Services

Responsible for

- Business Logic
- Export Selection
- Error Handling

Current Services

- FormatterService
- ExportService

---

# Exporters

Every exporter inherits from BaseExporter.

Current Exporters

- HtmlExporter
- PdfExporter
- DocxExporter
- MarkdownExporter

---

# Schemas

Shared data contracts.

Current Schemas

- ExportContext
- ExportResult

---

# Core

Contains

- constants.py
- settings.py

---

# Export Flow

```text
Request

↓

API

↓

ExportService

↓

Exporter

↓

ExportResult

↓

FileResponse
```

---

# Principles

- Single Responsibility
- Modular Design
- Strategy Pattern
- Reusable Components
- Clean Architecture

---

# Current Status

Backend

✅ Stable

Formatter

✅ Stable

Export Engine

🟡 HTML Ready

PDF

🚧 Planned

DOCX

🚧 Planned