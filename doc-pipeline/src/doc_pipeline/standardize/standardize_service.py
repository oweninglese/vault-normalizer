"""
Coordinate stage 3: vault normalization.

Stage responsibility:
- enforce canonical repository rules
- normalize metadata and structure
- emit CanonicalDocument and diagnostics

This file must not:
- repair OCR artifacts
- reflow paragraphs
- render HTML
"""

def standardize_document(...):
    # Receive CleanedDocument and standardization configuration.
    # Parse and normalize frontmatter.
    # Normalize heading hierarchy and style.
    # Canonicalize tags.
    # Compute canonical filename or slug.
    # Normalize internal link style already present.
    # Validate required metadata and schema constraints.
    # Assemble canonical Markdown.
    # Build CanonicalDocument and attach diagnostics.
    # Return the result.
    pass
