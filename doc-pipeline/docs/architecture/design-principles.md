# Design Principles

## 1. Determinism

### Definition

Determinism means the same input and same configuration should produce the same output.

### Why it matters

A document pipeline cannot be trusted if repeated runs produce unexplained differences.

### Practical implication

- stable ordering
- explicit rules
- predictable output paths
- no hidden random decisions

### Pseudocode

- sort discovered inputs deterministically
- preserve page order
- apply rules in fixed sequence
- write outputs using canonical naming

## 2. Idempotency Where Applicable

### Definition

Idempotency means rerunning the same stage on already-compliant input should not keep changing it.

### Why it matters

Repair and standardization should converge, not drift.

### Practical implication

- repaired text should not keep reflowing differently
- canonical tags should not keep being rewritten
- heading normalization should settle after first compliant pass

### Pseudocode

- detect already-canonical structures
- skip redundant rewrites
- record no-op passes explicitly when useful

## 3. Separation of Concerns

### Definition

Each subsystem should own one category of transformation.

### Why it matters

Overlapping subsystems become impossible to reason about.

### Practical implication

- extraction does not enforce repository schema
- repair does not rename files
- rendering does not repair OCR artifacts

### Pseudocode

- assign each transformation to one stage only
- reject logic that crosses stage boundaries without need
- document where each rule belongs

## 4. Preserve Meaning Over Cosmetic Cleanup

### Definition

Meaningful structure is more important than visual tidiness.

### Why it matters

A pretty but semantically wrong document is a failure.

### Practical implication

- preserve paragraphs over aggressive line collapsing
- preserve code blocks over typography cleanup
- preserve intentional wording over speculative correction

### Pseudocode

- only transform text when semantic risk is low
- prefer leaving minor cosmetic issues over introducing semantic damage

## 5. Preserve Paragraph Boundaries

### Definition

A paragraph boundary is a semantic break between units of prose.

### Why it matters

Paragraph boundaries often carry argument structure, quotations, or section logic.

### Practical implication

- merge wrapped lines within paragraphs
- do not flatten distinct paragraphs into one block
- treat blank-line separation as strong evidence

### Pseudocode

- detect paragraph candidates from line groups
- preserve blank-line-separated groups unless strong contrary evidence exists

## 6. Avoid Destructive Normalization

### Definition

Destructive normalization removes or rewrites content beyond justified repair.

### Why it matters

The system should not silently erase ambiguous material.

### Practical implication

- report uncertain damage instead of guessing aggressively
- preserve unknown blocks rather than forcing them into prose rules

### Pseudocode

- when confidence is low, annotate and preserve
- prefer skip-plus-diagnostic over destructive rewrite

## 7. Explainability

### Definition

A user should be able to understand why a change occurred.

### Why it matters

Opaque automation is untrustworthy.

### Practical implication

- maintain diagnostics
- report rule names or action categories
- isolate changes by stage

### Pseudocode

- attach action metadata to every non-trivial transformation
- serialize reports with enough detail to review

## 8. Testability

### Definition

Every stage should be testable independently.

### Why it matters

Failures must be localizable.

### Practical implication

- small modules
- explicit inputs and outputs
- minimal hidden state

### Pseudocode

- design pure transformation helpers where possible
- keep side effects in service or writer layers
- use fixtures for each block type and failure class

## 9. Incremental Implementation

### Definition

Build the pipeline one stage at a time, with working checkpoints.

### Why it matters

Large systems fail when too many uncertainties are implemented at once.

### Practical implication

- first get extraction working
- then get paragraph-safe repair working
- then add schema enforcement
- then add rendering

### Pseudocode

- define small milestones
- ship each stage with fixture tests
- add complexity only after baseline behavior is stable
