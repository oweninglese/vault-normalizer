# File Mapping

## Purpose

This document maps architecture concepts onto future source files.

Each file must have a narrow responsibility.

## CLI Layer

### src/doc_pipeline/cli/main.py

- responsibility: top-level CLI entry point
- implements: command dispatch
- accepts: process arguments
- returns: exit code and command execution
- must not do: business logic for extraction, repair, standardization, or rendering

### src/doc_pipeline/cli/extract_cmd.py

- responsibility: invoke extraction stage
- implements: architecture pipeline stage 1
- accepts: source path and extraction options
- returns: extracted output files and summaries
- must not do: repair or standardization

### src/doc_pipeline/cli/repair_cmd.py

- responsibility: invoke repair stage
- implements: architecture pipeline stage 2
- accepts: extracted Markdown path and repair options
- returns: cleaned output files and reports
- must not do: frontmatter schema enforcement

### src/doc_pipeline/cli/standardize_cmd.py

- responsibility: invoke standardization stage
- implements: architecture pipeline stage 3
- accepts: cleaned Markdown and standardization policy
- returns: canonical Markdown and diagnostics
- must not do: OCR repair or paragraph reconstruction

### src/doc_pipeline/cli/render_cmd.py

- responsibility: invoke rendering stage
- implements: architecture pipeline stage 4
- accepts: canonical Markdown and render config
- returns: HTML output
- must not do: content repair

### src/doc_pipeline/cli/pipeline_cmd.py

- responsibility: run full sequence
- implements: end-to-end orchestration
- accepts: source paths and pipeline config
- returns: stage outputs and summaries
- must not do: hide stage boundaries

## Extract Layer

### src/doc_pipeline/extract/pdf_reader.py

- responsibility: read PDF pages and recover raw text
- implements: extraction mechanics
- accepts: SourceDocument
- returns: page text records
- must not do: repository normalization

### src/doc_pipeline/extract/ocr_fallback.py

- responsibility: OCR unreadable pages
- implements: extraction fallback
- accepts: page image or page object
- returns: OCR text and confidence info
- must not do: semantic cleanup

### src/doc_pipeline/extract/markdown_reconstructor.py

- responsibility: convert extracted page text into provisional Markdown
- implements: extraction output shaping
- accepts: ordered page text records
- returns: extracted Markdown
- must not do: canonical formatting policy

### src/doc_pipeline/extract/extract_service.py

- responsibility: coordinate extraction stage
- implements: architecture stage 1 service
- accepts: SourceDocument and config
- returns: ExtractedDocument
- must not do: downstream repair

## Repair Layer

### src/doc_pipeline/repair/block_splitter.py

- responsibility: split extracted Markdown into candidate blocks
- implements: repair pre-processing
- accepts: extracted Markdown
- returns: ordered block candidates
- must not do: final block classification policy beyond segmentation

### src/doc_pipeline/repair/block_classifier.py

- responsibility: classify blocks by semantic type
- implements: semantic-block model
- accepts: block candidates
- returns: typed Block models
- must not do: full text repair

### src/doc_pipeline/repair/whitespace.py

- responsibility: normalize horizontal whitespace safely
- implements: intraparagraph cleanup
- accepts: paragraph-like blocks
- returns: cleaned block text
- must not do: paragraph joining across boundaries

### src/doc_pipeline/repair/paragraphs.py

- responsibility: repair broken paragraph line wrapping
- implements: paragraph preservation logic
- accepts: ordered paragraph-related blocks
- returns: repaired paragraphs
- must not do: metadata normalization

### src/doc_pipeline/repair/hyphenation.py

- responsibility: repair line-ending hyphenation when justified
- implements: safe dehyphenation
- accepts: paragraph text
- returns: repaired text and action metadata
- must not do: dictionary-level rewriting beyond narrow rules

### src/doc_pipeline/repair/headers_footers.py

- responsibility: detect and remove repeated page artifacts
- implements: header/footer cleanup
- accepts: extracted text grouped by page or page markers
- returns: cleaned text and diagnostics
- must not do: arbitrary deletion of non-repeated content

### src/doc_pipeline/repair/list_repair.py

- responsibility: preserve or repair simple list structures
- implements: list-safe cleanup
- accepts: list-like blocks
- returns: repaired list blocks
- must not do: invent lists from weak evidence

### src/doc_pipeline/repair/code_fence_guard.py

- responsibility: protect code-like regions from prose cleanup
- implements: protected block handling
- accepts: block sequence
- returns: guarded block sequence
- must not do: format code content semantically

### src/doc_pipeline/repair/repair_service.py

- responsibility: coordinate repair stage
- implements: architecture stage 2 service
- accepts: ExtractedDocument and config
- returns: CleanedDocument
- must not do: vault standardization

## Standardize Layer

### src/doc_pipeline/standardize/frontmatter.py

- responsibility: parse and normalize frontmatter
- implements: metadata standardization
- accepts: cleaned Markdown
- returns: normalized frontmatter and body
- must not do: extraction cleanup

### src/doc_pipeline/standardize/headings.py

- responsibility: enforce heading hierarchy rules
- implements: heading normalization
- accepts: cleaned body
- returns: normalized body and diagnostics
- must not do: paragraph repair

### src/doc_pipeline/standardize/tags.py

- responsibility: canonicalize tag syntax and format
- implements: tag policy
- accepts: metadata and body
- returns: normalized tag structures
- must not do: OCR guessing

### src/doc_pipeline/standardize/filenames.py

- responsibility: compute canonical slugs or filenames
- implements: file identity policy
- accepts: title metadata and path context
- returns: canonical slug/path values
- must not do: text cleanup

### src/doc_pipeline/standardize/links.py

- responsibility: normalize internal link style
- implements: repository link policy
- accepts: canonical body and naming context
- returns: normalized links
- must not do: full link enrichment

### src/doc_pipeline/standardize/schema_validator.py

- responsibility: validate required metadata and structural rules
- implements: schema enforcement
- accepts: normalized metadata and body
- returns: diagnostics and validation status
- must not do: destructive content repair

### src/doc_pipeline/standardize/standardize_service.py

- responsibility: coordinate stage 3
- implements: architecture stage 3 service
- accepts: CleanedDocument and config
- returns: CanonicalDocument
- must not do: rendering

## Render Layer

### src/doc_pipeline/render/markdown_loader.py

- responsibility: parse canonical Markdown into metadata and body
- implements: render preparation
- accepts: CanonicalDocument
- returns: render-ready content pieces
- must not do: normalization

### src/doc_pipeline/render/template_context.py

- responsibility: build template variables from canonical data
- implements: render context generation
- accepts: canonical metadata and body
- returns: template context
- must not do: content mutation

### src/doc_pipeline/render/html_renderer.py

- responsibility: convert Markdown to HTML and apply template
- implements: stage 4 rendering
- accepts: renderable content and context
- returns: HTML string
- must not do: schema validation

### src/doc_pipeline/render/site_writer.py

- responsibility: write HTML files and manifests
- implements: render output persistence
- accepts: HTML content and output policy
- returns: written files and manifest
- must not do: transform source meaning

### src/doc_pipeline/render/render_service.py

- responsibility: coordinate rendering stage
- implements: architecture stage 4 service
- accepts: CanonicalDocument and config
- returns: RenderableDocument or output artifact
- must not do: extraction or repair logic

## Models Layer

### src/doc_pipeline/models/*.py

- responsibility: define explicit pipeline state objects
- implements: data model architecture
- accepts: stage results
- returns: strongly-defined internal objects
- must not do: stage orchestration

## Reporting Layer

### src/doc_pipeline/reporting/event_log.py

- responsibility: store structured stage events
- implements: explainability and auditability
- accepts: actions and warnings
- returns: event collections
- must not do: content transformation

### src/doc_pipeline/reporting/change_report.py

- responsibility: summarize document changes
- implements: repair and standardize reporting
- accepts: action records
- returns: human-readable and machine-readable reports
- must not do: mutate documents

### src/doc_pipeline/reporting/diagnostics_writer.py

- responsibility: persist diagnostics to disk
- implements: output reporting
- accepts: diagnostics models
- returns: written report files
- must not do: generate business logic

## Shared Layer

### src/doc_pipeline/shared/io.py

- responsibility: safe file read/write helpers
- must not do: business-stage decisions

### src/doc_pipeline/shared/paths.py

- responsibility: stable path generation and resolution
- must not do: document transformation

### src/doc_pipeline/shared/text_utils.py

- responsibility: low-level reusable text helpers
- must not do: stage orchestration

### src/doc_pipeline/shared/markdown_utils.py

- responsibility: common Markdown parsing utilities
- must not do: global policy enforcement
