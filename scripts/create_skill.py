#!/usr/bin/env python3
"""
Skill Factory — Create a new skill from the template.

Usage:
    python scripts/create_skill.py <skill-name> --output <path>

Example:
    python scripts/create_skill.py email-compliance-intake --output ../agent-skills/.skills
"""

import argparse
import os
import shutil
import sys
import re


TEMPLATE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")


def validate_skill_name(name: str) -> bool:
    """Validate skill name is lowercase-with-hyphens."""
    return bool(re.match(r"^[a-z][a-z0-9-]*[a-z0-9]$", name)) and "--" not in name


def create_skill(skill_name: str, output_dir: str) -> str:
    """Copy the template into output_dir/skill_name and personalize it."""
    if not validate_skill_name(skill_name):
        print(f"Error: '{skill_name}' is not a valid skill name.", file=sys.stderr)
        print("  Rules: lowercase letters, digits, and hyphens only.", file=sys.stderr)
        print("  Must start with a letter, no consecutive hyphens.", file=sys.stderr)
        return ""

    if not os.path.isdir(TEMPLATE_DIR):
        print(f"Error: Template directory not found at {TEMPLATE_DIR}", file=sys.stderr)
        return ""

    dest = os.path.join(output_dir, skill_name)

    if os.path.exists(dest):
        print(f"Error: '{dest}' already exists. Choose a different name or remove it first.", file=sys.stderr)
        return ""

    # Copy the full template tree
    shutil.copytree(TEMPLATE_DIR, dest)

    # Personalize SKILL.md frontmatter
    skill_md_path = os.path.join(dest, "SKILL.md")
    if os.path.isfile(skill_md_path):
        with open(skill_md_path, "r", encoding="utf-8") as f:
            content = f.read()
        content = content.replace("your-skill-name", skill_name)
        title = skill_name.replace("-", " ").title()
        content = content.replace("Your Skill Name", title)
        with open(skill_md_path, "w", encoding="utf-8") as f:
            f.write(content)

    # Personalize EXAMPLE_TEMPLATE.md
    example_path = os.path.join(dest, "EXAMPLE_TEMPLATE.md")
    if os.path.isfile(example_path):
        with open(example_path, "r", encoding="utf-8") as f:
            content = f.read()
        title = skill_name.replace("-", " ").title()
        content = content.replace("[Skill Name]", title)
        # Rename to EXAMPLE.md
        new_example_path = os.path.join(dest, "EXAMPLE.md")
        with open(new_example_path, "w", encoding="utf-8") as f:
            f.write(content)
        os.remove(example_path)

    # Rename REFERENCE_TEMPLATE.md → REFERENCE.md
    ref_template_path = os.path.join(dest, "REFERENCE_TEMPLATE.md")
    if os.path.isfile(ref_template_path):
        ref_path = os.path.join(dest, "REFERENCE.md")
        os.rename(ref_template_path, ref_path)

    return dest


def main():
    parser = argparse.ArgumentParser(
        description="Create a new skill from the Skill Factory template."
    )
    parser.add_argument(
        "name",
        help="Skill name (lowercase-with-hyphens, e.g. 'email-compliance-intake')"
    )
    parser.add_argument(
        "--output", "-o",
        default=".",
        help="Parent directory where the skill folder will be created (default: current directory)"
    )

    args = parser.parse_args()

    output_dir = os.path.abspath(args.output)
    os.makedirs(output_dir, exist_ok=True)

    dest = create_skill(args.name, output_dir)
    if not dest:
        sys.exit(1)

    print(f"✓ Skill '{args.name}' created at: {dest}")
    print()
    print("Next steps:")
    print(f"  1. Edit {os.path.join(dest, 'SKILL.md')} — fill in frontmatter and workflow")
    print(f"  2. Edit {os.path.join(dest, 'REFERENCE.md')} — add tool schemas and matching rules")
    print(f"  3. Edit {os.path.join(dest, 'EXAMPLE.md')} — write a worked example")
    print(f"  4. Add scripts to {os.path.join(dest, 'scripts/')} if needed")
    print(f"  5. Add assets to {os.path.join(dest, 'assets/')} if needed")
    print(f"  6. Delete any example files you don't need")
    print(f"  7. Run: python scripts/validate_skill.py {dest}")


if __name__ == "__main__":
    main()
