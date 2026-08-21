"""
---------------------------------------------------------
File: formatter.py
Project: MathsPaste
Description:
Formatter API endpoints.
---------------------------------------------------------
"""

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.formatter_service import FormatterService


router = APIRouter(
    prefix="/api",
    tags=["Formatter"],
)


class FormatterRequest(BaseModel):
    text: str


class FormatterResponse(BaseModel):
    success: bool
    formatted_text: str


@router.post(
    "/format",
    response_model=FormatterResponse,
)
async def format_response(request: FormatterRequest):

    formatted_text = FormatterService.clean(
        request.text
    )

    return FormatterResponse(
        success=True,
        formatted_text=formatted_text,
    )