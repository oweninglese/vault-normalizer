# Implementation Roadmap

## Goal

Implement the system in small, testable phases with visible outputs at each checkpoint.

## Phase 0: Repository and Documentation Baseline

### Deliverables

- repository layout
- README
- architecture docs
- implementation docs
- empty Python package structure

### Testable outcome

A clear project skeleton exists and the architecture is fixed enough to guide implementation.

### Pseudocode

- create package directories
- create document set
- define stage contracts
- freeze file responsibilities before coding

## Phase 1: Core Models and CLI Skeleton

### Deliverables

- SourceDocument model
- ExtractedDocument model
- CleanedDocument model
- CanonicalDocument model
- RenderableDocument model
- Diagnostics model
- CLI command stubs

### Testable outcome

CLI commands exist and model objects can be instantiated and passed between stages.

### Pseudocode

- define explicit data models
- define command entry points
- wire CLI to placeholder services
- verify stage arguments parse correctly

## Phase 2: PDF Extraction Baseline

### Deliverables

- PDF reader
- OCR fallback interface
- Markdown reconstructor
- extraction service

### Testable outcome

A sample PDF can be converted into provisional Markdown plus diagnostics.

### Pseudocode

- open sample PDF
- extract page text
- apply OCR when page text is absent
- reconstruct rough Markdown
- serialize extracted output

## Phase 3: Block Splitting and Classification

### Deliverables

- block splitter
- block classifier
- protected block detection

### Testable outcome

Extracted Markdown can be segmented into semantic blocks.

### Pseudocode

- parse extracted Markdown into ordered segments
- classify each segment
- attach block type and confidence
- inspect output against fixtures

## Phase 4: Safe Text Repair

### Deliverables

- whitespace normalization
- paragraph repair
- hyphenation repair
- header/footer stripping
- code fence guard
- repair service

### Testable outcome

Messy extracted Markdown becomes cleaned Markdown without flattening paragraphs or damaging protected blocks.

### Pseudocode

- apply paragraph-safe repair rules
- guard protected block types
- emit cleaned output and change report
- compare against expected fixtures

## Phase 5: Vault Standardization

### Deliverables

- frontmatter normalization
- heading normalization
- tag normalization
- filename and slug policy
- internal link normalization
- schema validator
- standardization service

### Testable outcome

Cleaned Markdown becomes canonical Markdown according to repository rules.

### Pseudocode

- parse metadata and body
- enforce schema
- normalize structural policy
- emit canonical output and diagnostics

## Phase 6: HTML Rendering

### Deliverables

- markdown loader
- HTML renderer
- template context builder
- site writer
- render service

### Testable outcome

Canonical Markdown renders into stable HTML files.

### Pseudocode

- parse canonical Markdown
- build render context
- convert Markdown to HTML
- apply templates
- write output files

## Phase 7: Reporting and Diagnostics Polish

### Deliverables

- change report writer
- diagnostics serialization
- per-stage summaries
- output manifests

### Testable outcome

Every major transformation is inspectable in report form.

### Pseudocode

- collect stage diagnostics
- aggregate by source and stage
- write machine-readable and human-readable reports

## Phase 8: Integration Tests and Example Corpus

### Deliverables

- fixture corpus
- regression tests
- example input/output set

### Testable outcome

The pipeline can be run end-to-end against stable sample documents.

### Pseudocode

- assemble representative PDF fixtures
- run full pipeline
- compare extracted, cleaned, canonical, and rendered outputs
- lock known-good baselines
