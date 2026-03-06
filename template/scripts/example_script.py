#!/usr/bin/env python3
"""
Example script for the skill.

This script demonstrates the basic structure for skill scripts.
Replace this with your actual implementation.
"""

import sys
import argparse


def main():
    """Main function for the script."""
    parser = argparse.ArgumentParser(
        description="Example script — replace with your actual description"
    )
    parser.add_argument(
        "input",
        help="Input parameter description"
    )
    parser.add_argument(
        "--option",
        default="default_value",
        help="Optional parameter with default value"
    )

    args = parser.parse_args()

    try:
        result = process_input(args.input)
        print(f"Result: {result}")
        return 0
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return 1


def process_input(input_value):
    """
    Process the input and return a result.

    Replace this with your actual processing logic.
    """
    return f"Processed: {input_value}"


if __name__ == "__main__":
    sys.exit(main())
