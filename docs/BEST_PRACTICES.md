# Best Practices for Enterprise-Level Skills

Lessons distilled from real production skill reviews. Follow these to avoid rework.

## Table of Contents

- [1. Frontmatter & Description](#1-frontmatter--description)
- [2. Structure & Sections](#2-structure--sections)
- [3. Confidence Scoring](#3-confidence-scoring)
- [4. Response Templates](#4-response-templates)
- [5. Reference Documents](#5-reference-documents)
- [6. Matching & Linking Rules](#6-matching--linking-rules)
- [7. Tables & Mappings](#7-tables--mappings)
- [8. Scripts & Tools](#8-scripts--tools)
- [9. Context Window Budget](#9-context-window-budget)

---

## 1. Frontmatter & Description

The `description` in YAML frontmatter is the **primary trigger mechanism**. It determines when the skill activates.

**Rules:**
- Include both **what** the skill does and **when** to use it
- Use numbered trigger scenarios: `Use when: (1) ..., (2) ..., (3) ...`
- Be specific — vague descriptions lead to false activations or missed triggers
- Do NOT repeat the description content as a `## When to Use` section in the body

**Good:**
```yaml
description: >-
  Automatically classifies incoming text/email for compliance relevance and creates
  Airtable Tasks when compliance triggers are detected. Uses Airtable MCP to write
  to the Tasks table. Use when: (1) the user shares an email or text that may
  contain compliance obligations, (2) the user asks to process incoming messages
  for compliance triggers, (3) the user wants to create compliance tasks from
  email content.
```

**Bad:**
```yaml
description: A skill for handling compliance emails
```

---

## 2. Structure & Sections

### Keep SKILL.md Under 500 Lines

The context window is shared with everything else the agent needs. Every line must earn its token cost.

**How to stay lean:**
- Move tool schemas, field definitions, and matching rules → `REFERENCE.md`
- Move worked examples → `EXAMPLE.md`
- Keep SKILL.md as the **workflow orchestrator** that links to detail docs

### Use a One-Line Task Summary

After the intro, state the skill's pipeline in a single line:

```
## Task

Analyze input → Classify ALL triggers → For each trigger above threshold → Create Task → Return response.
```

This gives the agent a mental model of the full flow before diving into details.

### Do Not Duplicate Information

If content exists in the frontmatter description, do not repeat it in a body section. Each piece of information should live in exactly one place. Common duplication to avoid:

- `## When to Use` that restates the `description` triggers
- Inline tool schemas that duplicate `REFERENCE.md`
- Multiple copies of the same example in different sections

### Add a Table of Contents for Long Files

Any file exceeding **100 lines** should include a table of contents after the title. Use standard markdown anchor links.

---

## 3. Confidence Scoring

### Every Example Must Sum Correctly

This is the #1 source of bugs in skill reviews. If a confidence breakdown shows:
```json
"compliance_keywords": 0.30,
"deadline_mentioned": 0.25,
"trigger_type_match": 0.20,
"jurisdiction_stated": 0.15,
"entity_name_found": 0.10
```

Then `confidence` **must** equal `1.0`, not `0.95` or any other number.

**Verification rule:** For every JSON example in the skill, manually sum the breakdown values and confirm they equal the stated confidence. Do this for SKILL.md, REFERENCE.md, and EXAMPLE.md.

### Use the Same Field Names Everywhere

If the scoring table says `entity_name_found`, the JSON breakdown must use `entity_name_found` — not `entity_found` or `name_found`. Pick names once and use them consistently across all files.

### Use Consistent Values Across Files

If `entity_name_found = 0.10` in SKILL.md, it must also be `0.10` in EXAMPLE.md and REFERENCE.md. A single file using `0.05` is a bug.

---

## 4. Response Templates

### Never Use Pseudo-Template Conditionals

This is a major anti-pattern:
```
[If confidence < 0.85: "⚠️ REVIEW REQUIRED"]
```

The agent may interpret this inconsistently. Instead, provide **separate, explicit templates** for each path:

**Good (two separate templates):**
```markdown
**For high-confidence actions:**
[Template A — clean path]

**For mid-confidence actions:**
[Template B — with review header and verification checklist]
```

**Bad (inline conditionals):**
```
[If condition: "text to include"]
[If other_condition: "other text"]
```

### Apply This Rule Everywhere

Check response templates, internal notes formats, and any other templated output. Every conditional path should be its own block.

---

## 5. Reference Documents

### When to Create a Reference Doc

Create a separate `REFERENCE.md` (or domain-specific name like `AIRTABLE_REFERENCE.md`) when the skill needs:

- Tool/API call signatures with JSON schemas
- Field definitions and mapping rules
- Matching rules with scenario tables
- Structured note formats

### Reference Doc Standards

- Always include a **Table of Contents** (these files tend to be long)
- Show every tool with a **complete JSON call signature** — even optional tools
- Number tools consistently: Tool 0, Tool 1, Tool 2, etc.
- Include concrete examples in the signatures (not just `[placeholder]`)

### Don't Make Tools Second-Class Citizens

If a tool is mentioned anywhere in the skill (even as "optional"), it deserves the same documentation format as the primary tools: name, description, JSON call signature, and usage notes.

---

## 6. Matching & Linking Rules

### Never Use Vague Confidence Thresholds

This leaves too much to agent interpretation:
```
Match criteria: Must match exactly or be a clear substring match
Confidence threshold: Only link if match confidence >= 0.90
```

Instead, define an **explicit scenario table** with concrete examples, scores, and actions:

| Scenario | Example (extracted → record) | Score | Action |
|----------|-------------------------------|-------|--------|
| Exact match (case-insensitive) | "Acme Corp" → "Acme Corp" | 1.00 | **Link** |
| All words present, different order | "Corp Acme" → "Acme Corp" | 0.90 | **Link** |
| Clean substring | "Acme" → "Acme Corp" | 0.75 | **Do not link** — store in Notes |
| Minor typo | "Acma Corp" → "Acme Corp" | 0.65 | **Do not link** — store in Notes |
| Abbreviation only | "AC" → "Acme Corp" | 0.50 | **Do not link** — store in Notes |
| No overlap | "Globex" → "Acme Corp" | 0.00 | **Do not link** |

### Cover All Entity Types

If the skill links to 4 entity types but only 2 have matching rules, the agent will improvise for the other 2. Define rules for **every linkable entity**.

---

## 7. Tables & Mappings

### Cover All Categories in Every Mapping

If the skill defines 6 categories, then every mapping table (tags, subservices, priorities) must account for all 6. A table missing a category is a bug — the agent will guess or skip it.

**Example bug:**
- 6 trigger types defined in classification
- Subservice mapping only covers 3 of them
- Agent encounters unmapped type → unpredictable behavior

### Avoid Gaps in Ranges

Priority mappings and threshold tables must cover the full range with no gaps:

**Bad (30-60 day gap):**
| Condition | Priority |
|-----------|----------|
| deadline 14-30 days | Medium |
| deadline > 60 days | Low |

**Good (continuous coverage):**
| Condition | Priority |
|-----------|----------|
| deadline 14-30 days | Medium |
| deadline 30-60 days | Low |
| deadline > 60 days | Low |

---

## 8. Scripts & Tools

### Assess Complexity Before Committing

Scripts add maintenance burden. Before including a script, ask:

1. Is the logic deterministic and well-defined? → Script is appropriate
2. Is the logic complex with many edge cases? → Consider deferring to a later version
3. Does the script handle sensitive data? → Extra scrutiny on security

If you're unsure about edge cases, it's better to ship v1 without the script and add it later when patterns are clear.

### Security: Never Pass Sensitive Data as CLI Arguments

Command-line arguments are visible in:
- Terminal command history
- Process lists (`ps`, Task Manager)
- System logs

If a script must process sensitive data, use file-based input (write to a temp file via the agent's file-creation tool, then pass the file path) or stdin piping as alternatives.

---

## 9. Context Window Budget

### Target Sizes

| File | Target | Hard Limit |
|------|--------|------------|
| SKILL.md | < 300 lines | 500 lines |
| Reference docs | < 200 lines each | 300 lines |
| Example docs | < 150 lines | 200 lines |
| Frontmatter description | < 100 words | 150 words |

### What to Cut

When a file is too long, move content in this order:
1. Detailed tool schemas → `REFERENCE.md`
2. Worked examples → `EXAMPLE.md`
3. Background explanations → delete (the agent doesn't need them)
4. Verbose prose → convert to tables
