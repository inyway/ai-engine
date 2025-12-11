"""
Content Router.

HTTP endpoints for content classification.
Delegates all logic to app.services.content_service (which uses ai-core).

NO LLM logic, prompts, or classification rules should exist here.
"""

from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.content_service import classify_page

router = APIRouter()


# =============================================================================
# Request/Response Models (HTTP Contract)
# =============================================================================


class ContentClassifyRequest(BaseModel):
    """Request body for content classification."""

    url: str = Field(..., description="URL of the page")
    title: str | None = Field(None, description="Page title")
    text: str = Field(..., description="Main text content")
    meta: dict[str, Any] | None = Field(None, description="Meta tags")
    schema_type: str | None = Field(None, alias="schemaType", description="Schema.org type")

    model_config = {
        "populate_by_name": True,
        "json_schema_extra": {
            "examples": [
                {
                    "url": "https://example.com/blog/how-to-use-ai",
                    "title": "How to Use AI",
                    "text": "This is a guide to using AI...",
                    "schemaType": "Article",
                }
            ]
        },
    }


class ContentClassifyResponse(BaseModel):
    """Response body for content classification."""

    main_type: str = Field(..., alias="mainType", description="High-level content type")
    subtype: str = Field(..., alias="contentSubtype", description="Specific category")
    confidence: float = Field(..., alias="contentTypeConfidence", ge=0.0, le=1.0)
    reasoning: str | None = Field(None, description="Classification explanation")

    model_config = {
        "populate_by_name": True,
        "json_schema_extra": {
            "examples": [
                {
                    "mainType": "blog",
                    "contentSubtype": "tutorial",
                    "contentTypeConfidence": 0.92,
                    "reasoning": "URL pattern matches blog content",
                }
            ]
        },
    }


# =============================================================================
# Endpoints
# =============================================================================


@router.post(
    "/classify",
    response_model=ContentClassifyResponse,
    summary="Classify web page content",
    description="Classify a page into a structured content type (blog, product, landing, etc.)",
)
def classify_content_endpoint(request: ContentClassifyRequest) -> ContentClassifyResponse:
    """
    Classify web page content type.

    Uses ai-core's hybrid rule-based + LLM classifier.
    """
    try:
        result = classify_page(
            url=request.url,
            title=request.title,
            text=request.text,
            meta=request.meta,
            schema_type=request.schema_type,
        )

        return ContentClassifyResponse(
            main_type=result.main_type,
            subtype=result.subtype,
            confidence=result.confidence,
            reasoning=result.reasoning,
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Classification failed: {str(e)}",
        )


@router.post(
    "/classify/batch",
    response_model=list[ContentClassifyResponse],
    summary="Batch classify pages",
)
def classify_batch(requests: list[ContentClassifyRequest]) -> list[ContentClassifyResponse]:
    """Classify multiple pages in one request."""
    results = []
    for req in requests:
        try:
            result = classify_page(
                url=req.url,
                title=req.title,
                text=req.text,
                meta=req.meta,
                schema_type=req.schema_type,
            )
            results.append(
                ContentClassifyResponse(
                    main_type=result.main_type,
                    subtype=result.subtype,
                    confidence=result.confidence,
                    reasoning=result.reasoning,
                )
            )
        except Exception as e:
            results.append(
                ContentClassifyResponse(
                    main_type="other",
                    subtype="other",
                    confidence=0.0,
                    reasoning=f"Error: {str(e)}",
                )
            )
    return results
