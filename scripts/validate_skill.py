#!/usr/bin/env python3
"""
Skill Factory — Validate a skill before packaging.

Checks frontmatter, structure, line counts, confidence math, cross-file consistency,
and common anti-patterns.

Usage:
    python scripts/validate_skill.py <skill-directory>

Example:
    python scripts/validate_skill.py ../agent-skills/.skills/email-compliance-intake
"""

import argparse
import os
import re
import sys
import json


class SkillValidator:
    """Validate a skill directory against Skill Factory best practices."""

    def __init__(self, skill_dir: str):
        self.skill_dir = os.path.abspath(skill_dir)
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.info: list[str] = []

    def error(self, msg: str):
        self.errors.append(msg)

    def warn(self, msg: str):
        self.warnings.append(msg)

    def log(self, msg: str):
        self.info.append(msg)

    # ── Checks ──────────────────────────────────────────────────────────

    def check_directory_exists(self) -> bool:
        if not os.path.isdir(self.skill_dir):
            self.error(f"Directory not found: {self.skill_dir}")
            return False
        return True

    def check_skill_md_exists(self) -> bool:
        path = os.path.join(self.skill_dir, "SKILL.md")
        if not os.path.isfile(path):
            self.error("SKILL.md is missing (required)")
            return False
        self.log("SKILL.md found")
        return True

    def check_frontmatter(self):
        path = os.path.join(self.skill_dir, "SKILL.md")
        if not os.path.isfile(path):
            return

        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        # Check YAML frontmatter exists
        fm_match = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
        if not fm_match:
            self.error("SKILL.md: Missing YAML frontmatter (---)")
            return

        frontmatter = fm_match.group(1)

        # Check name field
        name_match = re.search(r"^name:\s*(.+)$", frontmatter, re.MULTILINE)
        if not name_match:
            self.error("SKILL.md: Missing 'name' in frontmatter")
        else:
            name = name_match.group(1).strip()
            if name == "your-skill-name":
                self.warn("SKILL.md: 'name' still has placeholder value 'your-skill-name'")
            elif not re.match(r"^[a-z][a-z0-9-]*[a-z0-9]$", name):
                self.error(f"SKILL.md: 'name' must be lowercase-with-hyphens, got '{name}'")
            else:
                self.log(f"Skill name: {name}")

        # Check description field
        if "description:" not in frontmatter:
            self.error("SKILL.md: Missing 'description' in frontmatter")
        else:
            # Extract full description (may be multi-line with >-)
            desc_match = re.search(
                r"description:\s*>-?\s*\n((?:\s{2,}.+\n?)+)|description:\s*(.+)",
                frontmatter,
            )
            if desc_match:
                desc = (desc_match.group(1) or desc_match.group(2) or "").strip()
                word_count = len(desc.split())
                if word_count > 150:
                    self.warn(f"SKILL.md: Description is {word_count} words (target: < 150)")
                if "use when" not in desc.lower():
                    self.warn("SKILL.md: Description missing 'Use when:' trigger scenarios")
                self.log(f"Description: {word_count} words")

    def check_line_counts(self):
        limits = {
            "SKILL.md": (300, 500),
            "REFERENCE.md": (200, 300),
            "AIRTABLE_REFERENCE.md": (200, 300),
            "EXAMPLE.md": (150, 200),
        }
        for fname, (target, hard) in limits.items():
            path = os.path.join(self.skill_dir, fname)
            if not os.path.isfile(path):
                continue
            with open(path, "r", encoding="utf-8") as f:
                lines = len(f.readlines())
            if lines > hard:
                self.error(f"{fname}: {lines} lines (hard limit: {hard})")
            elif lines > target:
                self.warn(f"{fname}: {lines} lines (target: < {target})")
            else:
                self.log(f"{fname}: {lines} lines ✓")

    def check_structure(self):
        allowed_dirs = {"scripts", "references", "assets"}
        for item in os.listdir(self.skill_dir):
            full = os.path.join(self.skill_dir, item)
            if os.path.isdir(full) and item not in allowed_dirs:
                self.warn(f"Unexpected directory: {item}/ (expected: scripts/, references/, assets/)")

        # Check for README.md (should not exist in a skill)
        if os.path.isfile(os.path.join(self.skill_dir, "README.md")):
            self.warn("README.md found — skills should not include README files")

    def check_pseudo_conditionals(self):
        """Check for [If ...] anti-pattern in templates."""
        for root, _, files in os.walk(self.skill_dir):
            for fname in files:
                if not fname.endswith(".md"):
                    continue
                path = os.path.join(root, fname)
                with open(path, "r", encoding="utf-8") as f:
                    for i, line in enumerate(f, 1):
                        if re.search(r"\[If\s", line):
                            self.error(f"{fname}:{i}: Pseudo-template conditional found — split into separate templates")

    def check_confidence_sums(self):
        """Scan JSON blocks for confidence breakdowns and verify sums."""
        for root, _, files in os.walk(self.skill_dir):
            for fname in files:
                if not fname.endswith(".md"):
                    continue
                path = os.path.join(root, fname)
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()

                # Find JSON blocks
                json_blocks = re.findall(r"```json\s*\n(.*?)```", content, re.DOTALL)
                for block in json_blocks:
                    try:
                        data = json.loads(block)
                    except json.JSONDecodeError:
                        continue
                    self._check_json_confidence(fname, data)

    def _check_json_confidence(self, fname: str, data):
        """Recursively check confidence breakdowns in parsed JSON."""
        if isinstance(data, dict):
            if "confidence" in data and "confidence_breakdown" in data:
                stated = data["confidence"]
                breakdown = data["confidence_breakdown"]
                if isinstance(breakdown, dict):
                    calc = round(sum(breakdown.values()), 2)
                    if abs(calc - stated) > 0.01:
                        self.error(
                            f"{fname}: Confidence breakdown sums to {calc}, but stated confidence is {stated}"
                        )
            for v in data.values():
                self._check_json_confidence(fname, v)
        elif isinstance(data, list):
            for item in data:
                self._check_json_confidence(fname, item)

    def check_orphan_links(self):
        """Check that internal markdown links point to files that exist."""
        for root, _, files in os.walk(self.skill_dir):
            for fname in files:
                if not fname.endswith(".md"):
                    continue
                path = os.path.join(root, fname)
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                links = re.findall(r"\[.*?\]\(([^)]+)\)", content)
                for link in links:
                    if link.startswith("http") or link.startswith("#"):
                        continue
                    target = os.path.normpath(os.path.join(root, link))
                    if not os.path.exists(target):
                        self.warn(f"{fname}: Broken link to '{link}'")

    # ── Run ─────────────────────────────────────────────────────────────

    def run(self) -> bool:
        if not self.check_directory_exists():
            return False

        self.check_skill_md_exists()
        self.check_frontmatter()
        self.check_line_counts()
        self.check_structure()
        self.check_pseudo_conditionals()
        self.check_confidence_sums()
        self.check_orphan_links()

        return len(self.errors) == 0

    def report(self):
        print(f"\n{'='*60}")
        print(f"  Skill Validation: {os.path.basename(self.skill_dir)}")
        print(f"{'='*60}\n")

        if self.info:
            for msg in self.info:
                print(f"  ℹ  {msg}")
            print()

        if self.warnings:
            print(f"  ⚠  {len(self.warnings)} warning(s):\n")
            for msg in self.warnings:
                print(f"     • {msg}")
            print()

        if self.errors:
            print(f"  ✗  {len(self.errors)} error(s):\n")
            for msg in self.errors:
                print(f"     • {msg}")
            print()
            print("  RESULT: FAILED — fix errors before packaging.\n")
        else:
            print("  ✓  RESULT: PASSED\n")


def main():
    parser = argparse.ArgumentParser(description="Validate a skill against Skill Factory best practices.")
    parser.add_argument("skill_dir", help="Path to the skill directory to validate")
    args = parser.parse_args()

    validator = SkillValidator(args.skill_dir)
    passed = validator.run()
    validator.report()
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
