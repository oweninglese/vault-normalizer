# Implementation Pseudocode

## Whole-Pipeline Pseudocode

- receive source path or source directory from CLI
- discover input PDF files in deterministic order
- for each PDF file:
  - build SourceDocument model
  - call extraction service
  - persist extracted Markdown and extraction diagnostics
  - call repair service on ExtractedDocument
  - persist cleaned Markdown and repair report
  - call standardization service on CleanedDocument
  - persist canonical Markdown and normalization diagnostics
  - call render service on CanonicalDocument
  - persist HTML output and render manifest
- aggregate stage summaries
- write run-level diagnostics report

## Module-Level Pseudocode

## extract/pdf_reader.py

- open PDF document safely
- iterate pages in source order
- attempt to read native text layer for each page
- if native text exists and is usable:
  - mark extraction method as native
  - store page text
- else:
  - mark page as OCR candidate
- emit ordered page text records and OCR-needed flags

## extract/ocr_fallback.py

- receive page object or rendered image
- run OCR engine
- collect OCR text
- collect OCR confidence data if available
- emit OCR text plus diagnostics

## extract/markdown_reconstructor.py

- receive ordered page text records
- preserve page order
- identify probable headings from line shape and spacing cues when confidence is reasonable
- preserve obvious list markers where possible
- preserve obvious code-like regions where possible
- assemble provisional Markdown with conservative formatting
- emit extracted Markdown

## extract/extract_service.py

- receive SourceDocument and extraction config
- call pdf_reader
- for each page lacking usable text:
  - call ocr_fallback
  - merge OCR results into page record
- call markdown_reconstructor
- build ExtractedDocument
- attach diagnostics and metadata
- return ExtractedDocument

## repair/block_splitter.py

- receive extracted Markdown
- isolate frontmatter region if present
- split remaining body into candidate block segments
- preserve segment order
- emit candidate blocks

## repair/block_classifier.py

- receive candidate blocks
- inspect each block for structural cues
- classify block as heading, paragraph, list item, blockquote, code block, table, or unknown
- attach confidence score and flags
- emit typed Block sequence

## repair/whitespace.py

- receive paragraph-like block text
- collapse repeated internal spaces where safe
- preserve intentional indentation when block type requires it
- preserve blank-line boundaries outside block scope
- emit cleaned block text

## repair/paragraphs.py

- receive ordered typed blocks
- identify consecutive lines that belong to same paragraph
- merge visual line wraps into one paragraph line sequence
- preserve true paragraph separation
- do not merge across heading, list, table, blockquote, or code boundaries
- emit repaired paragraph blocks

## repair/hyphenation.py

- receive paragraph text
- detect candidate line-ending hyphenation patterns
- evaluate confidence that split word is artificial
- if confidence is high:
  - join split word
  - record repair action
- else:
  - preserve original text
  - optionally record warning
- emit repaired text

## repair/headers_footers.py

- receive extracted text with page-origin hints
- detect repeated leading and trailing page fragments
- compare repetition across multiple pages
- remove only high-confidence repeated artifacts
- record removals in diagnostics
- emit cleaned text or cleaned page segments

## repair/list_repair.py

- receive list-like blocks
- preserve list markers and indentation where possible
- join wrapped lines within same list item when confidence is high
- avoid converting prose into list items without strong evidence
- emit repaired list blocks

## repair/code_fence_guard.py

- receive block sequence
- detect fenced or code-like blocks
- mark those blocks as protected
- ensure prose cleanup functions skip protected blocks
- emit guarded block sequence

## repair/repair_service.py

- receive ExtractedDocument and repair config
- split into candidate blocks
- classify blocks
- protect code-like and table-like regions
- run header/footer cleanup where page evidence exists
- run paragraph repair on paragraph-capable blocks
- run safe whitespace cleanup
- run hyphenation repair
- run list repair
- reassemble cleaned Markdown
- build CleanedDocument
- attach change report and diagnostics
- return CleanedDocument

## standardize/frontmatter.py

- receive cleaned Markdown
- parse frontmatter if present
- if missing and policy requires:
  - create default frontmatter structure
- normalize allowed keys and ordering
- separate frontmatter from body
- emit normalized metadata and body

## standardize/headings.py

- receive body Markdown
- inspect heading levels in order
- detect illegal heading jumps
- normalize heading spacing and style
- preserve heading meaning
- emit normalized body and diagnostics

## standardize/tags.py

- receive metadata and body
- parse tag representations
- convert tags to canonical format
- remove duplicates while preserving stable order
- emit normalized tags and diagnostics

## standardize/filenames.py

- receive title metadata, source identity, and naming rules
- derive canonical slug or filename
- normalize case and separator policy
- emit canonical name data

## standardize/links.py

- receive body Markdown and naming context
- parse internal link structures already present
- normalize syntax according to repository policy
- do not invent new links
- emit normalized body and diagnostics

## standardize/schema_validator.py

- receive normalized metadata and body
- validate required fields
- validate allowed keys
- validate heading and link constraints as needed
- emit validation diagnostics and pass/fail status

## standardize/standardize_service.py

- receive CleanedDocument and standardization config
- normalize frontmatter
- normalize headings
- normalize tags
- compute canonical filename or slug
- normalize internal links
- validate schema
- assemble canonical Markdown
- build CanonicalDocument
- attach diagnostics
- return CanonicalDocument

## render/markdown_loader.py

- receive CanonicalDocument
- parse canonical Markdown into metadata and body
- emit render-ready content structure

## render/template_context.py

- receive canonical metadata and body
- compute template variables
- compute navigation or output metadata as needed
- emit template context

## render/html_renderer.py

- receive Markdown body and template context
- convert Markdown body to HTML
- apply template
- emit final HTML

## render/site_writer.py

- receive HTML output and output path rules
- compute final file path
- write HTML to disk
- update manifest
- emit write diagnostics

## render/render_service.py

- receive CanonicalDocument and render config
- load content
- build context
- render HTML
- write site output
- build RenderableDocument or output artifact
- attach diagnostics
- return render result

## Reporting Pseudocode

- receive diagnostics from each stage
- group diagnostics by source_id and stage_name
- write machine-readable diagnostics file
- write human-readable summary report
- emit run-level summary counts
