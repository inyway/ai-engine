"""
Content Classification Service.

This module is a thin wrapper around ai_core.content.classify_content.
NO LLM logic, prompts, or classification rules should exist here.
All intelligence lives in ai-core.
"""

from ai_core.content import ContentClassifyInput, ContentClassifyOutput, classify_content


def classify_page(
    url: str,
    title: str | None = None,
    text: str = "",
    meta: dict | None = None,
    schema_type: str | None = None,
) -> ContentClassifyOutput:
    """
    Classify a web page into a structured content type.

    This function delegates entirely to ai-core's classify_content.
    It exists only to provide a simple function interface for the router.

    Args:
        url: URL of the page
        title: Page title (optional)
        text: Main text content
        meta: Meta tags dict (optional)
        schema_type: Schema.org type (optional)

    Returns:
        ContentClassifyOutput with main_type, subtype, confidence, reasoning
    """
    input_obj = ContentClassifyInput(
        url=url,
        title=title,
        text=text,
        meta=meta,
        schema_type=schema_type,
    )

    return classify_content(input_obj)
