# End-to-End Pipeline

## Pipeline Definition

The pipeline is the ordered sequence by which a source document becomes a rendered HTML document.

The intended sequence is:

1. PDF → Markdown extraction
2. Text normalization
3. Vault normalization
4. Markdown → HTML rendering

Link enrichment is deferred.

## Stage 1: PDF → Markdown Extraction

### Input

- source PDF path
- optional source metadata
- optional OCR policy settings

### Output

- extracted Markdown
- extraction metadata
- extraction diagnostics

### Purpose

Recover the best possible text and rough structure from the PDF.

### Allowed changes

- infer rough headings
- recover paragraphs where obvious
- preserve page-level extraction metadata
- emit best-effort Markdown syntax

### Forbidden responsibilities

- canonical tag formatting
- filename normalization
- repository schema enforcement
- aggressive cleanup of uncertain text

## Stage 2: Text Normalization

### Input

- extracted Markdown
- extraction diagnostics
- repair policy settings

### Output

- cleaned Markdown
- repair diagnostics
- change report

### Purpose

Repair extraction artifacts while preserving meaning and semantic block boundaries.

### Allowed changes

- remove meaningless hard line breaks inside paragraphs
- collapse repeated spaces inside paragraph blocks
- remove repeated headers and footers
- repair line-ending hyphenation when confidence is high
- protect or preserve code fences, tables, and list structures

### Forbidden responsibilities

- enforcing repository frontmatter schema
- renaming files
- canonical tag policy
- global link rewriting

## Stage 3: Vault Normalization

### Input

- cleaned Markdown
- repair diagnostics
- standardization rules

### Output

- canonical Markdown
- schema diagnostics
- normalization report

### Purpose

Enforce repository-level consistency.

### Allowed changes

- normalize frontmatter keys
- enforce heading policy
- canonicalize tags
- normalize filename or slug policy
- normalize internal link style
- validate metadata requirements

### Forbidden responsibilities

- guessing broken OCR text
- line wrap repair
- header and footer stripping
- rendering HTML

## Stage 4: Markdown → HTML Rendering

### Input

- canonical Markdown
- frontmatter metadata
- rendering templates
- output path policy

### Output

- HTML files
- render diagnostics
- rendered asset manifest

### Purpose

Produce publishable HTML from canonical Markdown.

### Allowed changes

- apply templates
- build page context
- emit HTML output
- write static site artifacts

### Forbidden responsibilities

- changing document meaning
- repairing extraction artifacts
- modifying canonical content policy

## Transition Boundaries

Stage boundaries matter because they keep the system debuggable.

### Boundary: extraction → repair

At this boundary, the system moves from recovery to repair.

The extraction stage may output messy Markdown.
The repair stage assumes that messiness exists and focuses on artifact correction.

### Boundary: repair → standardize

At this boundary, the system moves from document repair to repository policy enforcement.

The repair stage tries to make the text structurally sane.
The standardization stage assumes the text is already sane enough to be governed by project rules.

### Boundary: standardize → render

At this boundary, the system moves from canonical internal representation to publication output.

Rendering should not invent or repair structure.
It should consume stable inputs.

## Decoupling Rationale

The stages should remain decoupled for five reasons:

### 1. Testability

Each stage can be tested independently.

### 2. Explainability

When output is wrong, it is easier to identify which stage caused the problem.

### 3. Replaceability

A future renderer or extractor can be swapped without rewriting repair logic.

### 4. Safety

Destructive cleanup is easier to control when each subsystem has a narrow scope.

### 5. Portfolio clarity

A clear stage architecture demonstrates engineering judgment rather than tool accumulation.

## Pipeline Pseudocode

- receive source PDF
- build SourceDocument model
- call extraction service
- store extracted Markdown and diagnostics
- call repair service on extracted Markdown
- store cleaned Markdown and diagnostics
- call standardization service on cleaned Markdown
- store canonical Markdown and diagnostics
- call render service on canonical Markdown
- write HTML output and reports
- emit final summary with per-stage counts and warnings
