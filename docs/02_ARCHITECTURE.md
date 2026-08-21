# System Architecture

Version: 1.0.0

---

# Overview

MathsPaste follows a modular layered architecture.

Each layer has a single responsibility.

```
User

↓

Frontend

↓

Backend API

↓

Service Layer

↓

Engine Layer

↓

Output
```

This architecture makes the project scalable, maintainable and easy to extend.

---

# High Level Architecture

```
                User
                  │
                  ▼
        React Frontend (UI)
                  │
                  ▼
      FastAPI REST API Layer
                  │
                  ▼
        Business Service Layer
                  │
                  ▼
        Rendering / Export Engine
                  │
                  ▼
         Generated Documents
```

---

# Frontend Architecture

```
Pages

↓

Components

↓

Services

↓

Core

↓

Backend API
```

## Components

Responsible for:

- UI
- Rendering
- User Interaction

Components never contain business logic.

---

## Services

Responsible for:

- API communication
- HTTP requests
- Data exchange

---

## Core

Contains reusable engines.

Example

```
ExportManager

↓

HtmlExporter

↓

PdfExporter

↓

DocxExporter
```

---

# Backend Architecture

```
API

↓

Services

↓

Exporters

↓

Output
```

---

## API Layer

Responsible for

- HTTP Requests
- Validation
- File Response

Contains zero business logic.

---

## Service Layer

Responsible for

- Business Logic
- Export Selection
- Error Handling

Never generates documents directly.

---

## Export Layer

Responsible for

- HTML
- PDF
- DOCX
- Markdown

Every exporter follows the same interface.

---

# Rendering Engine

```
Markdown

↓

React Markdown

↓

Renderer Components

↓

Preview
```

Supported Renderers

- Heading
- Code Block
- Inline Code
- Table
- Image
- Link
- Block Quote
- Lists
- Math

---

# Export Engine

```
Preview

↓

Export Manager

↓

Export Context

↓

Exporter

↓

Generated File
```

Supported Exporters

- HTML
- PDF (Planned)
- DOCX (Planned)
- Markdown (Planned)

---

# Backend Export Flow

```
POST /export/html

↓

Export API

↓

ExportService

↓

HtmlExporter

↓

ExportResult

↓

FileResponse
```

---

# Folder Structure

```
backend/

app/

api/

services/

exporters/

schemas/

core/

frontend/

src/

components/

core/

services/

pages/

docs/
```

---

# Project Principles

The architecture follows

- Single Responsibility Principle
- Separation of Concerns
- Reusability
- Clean Code
- Layered Architecture
- Type Safety
- Future Scalability

---

# Future Expansion

The current architecture supports adding

- PNG Export
- JPEG Export
- EPUB Export
- LaTeX Export
- Browser Extension
- VS Code Extension
- Desktop Application
- Team Collaboration
- Cloud Storage

without major architectural changes.

---

# Architecture Status

Frontend

✅ Stable

Backend

✅ Stable

Rendering Engine

✅ Stable

Export Engine

🟡 In Progress

PDF Engine

🟡 Planned

Overall Architecture

✅ Production Ready