# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Format layer — turns raw bytes into LLM-friendly markdown/text."""

from quantmind.preprocess.format.html import html_to_markdown
from quantmind.preprocess.format.pdf import (
    BoundingBox,
    ParsedDocument,
    ParsedPage,
    PdfParseError,
    TextBlock,
    parse_pdf,
    pdf_to_markdown,
)

__all__ = [
    "BoundingBox",
    "ParsedDocument",
    "ParsedPage",
    "PdfParseError",
    "TextBlock",
    "html_to_markdown",
    "parse_pdf",
    "pdf_to_markdown",
]
