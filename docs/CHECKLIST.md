# Pre-Merge Checklist

Run through every item before opening a PR. Each item catches a real bug found in production skill reviews.

---

## Frontmatter

- [ ] `name` uses lowercase with hyphens (e.g., `email-compliance-intake`)
- [ ] `description` includes what the skill does AND when to use it
- [ ] `description` uses numbered trigger scenarios: `Use when: (1) ..., (2) ..., (3) ...`
- [ ] `description` does not exceed 150 words
- [ ] No `## When to Use` section in the body that duplicates the description

## Structure

- [ ] SKILL.md is under 500 lines (target: < 300)
- [ ] Reference docs are under 300 lines each (target: < 200)
- [ ] Example docs are under 200 lines each (target: < 150)
- [ ] Files over 100 lines include a Table of Contents
- [ ] One-line `## Task` summary exists after the intro
- [ ] No information is duplicated between files or sections

## Confidence Scoring

- [ ] All breakdown values in the scoring table sum to **exactly 1.0**
- [ ] Every JSON example's `confidence_breakdown` sums to the stated `confidence`
- [ ] Field names in breakdowns match exactly across SKILL.md, REFERENCE.md, and EXAMPLE.md
- [ ] Numeric values for each signal are identical across all files (e.g., `entity_name_found` is always `0.10`)
- [ ] `missing_signals` is empty when confidence equals the max possible

## Response Templates

- [ ] No pseudo-template conditionals (`[If condition: "text"]`)
- [ ] Each conditional path has its own separate, explicit template block
- [ ] Both high-confidence and mid-confidence templates are provided
- [ ] Skipped-match and failure-case templates are provided

## Reference Documents

- [ ] Every tool mentioned in the skill has a full JSON call signature
- [ ] Optional/discovery tools are documented with the same format as primary tools
- [ ] Tools are numbered consistently (Tool 0, Tool 1, Tool 2, etc.)
- [ ] All linked/relational fields have explicit matching rules with scenario tables
- [ ] Matching tables include: exact match, word reorder, substring, typo, abbreviation, no overlap
- [ ] Each matching table specifies behavior for multiple matches and no matches

## Tables & Mappings

- [ ] Every category/type defined in classification appears in ALL mapping tables (tags, subservices, priorities)
- [ ] Priority mapping covers the full range with no gaps (e.g., no missing 30-60 day range)
- [ ] Threshold tables cover the full range: high, mid, and low bands with no overlaps or gaps

## Examples

- [ ] EXAMPLE.md exists with a complete worked example (input → classification → action → response)
- [ ] Confidence scores in EXAMPLE.md match the scoring table in SKILL.md
- [ ] Breakdown sums are manually verified for every JSON block in EXAMPLE.md
- [ ] Example action output includes ALL required fields (including linked records)
- [ ] Example uses realistic data, not lorem ipsum

## Scripts (if applicable)

- [ ] Scripts are tested and work with representative inputs
- [ ] Scripts handle errors gracefully with clear error messages
- [ ] No sensitive data is exposed via command-line arguments
- [ ] Script usage instructions in SKILL.md or REFERENCE.md are accurate

## Cross-File Consistency

- [ ] Grep for each confidence field name — identical spelling and value across all files
- [ ] Grep for each category/type name — identical across classification, mapping, and reference
- [ ] All internal links (`[REFERENCE.md](REFERENCE.md)`) point to files that exist
- [ ] No orphan files (every file in the skill directory is referenced somewhere)

---

## Quick Verification Commands

Run these against your skill directory to catch common issues:

```bash
# Check for pseudo-template conditionals
grep -rn "\[If " .skills/your-skill-name/

# Check for confidence value consistency
grep -rn "entity_name_found" .skills/your-skill-name/

# Find all files to verify none are orphaned
find .skills/your-skill-name/ -type f

# Check line counts
wc -l .skills/your-skill-name/*.md
```
