# [Skill Name] — Worked Example

## Input

```
[Paste or describe a realistic input that exercises the skill's main path.
Include enough detail to trigger multiple categories/matches if the skill supports them.]
```

## Classification

**Step 1: Scan for indicators**
- [Indicator type]: "[extracted value]" ✓
- [Indicator type]: "[extracted value]" ✓
- [Indicator type]: "[extracted value]" ✓
- [Indicator type]: Not found ✗

**Step 2: Identify ALL matches**
- `category_a` — [Why this category matched]
- `category_b` — [Why this category matched]

Each match is scored independently.

**Step 3: Calculate confidence per match**

| Signal | Match 1 (category_a) | Match 2 (category_b) |
|--------|----------------------|----------------------|
| [Signal A] | +0.30 | +0.30 |
| [Signal B] | +0.25 | +0.25 |
| [Signal C] | +0.20 | +0.20 |
| [Signal D] | +0.15 | +0.15 |
| [Signal E] | +0.10 | +0.10 |
| **Total** | **1.0** | **1.0** |

> **Verify:** Each column must sum to the stated total. Check manually before committing.

**Step 4: Output JSON**

```json
{
  "matches": [
    {
      "category": "category_a",
      "confidence": 1.0,
      "confidence_breakdown": {
        "signal_a": 0.30,
        "signal_b": 0.25,
        "signal_c": 0.20,
        "signal_d": 0.15,
        "signal_e": 0.10
      },
      "key_field_1": "extracted_value",
      "key_field_2": "extracted_value",
      "deadline": "2026-03-15",
      "priority": "Medium",
      "suggested_title": "Action: Category A — Context — Entity",
      "notes": "Brief explanation of this match.",
      "missing_signals": []
    },
    {
      "category": "category_b",
      "confidence": 1.0,
      "confidence_breakdown": {
        "signal_a": 0.30,
        "signal_b": 0.25,
        "signal_c": 0.20,
        "signal_d": 0.15,
        "signal_e": 0.10
      },
      "key_field_1": "extracted_value",
      "key_field_2": "extracted_value",
      "deadline": "2026-03-15",
      "priority": "Medium",
      "suggested_title": "Action: Category B — Context — Entity",
      "notes": "Brief explanation of this match.",
      "missing_signals": []
    }
  ]
}
```

## Decision

Both matches: confidence 1.0 >= 0.85 → Execute both actions automatically.

## Actions Taken

**Action 1 (category_a):**
```json
{
  "fields": {
    "Title": "Action: Category A — Context — Entity",
    "Status": "To Do",
    "Priority": "Medium",
    "Tags": ["Tag1", "Tag2"],
    "Due Date": "2026-03-15",
    "LinkedField1": ["rec123456"],
    "LinkedField2": ["rec789012"],
    "Notes": "**Source:** source_info\n**Confidence:** 1.0\n**Category:** category_a\n..."
  }
}
```

**Action 2 (category_b):**
```json
{
  "fields": {
    "Title": "Action: Category B — Context — Entity",
    "Status": "To Do",
    "Priority": "Medium",
    "Tags": ["Tag1", "Tag3"],
    "Due Date": "2026-03-15",
    "LinkedField1": ["rec123456"],
    "LinkedField2": ["rec789012"],
    "Notes": "**Source:** source_info\n**Confidence:** 1.0\n**Category:** category_b\n..."
  }
}
```

## Response

```
2 action(s) completed from this input.

1. Title: Action: Category A — Context — Entity
   Status: To Do
   Priority: Medium
   Record: recXXXXXXXXX

2. Title: Action: Category B — Context — Entity
   Status: To Do
   Priority: Medium
   Record: recYYYYYYYYY
```
