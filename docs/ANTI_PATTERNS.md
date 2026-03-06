# Anti-Patterns — Common Mistakes and How to Fix Them

Every anti-pattern listed here was found in a real skill review. Learn from them.

---

## 1. Pseudo-Template Conditionals

**The mistake:**
```
[If confidence < 0.85: "⚠️ REVIEW REQUIRED (mid confidence)\n\n"]
**Source:** [sender]
**Confidence:** [score]
[If confidence < 0.85: "\n**What to verify:**\n- [ ] checklist..."]
```

**Why it's bad:** This mixes programming syntax with markdown. The agent may interpret the brackets literally, skip the conditional, or apply it inconsistently.

**The fix:** Provide separate, complete templates for each path:

```markdown
**For high-confidence (>= 0.85):**
[Template A — no review flag]

**For mid-confidence (0.45–0.84):**
[Template B — with review flag and verification checklist]
```

**Rule:** If you see `[If` anywhere in a template, split it into separate blocks.

---

## 2. Math That Doesn't Add Up

**The mistake:**
```json
{
  "confidence": 0.95,
  "confidence_breakdown": {
    "signal_a": 0.30,
    "signal_b": 0.25,
    "signal_c": 0.20,
    "signal_d": 0.15,
    "signal_e": 0.10
  },
  "missing_signals": []
}
```

0.30 + 0.25 + 0.20 + 0.15 + 0.10 = **1.0**, not 0.95. And `missing_signals` is empty, so nothing was deducted.

**Why it's bad:** The agent will either follow the stated confidence (wrong) or recalculate (inconsistent with the skill's own examples). Reviewers will flag it.

**The fix:** Manually sum every breakdown in every JSON block. If the sum doesn't match, fix it before committing.

---

## 3. Inconsistent Values Across Files

**The mistake:**
- SKILL.md scoring table: `entity_name_found: +0.10`
- SKILL.md JSON example: `"entity_name_found": 0.05`

**Why it's bad:** The agent sees contradictory instructions. It may use either value, producing unpredictable scores.

**The fix:** Grep for every field name across all files. Every occurrence must use the same value.

```bash
grep -rn "entity_name_found" .skills/your-skill-name/
```

---

## 4. Vague Matching Rules

**The mistake:**
```
Match criteria: Extracted name must match exactly or be a clear substring match
Confidence threshold: Only link if match confidence >= 0.90
```

**Why it's bad:** "Clear substring match" is subjective. The agent decides what "clear" means, and it will decide differently each time.

**The fix:** Explicit scenario table with concrete examples and scores:

| Scenario | Example | Score | Action |
|----------|---------|-------|--------|
| Exact match | "Acme Corp" → "Acme Corp" | 1.00 | Link |
| Substring | "Acme" → "Acme Corp" | 0.75 | Do not link |

---

## 5. Incomplete Mapping Tables

**The mistake:** Skill defines 6 trigger types, but the subservice mapping only covers 3 of them.

**Why it's bad:** When the agent encounters an unmapped type, it either guesses (wrong) or leaves the field blank (incomplete).

**The fix:** Every mapping table must have a row for every category. If a category has no natural mapping, add it with an explicit "Leave blank" action:

```
| `bank_account` | Leave blank (no standard subservice match) |
```

---

## 6. Gaps in Range Coverage

**The mistake:**
```
| deadline 14-30 days | Medium |
| deadline > 60 days  | Low    |
```

What about 30-60 days? The agent must guess.

**The fix:** Cover the full range continuously:
```
| deadline 14-30 days | Medium |
| deadline 30-60 days | Low    |
| deadline > 60 days  | Low    |
```

---

## 7. Redundant Sections

**The mistake:** The frontmatter description says "Use when: (1) user shares an email..." and the body has a `## When to Use` section saying the same thing with bullet points.

**Why it's bad:** Wastes context window tokens. Creates a maintenance burden — when you update one, you forget the other, and they diverge.

**The fix:** Information lives in one place. If it's in the description, don't repeat it. If a section only restates the frontmatter, delete it.

---

## 8. Second-Class Optional Tools

**The mistake:** Primary tools get full JSON call signatures. An optional discovery tool gets a passing mention in a blockquote:

> Use `airtable_list_bases` to find the base_id.

**Why it's bad:** The agent has no call signature to follow. It may hallucinate parameters or call the tool incorrectly.

**The fix:** Every tool — including optional ones — gets the same documentation format: name, description, JSON call signature, usage notes.

---

## 9. Missing Linked Records in Examples

**The mistake:** The reference doc shows `Client` and `Legal Entity` as linked fields, but the worked example's Airtable output omits them.

**Why it's bad:** The example is the agent's most concrete guide. If linked records aren't in the example, the agent may think they're not needed.

**The fix:** Example action outputs must include ALL fields that the reference doc defines, including linked records.

---

## 10. Premature Complexity

**The mistake:** Adding a redaction script with complex regex patterns for v1 of a skill, before knowing if it's even needed.

**Why it's bad:** Edge cases in non-deterministic agent environments are hard to predict. Scripts that seem simple can produce unexpected results when the agent invokes them.

**The fix:** Ship the simplest version that works. Add complexity (scripts, redaction, etc.) only after real usage reveals the need. Note deferred features in a comment or issue for later.

---

## Quick Reference

| Anti-Pattern | Detection | Fix |
|-------------|-----------|-----|
| Pseudo-template conditionals | `grep "\[If " *.md` | Split into separate templates |
| Math errors | Sum each breakdown manually | Fix confidence to match sum |
| Inconsistent values | `grep -rn "field_name"` | Use one value everywhere |
| Vague matching | Look for "clear", "obvious", "reasonable" | Add scenario table |
| Incomplete mappings | Count categories vs. table rows | Add rows for every category |
| Range gaps | Check adjacent rows in priority tables | Fill continuous ranges |
| Redundant sections | Compare frontmatter to body | Delete duplicates |
| Under-documented tools | Compare tool mentions to signatures | Give all tools full docs |
| Incomplete examples | Compare example fields to reference fields | Include all fields |
| Premature complexity | Ask "do we need this for v1?" | Defer and track for later |
