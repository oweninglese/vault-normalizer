# Stage Definitions

## Stage 1: PDF Extraction

### Definition

PDF extraction is the process of reading a PDF and recovering text plus rough document structure into Markdown form.

### Responsibilities

- read PDF pages
- extract text from native text layer when available
- invoke OCR fallback when necessary
- preserve page order
- reconstruct rough Markdown
- capture extraction diagnostics

### Non-Responsibilities

- aggressive textual cleanup
- repository metadata policy
- link normalization
- final heading policy
- final rendering

### Inputs

- PDF file path
- extraction options
- OCR settings
- optional document identity metadata

### Outputs

- extracted Markdown
- extraction metadata
- diagnostics for missing text, OCR usage, and uncertain structure

### Edge Cases

- scanned PDFs with no text layer
- mixed PDFs with both text and image pages
- pages with broken encoding
- column layouts
- repeated headers and footers
- tables flattened into plain text
- code blocks appearing as wrapped prose

### Extraction Pseudocode

- open PDF document
- iterate page by page in source order
- attempt native text extraction for current page
- if page text is empty or unusable, invoke OCR fallback
- retain page-level metadata about extraction method
- collect page text segments
- infer rough block boundaries where possible
- infer rough headings only when confidence is reasonable
- reconstruct provisional Markdown
- emit extracted document and diagnostics

## Stage 2: Text Normalization

### Definition

Text normalization is the process of repairing extraction artifacts while preserving the semantic structure of the document.

### Responsibilities

- split extracted Markdown into semantic blocks
- classify blocks by type
- normalize whitespace within safe block types
- preserve paragraph boundaries
- repair line-ending hyphenation when confidence is high
- remove repeated header/footer artifacts
- protect code blocks, tables, and structured lists
- record all non-trivial changes

### Non-Responsibilities

- frontmatter schema enforcement
- tag policy
- filename policy
- final internal link style
- HTML rendering

### Inputs

- extracted Markdown
- extraction diagnostics
- repair rules

### Outputs

- cleaned Markdown
- repair diagnostics
- change report

### Edge Cases

- paragraph lines broken at visual rather than semantic boundaries
- list items split across lines
- false positives in header/footer stripping
- hyphenated words that are actually intentional compounds
- code fences damaged during extraction
- quoted text mistaken for headings
- tables that should not be reflowed like paragraphs

### Text Normalization Pseudocode

- receive extracted Markdown
- isolate frontmatter if present
- split body into semantic blocks
- classify each block as heading, paragraph, list item, blockquote, code block, table, or unknown
- normalize horizontal whitespace only within permitted block types
- preserve blank-line-separated paragraph boundaries
- merge broken paragraph lines when evidence supports a single paragraph
- repair line-ending hyphenation only when confidence is high
- strip repeated header/footer patterns when repetition is page-derived and consistent
- guard code fences and tables from paragraph cleanup rules
- emit cleaned Markdown and diagnostics

## Stage 3: Vault Normalization

### Definition

Vault normalization is the process of converting cleaned Markdown into canonical repository form.

### Responsibilities

- enforce frontmatter schema
- normalize heading hierarchy
- canonicalize tags
- normalize filenames or slugs
- normalize internal link style
- validate required metadata
- emit standardization diagnostics

### Non-Responsibilities

- OCR repair
- line-wrap cleanup
- header/footer stripping
- paragraph reconstruction
- HTML rendering

### Inputs

- cleaned Markdown
- repair diagnostics
- schema and policy rules

### Outputs

- canonical Markdown
- normalization report
- schema diagnostics

### Edge Cases

- missing frontmatter
- duplicate frontmatter keys
- invalid heading depth jumps
- conflicting tag formats
- broken internal links
- mismatched title vs filename
- legacy documents that partially conform

### Vault Normalization Pseudocode

- receive cleaned Markdown
- parse frontmatter if present
- create frontmatter if required by policy
- normalize allowed metadata keys and ordering
- validate required metadata fields
- inspect heading hierarchy for illegal jumps
- normalize tag format according to canonical rules
- normalize internal link syntax according to repository policy
- compute canonical slug or filename where applicable
- emit canonical Markdown and diagnostics

## Stage 4: Markdown → HTML Rendering

### Definition

Rendering is the process of turning canonical Markdown into HTML without changing document meaning.

### Responsibilities

- parse canonical Markdown
- build template context from metadata and body
- render content into HTML
- write files to output directories
- emit rendering diagnostics and output manifest

### Non-Responsibilities

- document repair
- OCR correction
- frontmatter schema invention
- hidden semantic changes

### Inputs

- canonical Markdown
- metadata
- templates
- output path configuration

### Outputs

- HTML files
- render diagnostics
- output manifest

### Edge Cases

- missing title metadata
- unsupported Markdown extensions
- fenced code blocks lacking language info
- broken asset references
- malformed frontmatter that escaped earlier validation

### Rendering Pseudocode

- receive canonical document
- parse body and metadata
- build render context from canonical metadata
- choose output path using canonical slug or filename policy
- convert Markdown body to HTML
- apply page template
- write HTML output
- emit diagnostics for missing template variables or broken asset references
