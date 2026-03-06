# Skill Anatomy — Section by Section

A deep dive into every section of a well-structured skill and what it should contain.

---

## SKILL.md Sections

### Frontmatter

```yaml
---
name: skill-name
description: >-
  What the skill does. What tools it uses. Use when: (1) ..., (2) ..., (3) ...
---
```

| Field | Purpose | Rules |
|-------|---------|-------|
| `name` | Unique identifier | Lowercase, hyphens, no spaces |
| `description` | Trigger mechanism + summary | Include "Use when:" with numbered scenarios |

The description is the **only thing** always loaded in context. It must be precise enough to trigger correctly and specific enough to avoid false activations.

### Title + One-Liner

```markdown
# Skill Name

One sentence describing the outcome.
```

This overviews the skill for human readers. Keep it to one line — the description already has the detail.

### Success Target

```markdown
**Success target:** 90%+ of X produce correct Y.
```

Defines what "working" means. Use a measurable metric. This helps reviewers evaluate the skill's design choices.

### Task Summary

```markdown
## Task

Step A → Step B → Step C → Return result.
```

One-line pipeline overview. The agent reads this first and uses it as a mental model for the full workflow that follows.

### Input Section

Defines what the skill accepts. Include:
- Primary format with field definitions
- Fallback format (usually raw text)
- How to handle missing fields

### Classification / Analysis Section

The core logic. Must include:

1. **Categories table** — Every type the skill can detect, with descriptions and example indicators
2. **Step-by-step process** — Numbered steps the agent follows
3. **Confidence scoring** — Point-based system with a table of signals and points
4. **Examples** — At least 2-3 worked scores showing the math
5. **What to ask if missing** — Questions to fill gaps
6. **Output schema** — JSON structure for the classification result
7. **Threshold table** — What action to take at each confidence band

### Decision Logic

Pseudocode block showing the full decision tree. Keep it simple — numbered steps with clear conditions. Include error handling path.

### Action Section

Brief section that delegates to the reference doc:

```markdown
## 4. Execute Action

Use **[Tool Name]** to [action].

For tool schemas and field definitions, read [REFERENCE.md](REFERENCE.md).
```

This keeps SKILL.md lean. All tool details live in the reference doc.

### Response Templates

Separate, explicit templates for each outcome path:
- Success (high confidence)
- Success (mid confidence, with review flag)
- Skipped matches (below threshold)
- Failures
- No matches found
- All below threshold

**Never** use inline conditionals in templates.

### Mapping Tables

Cover **every** category defined in classification:
- Tag/category mapping
- Priority mapping (full range, no gaps)
- Any other domain-specific mapping

### Error Handling

Table of error scenarios and what to do for each. Cover:
- Input parsing failures
- Invalid classification output
- Action failures (partial and total)
- All-below-threshold scenario

### Example Link

```markdown
## Example

For a complete worked example, read [EXAMPLE.md](EXAMPLE.md).
```

---

## REFERENCE.md Sections

### Table of Contents

Required for any file over 100 lines (reference docs almost always qualify).

### Tool Definitions

Every tool the skill uses, in order:
- Tool 0 (optional/discovery)
- Tool 1 (primary search/read)
- Tool 2 (primary write/create)

Each tool gets: name, description, JSON call signature, usage notes.

### Field Definitions

Tables for required, optional, and linked/relational fields.

### Matching Rules

Scenario tables for every linkable entity. Each table must cover:
- Exact match
- Word reorder
- Substring
- Typo
- Abbreviation
- No overlap

Plus: behavior for multiple matches and no matches.

### Output Formats

Separate templates for high-confidence and mid-confidence outputs. No inline conditionals.

### Naming/Title Format

Standard format string with example.

---

## EXAMPLE.md Sections

### Input

A realistic, complete input that exercises the skill's main path.

### Classification Walkthrough

Step-by-step showing how the classification process applies to this specific input. Include:
- Indicators found
- Categories matched
- Confidence calculation table (must sum correctly)
- Full JSON output

### Decision

One-line summary of what the thresholds determined.

### Action Output

Complete JSON for every action taken, including ALL fields (especially linked records).

### Response

The exact text the user would see.
