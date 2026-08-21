"""
---------------------------------------------------------
File : export.py

MathsPaste Backend

Export API

Responsible only for handling HTTP requests.

Business logic lives inside ExportService.
---------------------------------------------------------
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.schemas.export import ExportContext
from app.schemas.export_result import ExportResult
from app.services.ExportService import ExportService

router = APIRouter(
    prefix="/export",
    tags=["Export"],
)


@router.post("/html")
def export_html(
    context: ExportContext,
):
    """
    Export rendered HTML.
    """

    try:
        result: ExportResult = ExportService.export(
            export_type="html",
            context=context,
        )

        return FileResponse(
            path=result.file_path,
            filename=result.file_name,
            media_type=result.mime_type,
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        )


@router.post("/pdf")
def export_pdf(
    context: ExportContext,
):
    """
    Export PDF.
    """

    try:
        result: ExportResult = ExportService.export(
            export_type="pdf",
            context=context,
        )

        return FileResponse(
            path=result.file_path,
            filename=result.file_name,
            media_type=result.mime_type,
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        )


@router.post("/docx")
def export_docx(
    context: ExportContext,
):
    """
    Export DOCX.
    """

    try:
        result: ExportResult = ExportService.export(
            export_type="docx",
            context=context,
        )

        return FileResponse(
            path=result.file_path,
            filename=result.file_name,
            media_type=result.mime_type,
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        )