# Export Engine

Version: 1.0.0

---

# Overview

The Export Engine converts rendered AI content into downloadable document formats.

The architecture is modular, allowing new exporters to be added with minimal code changes.

---

# Responsibilities

The Export Engine is responsible for:

- HTML Export
- PDF Export
- DOCX Export
- Markdown Export
- Future Export Formats

---

# Architecture

```
Preview

↓

ExportButtons

↓

ExportManager

↓

ExportContext

↓

Backend API

↓

ExportService

↓

Exporter

↓

ExportResult

↓

Download
```

---

# Frontend

## ExportManager

Responsible for

- Selecting export format
- Creating ExportContext
- Calling the backend

---

## ExportContext

Shared export object.

Contains

- html
- fileName
- title
- appVersion
- createdAt

---

## Export Types

Supported

- html
- pdf
- docx
- markdown

---

# Backend

## ExportService

Acts as the dispatcher.

Responsible for

- Selecting exporter
- Delegating export request
- Returning ExportResult

Contains no document generation logic.

---

## BaseExporter

Defines the standard exporter interface.

Every exporter implements

```
export(context)
```

---

# Current Exporters

## HTML

Status

✅ Implemented

---

## PDF

Status

🚧 Planned

Technology

- Playwright

---

## DOCX

Status

🚧 Planned

Technology

- python-docx

---

## Markdown

Status

🚧 Planned

---

# ExportResult

Every exporter returns the same object.

Contains

- file_path
- file_name
- mime_type
- file_size
- created_at
- success

---

# Export Flow

```
User

↓

Export Button

↓

ExportManager

↓

POST /export/{format}

↓

ExportService

↓

Exporter

↓

ExportResult

↓

Browser Download
```

---

# Advantages

- Modular
- Easy to maintain
- Reusable
- Easy to test
- Easy to extend
- Future-proof

---

# Future Exporters

- PNG
- JPEG
- SVG
- EPUB
- LaTeX
- ODT
- ZIP
- Print

---

# Development Status

Export Architecture

✅ Complete

HTML Export

✅ Complete

Backend Pipeline

✅ Complete

PDF Export

🚧 Planned

DOCX Export

🚧 Planned