# API Documentation

Version: 1.0.0

---

# Overview

The backend exposes REST APIs for formatting AI responses and exporting documents.

All APIs return JSON or downloadable files.

---

# Base URL

```
http://localhost:8000
```

---

# Endpoints

## Health Check

### GET /

Purpose

Check whether the backend is running.

Response

```json
{
    "success": true,
    "message": "MathsPaste Backend Running",
    "version": "1.0.0"
}
```

---

## Formatter API

### POST /formatter

Purpose

Formats raw AI responses into clean Markdown.

Request

```json
{
    "text": "..."
}
```

Response

```json
{
    "success": true,
    "formatted_text": "..."
}
```

---

## HTML Export

### POST /export/html

Purpose

Exports rendered HTML.

Request

```json
{
    "html": "<h1>Hello</h1>",
    "file_name": "mathspaste",
    "title": "MathsPaste Export",
    "app_version": "1.0.0"
}
```

Response

```
HTML File Download
```

---

## PDF Export

### POST /export/pdf

Status

🚧 Planned

---

## DOCX Export

### POST /export/docx

Status

🚧 Planned

---

# Response Codes

| Code | Meaning |
|------|---------|
|200|Success|
|400|Bad Request|
|404|Not Found|
|500|Internal Server Error|

---

# API Flow

```
Client

↓

API

↓

Validation

↓

Service

↓

Exporter

↓

Response
```

---

# Future APIs

- PNG Export
- Markdown Export
- Batch Export
- User Authentication
- Usage Analytics
- Cloud Storage

---

# API Status

Formatter API

✅ Complete

HTML Export

🟡 Complete (Backend)

PDF Export

🚧 Planned

DOCX Export

🚧 Planned