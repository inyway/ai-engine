"""
AI Engine Services.

Thin wrappers around ai-core functions.
NO LLM logic should exist here - only input/output conversion.
"""

from app.services.content_service import classify_page

__all__ = ["classify_page"]
