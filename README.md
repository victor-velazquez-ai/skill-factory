# Skill Factory

A production-ready template and best practices toolkit for building enterprise-level Claude Code agent skills.

## What Is This?

Every time you need to build a new agent skill, start here. This repo gives you:

1. **A ready-to-copy skill template** with the correct structure and frontmatter
2. **A best practices guide** distilled from real production skill reviews
3. **A pre-merge checklist** to catch common bugs before they ship
4. **A reference doc template** for skills that need external documentation

## Quick Start

```bash
# 1. Scaffold a new skill (recommended)
python scripts/create_skill.py my-skill-name --output /path/to/your-repo/.skills

# 2. Fill in SKILL.md frontmatter and workflow
# 3. Follow the guide in docs/BEST_PRACTICES.md
# 4. Validate before merge
python scripts/validate_skill.py /path/to/your-repo/.skills/my-skill-name
# 5. Run through docs/CHECKLIST.md before opening a PR
```

Or copy the template manually:

```bash
cp -r template/ /path/to/your-repo/.skills/your-skill-name/
```

## Repo Structure

```
skill-factory/
├── README.md                          # You are here
├── scripts/
│   ├── create_skill.py                # CLI: scaffold a new skill from template
│   └── validate_skill.py              # CLI: validate a skill before packaging
├── template/                          # The skill template (copied per new skill)
│   ├── SKILL.md                       # Skill definition template
│   ├── REFERENCE_TEMPLATE.md          # Reference doc template (if needed)
│   ├── EXAMPLE_TEMPLATE.md            # Worked example template (if needed)
│   ├── scripts/
│   │   └── example_script.py          # Example script (delete if not needed)
│   └── assets/
│       └── example_template.txt       # Example asset (delete if not needed)
├── docs/
│   ├── BEST_PRACTICES.md              # Enterprise-level skill design guide
│   ├── CHECKLIST.md                   # Pre-merge review checklist
│   ├── SKILL_ANATOMY.md               # Deep dive into each section of a skill
│   └── ANTI_PATTERNS.md               # Common mistakes and how to fix them
└── .gitignore
```

## When to Use Each File

| Situation | Action |
|-----------|--------|
| Starting a new skill? | Run `python scripts/create_skill.py` or copy `template/` |
| Writing the skill? | Follow `docs/BEST_PRACTICES.md` and `docs/SKILL_ANATOMY.md` |
| Ready to submit a PR? | Run `python scripts/validate_skill.py`, then `docs/CHECKLIST.md` |
| Stuck on a design decision? | Check `docs/ANTI_PATTERNS.md` |

## Core Principles

1. **Concise over verbose** — The context window is shared. Every line must earn its place.
2. **Explicit over implicit** — Never leave decisions to agent interpretation when you can specify.
3. **Tables over prose** — Structured data is easier for agents to follow than paragraphs.
4. **Separate concerns** — SKILL.md is the workflow; reference docs hold the details.
5. **Test the math** — If your skill has numbers, every example must add up correctly.
