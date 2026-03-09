"""
Coordinate stage 1: PDF -> Markdown extraction.

Stage responsibility:
- receive a SourceDocument
- recover text from the PDF
- use OCR fallback where needed
- reconstruct provisional Markdown
- emit an ExtractedDocument with diagnostics

This file must not:
- perform text repair
- enforce repository schema
- render HTML
"""

def extract_document(...):
    # Receive SourceDocument and extraction configuration.
    # Read PDF pages in deterministic source order.
    # Attempt native text extraction for each page.
    # Invoke OCR fallback only for pages with missing or unusable text.
    # Preserve page-level extraction metadata.
    # Reconstruct provisional Markdown conservatively.
    # Build ExtractedDocument model.
    # Attach diagnostics and return the result.
    pass
