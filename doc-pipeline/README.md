# Document Ingestion and Publishing Pipeline

## Purpose

This project is a structured Python pipeline for turning source PDF documents into usable, publishable Markdown and HTML in a disciplined, stage-separated way.

The system is designed around one central idea:

A document pipeline should not treat extraction, cleanup, standardization, and rendering as the same problem.

Instead, each problem is handled in its own stage with its own inputs, outputs, and rules.

## Core Pipeline Order

The pipeline is intentionally ordered as follows:

1. PDF → Markdown extraction
2. Text normalization after extraction
3. Vault / schema normalization after text cleanup
4. Markdown → HTML rendering
5. Link enrichment later, not now

## Why Normalization Happens After PDF → Markdown

A PDF is not a clean text source.

A PDF is a layout-oriented format. When text is extracted from it, the result often contains artifacts such as:

- broken line wrapping
- line-ending hyphenation
- repeated headers and footers
- page number debris
- inconsistent spacing
- false paragraph breaks
- list corruption
- damaged code fences
- OCR noise

Because those artifacts are introduced during extraction, meaningful normalization must occur after extraction.

The project therefore rejects the vague idea of a single universal normalization step.

Instead, it separates normalization into two distinct stages.

## Text Normalization vs Vault Normalization

### Text normalization

Text normalization repairs extraction damage while preserving the meaning and structure of the text.

Its responsibilities include:

- removing meaningless line breaks inside paragraphs
- preserving real paragraph boundaries
- collapsing repeated spaces inside paragraphs
- repairing line-ending hyphenation when confidence is high
- stripping repeated headers and footers
- protecting code fences and other block types from accidental corruption

Text normalization is about document repair.

### Vault normalization

Vault normalization enforces repository-level consistency after the text is already clean.

Its responsibilities include:

- frontmatter schema enforcement
- heading hierarchy normalization
- tag canonicalization
- filename normalization
- internal link style normalization
- metadata validation

Vault normalization is about system consistency.

These are separate problems and should remain separate in both architecture and code.

## Scope

This project is responsible for:

- ingesting PDF files
- extracting text and rough document structure into Markdown
- repairing extraction artifacts
- standardizing clean Markdown into canonical vault form
- rendering canonical Markdown into HTML
- emitting diagnostics and change reports

## Non-Goals

This project does not currently aim to:

- solve all OCR problems
- reconstruct tables perfectly in all cases
- enrich documents with semantic links during the initial implementation
- perform probabilistic content rewriting
- silently modify uncertain text without diagnostics
- act as a general-purpose knowledge graph engine

Link enrichment is explicitly deferred to a later stage.

## Planned CLI Stages

The command-line interface is planned as a stage-oriented interface.

### extract

Read one or more PDF files and produce extracted Markdown plus diagnostics.

### repair

Read extracted Markdown and repair extraction artifacts while preserving semantic structure.

### standardize

Read cleaned Markdown and enforce canonical vault rules.

### render

Read canonical Markdown and emit HTML.

### pipeline

Run the full sequence from source document to rendered output.

## Repository Structure

```text
src/doc_pipeline/
  cli/           command entry points
  extract/       PDF reading, OCR fallback, markdown reconstruction
  repair/        extraction artifact cleanup
  standardize/   schema and vault rule enforcement
  render/        HTML rendering and site output
  models/        document and diagnostics data models
  reporting/     change reports and diagnostics writers
  shared/        common utilities
```

## Development Philosophy

This project is guided by the following principles:

- architecture before implementation
- deterministic behavior where possible
- explicit stage boundaries
- preserve meaning over cosmetic cleanup
- never hide destructive changes
- small purposeful modules
- diagnostics as first-class output
- test every stage in isolation before composing them

## High-Level Pseudocode

- receive source PDF path
- load source document metadata
- extract text and rough structure from PDF
- reconstruct extracted Markdown
- emit extracted document plus extraction diagnostics
- split extracted Markdown into semantic blocks
- classify each block by type
- normalize whitespace only within safe block types
- preserve blank-line paragraph boundaries
- repair line-ending hyphenation only when confidence is high
- remove repeated header and footer artifacts
- emit cleaned Markdown plus repair diagnostics
- enforce frontmatter and metadata schema
- normalize heading structure, tags, filenames, and link style
- emit canonical Markdown plus standardization diagnostics
- render canonical Markdown into HTML using templates and metadata context
- write site output and reports

## Staged Implementation Plan

### Stage 1
Create models, CLI skeletons, and architecture documents.

### Stage 2
Implement PDF extraction and rough Markdown reconstruction.

### Stage 3
Implement text repair with strong block protection.

### Stage 4
Implement vault standardization and schema validation.

### Stage 5
Implement HTML rendering.

### Stage 6
Add diagnostics polish, tests, and examples.

## Intended Outcome

The final system should behave like a serious pipeline:

- predictable
- inspectable
- testable
- modular
- portfolio-quality

It should be possible to explain exactly where each transformation happens, why it happens there, and what it is allowed to change.
