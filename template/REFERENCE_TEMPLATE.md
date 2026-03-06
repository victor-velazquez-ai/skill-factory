# [Integration/Tool Name] Reference

## Table of Contents

- [Required Tools](#required-tools)
- [Fields / Parameters](#fields--parameters)
- [Matching Rules](#matching-rules)
- [Output Format](#output-format)
- [Title / Naming Format](#title--naming-format)

---

## Required Tools

> [Note about tool naming conventions or environment-specific configuration.]

**Tool 0 (optional): `Server:tool_name`** — [What it discovers or sets up]

```json
{
  "tool": "Server:tool_name",
  "parameters": {}
}
```

Use this when [context for when this tool is needed]. [Key identifier format if relevant.]

**Tool 1: `Server:search_tool`** — [What it searches for]

```json
{
  "tool": "Server:search_tool",
  "parameters": {
    "param_1": "[value or instruction]",
    "param_2": "Example value",
    "param_3": 5
  }
}
```

Use this to:
- [Use case 1]
- [Use case 2]
- [Use case 3]

**Tool 2: `Server:create_tool`** — [What it creates]

```json
{
  "tool": "Server:create_tool",
  "parameters": {
    "param_1": "[value]",
    "param_2": "Table/Collection name",
    "fields": {
      "Field1": "Value from classification",
      "Field2": "Derived value",
      "Field3": ["linked_record_id"]
    }
  }
}
```

> **Note:** [Important caveat about the tool — e.g., linked records require IDs, not names.]

---

## Fields / Parameters

**Required:**

| Field | Value |
|-------|-------|
| `Field1` | Source or derivation rule |
| `Field2` | Source or derivation rule |
| `Field3` | Source or derivation rule |

**Optional (when confidently extracted):**

| Field | Value |
|-------|-------|
| `OptionalField1` | When to include |
| `OptionalField2` | When to include |

**Linked / relational fields (only if reliable match exists):**

| Field | Notes |
|-------|-------|
| `LinkedField1` | How to find the linked record |
| `LinkedField2` | How to find the linked record |

---

## Matching Rules

For each linked field, define explicit matching scenarios with scores and actions. Never leave match confidence to agent interpretation.

**[Entity Type 1] Matching:**
- Search `[Table]` by `[Field]` (case-insensitive)

| Scenario | Example (extracted → record) | Score | Action |
|----------|-------------------------------|-------|--------|
| Exact match (case-insensitive) | "Acme Corp" → "Acme Corp" | 1.00 | **Link** |
| All words present, different order | "Corp Acme" → "Acme Corp" | 0.90 | **Link** |
| Clean substring match | "Acme" → "Acme Corp" | 0.75 | **Do not link** — store in Notes |
| Minor typo | "Acma Corp" → "Acme Corp" | 0.65 | **Do not link** — store in Notes |
| Abbreviation only | "AC" → "Acme Corp" | 0.50 | **Do not link** — store in Notes |
| No overlap | "Globex Inc" → "Acme Corp" | 0.00 | **Do not link** |

- If multiple records score >= 0.90: Do not link, store in Notes
- If no match: Store extracted value in Notes, do not create new record

**[Entity Type 2] Matching:**

[Repeat the same table structure with type-specific rules.]

---

## Output Format

**For high-confidence outputs:**

```
[Structured note fields for the high-confidence path]
```

**For mid-confidence outputs:**

```
[Structured note fields with review header and verification checklist]
```

---

## Title / Naming Format

`[Action]: [Category] — [Context] — [Entity]`

Example: `Compliance: Registration needed — Georgia — Horizon Homes LLC`
