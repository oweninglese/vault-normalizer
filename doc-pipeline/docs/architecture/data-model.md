# Data Model

## Purpose

The data model describes the conceptual objects that move through the pipeline.

Explicit intermediate models matter because they prevent the project from treating all document states as interchangeable strings.

Each model should represent both:

- content
- transformation context

## Core Entities

## 1. SourceDocument

### Meaning

A source file entering the system before extraction.

### Conceptual fields

- source_id
- source_path
- source_type
- original_filename
- file_size
- checksum
- ingestion_timestamp
- source_metadata

### Purpose

This object preserves source identity and allows reproducible processing.

### Pseudocode

- accept file path from CLI or pipeline runner
- compute stable source identifier
- capture filesystem metadata
- store source type and checksum
- emit SourceDocument model

## 2. ExtractedDocument

### Meaning

The first structured output from the extraction stage.

### Conceptual fields

- source_id
- extracted_markdown
- extraction_method_by_page
- page_count
- inferred_structure_notes
- diagnostics

### Purpose

This object records what the extractor recovered, how it recovered it, and what remains uncertain.

### Pseudocode

- gather extracted page text
- reconstruct rough Markdown
- attach per-page method metadata
- attach extraction diagnostics
- emit ExtractedDocument model

## 3. Block

### Meaning

A semantic unit inside the document body.

### Block types

- frontmatter
- heading
- paragraph
- list_item
- blockquote
- code_block
- table
- unknown

### Conceptual fields

- block_id
- block_type
- raw_text
- normalized_text
- source_span
- confidence
- flags

### Purpose

Block models allow repair logic to operate by semantic category instead of blind string replacement.

### Pseudocode

- split document into candidate segments
- classify each candidate segment
- attach block type and confidence
- preserve original raw text
- emit ordered block list

## 4. CleanedDocument

### Meaning

A document after extraction artifact repair.

### Conceptual fields

- source_id
- cleaned_markdown
- blocks
- repair_actions
- diagnostics

### Purpose

This is the safe post-repair representation.
It should be readable, structurally sane, and still close to the source.

### Pseudocode

- apply repair rules block by block
- preserve protected block types
- record each significant change
- assemble cleaned Markdown
- emit CleanedDocument model

## 5. CanonicalDocument

### Meaning

A cleaned document after repository-level standardization.

### Conceptual fields

- source_id
- canonical_markdown
- canonical_frontmatter
- canonical_slug
- standardization_actions
- diagnostics

### Purpose

This is the stable internal representation the rest of the system can trust.

### Pseudocode

- parse cleaned Markdown into metadata and body
- enforce schema
- normalize structural policy
- compute canonical identity fields
- emit CanonicalDocument model

## 6. RenderableDocument

### Meaning

A canonical document prepared for rendering.

### Conceptual fields

- source_id
- title
- slug
- metadata
- markdown_body
- html_body
- output_path
- diagnostics

### Purpose

This model bridges canonical content and rendered output.

### Pseudocode

- receive canonical Markdown
- derive template context
- render HTML body
- compute output destination
- emit RenderableDocument model

## 7. DiagnosticsReport

### Meaning

A structured record of warnings, actions, skips, and uncertainty.

### Conceptual fields

- source_id
- stage_name
- severity
- message
- location
- action_taken
- confidence
- timestamp

### Purpose

Diagnostics are first-class outputs, not afterthought logs.

### Pseudocode

- record warnings as structured entries
- attach stage and source identifiers
- preserve confidence and action detail
- emit report object and serialized output

## State Flow

The intended object flow is:

SourceDocument
→ ExtractedDocument
→ CleanedDocument
→ CanonicalDocument
→ RenderableDocument

## Data Model Rules

- each stage should receive a model appropriate to its responsibility
- each stage should emit a new model, not mutate prior intent invisibly
- diagnostics should travel with the document state
- content strings alone are insufficient for reliable debugging
- block-aware processing is preferred over blind text replacement
