# Failure Modes

## Purpose

This document identifies the most common ways the pipeline can fail and assigns each class of failure to the stage that should handle it.

The goal is not to eliminate all errors immediately.
The goal is to make failures visible, classified, and localizable.

## 1. OCR Artifacts

### Description

OCR may introduce:

- character substitutions
- missing punctuation
- split words
- merged words
- false symbols

### Owning stage

Primary: extraction  
Secondary: repair, but only for narrow safe cases

### Handling rule

Extraction should report OCR usage and confidence.
Repair may clean obvious whitespace-level artifacts but should not perform aggressive semantic rewriting.

### Pseudocode

- mark OCR-derived pages
- attach OCR confidence diagnostics
- allow only limited safe cleanup downstream

## 2. Broken Line Wrapping

### Description

PDF extraction often inserts line breaks at visual wrap boundaries rather than paragraph boundaries.

### Owning stage

Repair

### Handling rule

Repair should merge lines inside probable paragraph blocks while preserving true paragraph breaks.

### Pseudocode

- detect paragraph line groups
- merge lines within same paragraph
- preserve blank-line paragraph separation

## 3. Header and Footer Duplication

### Description

Page headers and footers often repeat on every page and pollute extracted text.

### Owning stage

Repair

### Handling rule

Remove repeated page-derived patterns only when repetition is consistent and clearly non-content.

### Pseudocode

- detect repeating top and bottom page fragments
- compare across multiple pages
- strip only high-confidence repeated artifacts
- emit diagnostics for removals

## 4. False Paragraph Joins

### Description

A cleanup step may accidentally merge distinct paragraphs into one block.

### Owning stage

Repair

### Handling rule

Preserve paragraph separation unless evidence strongly supports a join.

### Pseudocode

- treat blank lines as strong paragraph boundary evidence
- avoid cross-boundary merges without high confidence

## 5. Hyphenation Damage

### Description

Line-ending hyphenation may either represent a split word or a real compound.

### Owning stage

Repair

### Handling rule

Only dehyphenate when the pattern strongly indicates line-wrap damage.

### Pseudocode

- inspect line-ending hyphen followed by lower-case continuation
- avoid changing known intentional compounds where evidence is weak
- record repairs

## 6. List Corruption

### Description

Lists may lose indentation, marker alignment, or item grouping during extraction.

### Owning stage

Repair, with structural validation support later

### Handling rule

Repair obvious list artifacts without converting uncertain prose into lists.

### Pseudocode

- detect repeated marker patterns
- preserve indentation where possible
- avoid inventing list structure from weak hints

## 7. Table Damage

### Description

Tables often flatten into text lines during extraction.

### Owning stage

Extraction first, then repair only conservatively

### Handling rule

Preserve table-like regions as protected blocks if possible.
Do not reflow them as paragraphs.

### Pseudocode

- detect column-like or delimiter-like patterns
- classify as table or protected unknown block
- skip paragraph cleanup rules for those blocks

## 8. Code Block Corruption

### Description

Code samples may lose indentation, fencing, or line grouping.

### Owning stage

Extraction first, then repair guard layer

### Handling rule

Protect detected code blocks from prose repair logic.

### Pseudocode

- detect fenced code blocks or code-like indentation
- mark as protected block
- bypass paragraph merging and whitespace collapse rules

## 9. Metadata Inconsistency

### Description

Documents may contain missing, duplicated, malformed, or non-canonical metadata.

### Owning stage

Vault normalization

### Handling rule

Standardize metadata only after text content is clean enough to trust.

### Pseudocode

- parse frontmatter after repair
- validate required keys
- normalize key order and values
- report missing or conflicting fields

## 10. Broken Internal Links

### Description

Internal links may use inconsistent syntax, stale paths, or non-canonical slugs.

### Owning stage

Vault normalization

### Handling rule

Normalize link style only at the canonical stage.

### Pseudocode

- parse internal link tokens
- compare against canonical naming policy
- rewrite only according to explicit repository rules

## 11. Render-Time Failure

### Description

A canonical document may still fail to render due to template assumptions or broken assets.

### Owning stage

Render

### Handling rule

Rendering should fail visibly and emit diagnostics rather than mutating content.

### Pseudocode

- validate template context
- report missing fields
- report broken asset references
- do not rewrite content to hide template errors

## Failure-Handling Principle

Every failure mode should answer four questions:

- what happened
- where it happened
- what stage owns it
- whether the system changed anything or only warned

That discipline is more important than pretending the pipeline is perfect.
