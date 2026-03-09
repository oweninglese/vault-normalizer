# Architecture Overview

## System Summary

This project is a document-ingestion and publishing pipeline.

Its purpose is to convert unstable source material, especially PDFs, into structured Markdown and publishable HTML through a series of explicit, bounded stages.

The design assumes that source documents are messy, extraction is imperfect, and blind cleanup is dangerous.

For that reason, the pipeline separates:

1. extraction
2. text repair
3. vault standardization
4. rendering

Each stage has its own job and should not absorb the responsibilities of the next stage.

## Problem This System Solves

Many document workflows fail because they collapse several distinct problems into one opaque process.

A typical failure pattern looks like this:

- extract text from PDF
- apply a few regex replacements
- save output as Markdown
- hope the result is good enough for later systems

That approach fails because the pipeline never makes explicit distinctions between:

- damaged text vs valid text
- formatting artifacts vs semantic structure
- cleanup rules vs repository rules
- local document repair vs global system consistency

This project solves that by imposing stage boundaries.

## Why Most Document Pipelines Fail

Most document pipelines fail for one or more of the following reasons:

### 1. They confuse extraction with cleanup

Extraction is the act of recovering text and rough structure from a source format.

Cleanup is the act of repairing the damage introduced by extraction.

These are not the same task.

### 2. They treat all whitespace as disposable

Whitespace is not merely cosmetic in Markdown.
Whitespace often encodes:

- paragraph boundaries
- list nesting
- code fences
- blockquotes
- table structure

A pipeline that removes whitespace naively destroys meaning.

### 3. They use one large normalization step

A single large normalization step becomes a garbage drawer.
It tends to mix:

- text repair
- metadata enforcement
- link rewriting
- file renaming
- ad hoc cleanup rules

This makes the system hard to test and hard to trust.

### 4. They ignore uncertainty

Document transformation often involves ambiguity.
If the system does not distinguish between high-confidence repair and low-confidence guesswork, users cannot trust the output.

## Why Architecture Matters Before Code

Architecture matters before code because the hardest part of this project is not syntax.
It is deciding what each part of the system is allowed to do.

Architecture work answers the critical questions first:

- what enters each stage
- what leaves each stage
- what each stage may modify
- what each stage must preserve
- what should be reported rather than silently changed
- where uncertainty is allowed and where it is not

If these rules are not decided first, the implementation will drift into overlap and hidden coupling.

## Key Terms

### Source document

A file entering the system, usually a PDF, with path metadata and source identity.

### Extraction

The recovery of text and rough structure from a PDF into Markdown-like content.

### Extracted Markdown

The initial Markdown output produced by the extraction stage.
It may contain structural hints, but it is not yet trusted to be clean.

### Text normalization

The repair of extraction artifacts while preserving semantic blocks and paragraph structure.

### Semantic block

A meaningful Markdown block category such as:

- frontmatter
- heading
- paragraph
- list item
- blockquote
- code block
- table

### Cleaned Markdown

Text-normalized Markdown that is structurally safer than extracted Markdown but not yet standardized to repository policy.

### Vault normalization

The process of enforcing canonical project-level rules such as metadata schema, heading rules, tags, filenames, and link conventions.

### Canonical Markdown

Markdown that conforms to the repository’s required rules and is considered the stable internal representation.

### Rendering

The conversion of canonical Markdown into HTML output using template context and metadata.

### Diagnostics

Structured records of warnings, decisions, repairs, skipped operations, and uncertainty.

## Architectural Pseudocode

- define stage boundaries before defining functions
- define the allowed inputs and outputs of each stage
- define what each stage may change
- define what each stage must preserve
- define what each stage must never do
- model intermediate document states explicitly
- attach diagnostics to every transformation
- keep repair logic separate from standardization logic
- keep rendering logic separate from text repair
- defer link enrichment until the canonical document stage is stable

## Success Criteria

The system succeeds when:

- extraction output is inspectable
- repair output preserves paragraph meaning
- vault output is canonical and consistent
- rendering output is deterministic
- every major transformation can be explained by stage
- tests can isolate failures to a single subsystem
