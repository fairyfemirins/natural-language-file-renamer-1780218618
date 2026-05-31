#!/usr/bin/env python3
"""
Natural Language File Renamer (nlrename)
A CLI tool to batch-rename files using natural language (e.g., "today's date + original name").

Usage:
  nlrename "<pattern>" <files>...
  nlrename --help

Examples:
  nlrename "today's date + original name" *.txt
  nlrename "lowercase + replace ' ' with '_'" *.jpg
"""

import os
import re
import click
from datetime import datetime
from typing import List, Optional


@click.command()
@click.argument("pattern", type=str)
@click.argument("files", type=click.Path(exists=True), nargs=-1)
@click.option("--dry-run", is_flag=True, help="Show what would be renamed without actually doing it.")
def cli(pattern: str, files: List[str], dry_run: bool) -> None:
    """Rename files using natural language patterns."""
    if not files:
        raise click.UsageError("No files provided.")

    for file_path in files:
        dir_name, old_name = os.path.split(file_path)
        new_name = apply_pattern(pattern, old_name)
        new_path = os.path.join(dir_name, new_name)

        if dry_run:
            click.echo(f"[DRY RUN] {old_name} -> {new_name}")
        else:
            os.rename(file_path, new_path)
            click.echo(f"Renamed: {old_name} -> {new_name}")


def apply_pattern(pattern: str, filename: str) -> str:
    """Apply natural language pattern to a filename."""
    name, ext = os.path.splitext(filename)
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Replace placeholders
    pattern = pattern.replace("today's date", today)
    pattern = pattern.replace("original name", name)
    pattern = pattern.replace("extension", ext[1:] if ext else "")
    
    # Apply transformations
    if "lowercase" in pattern:
        pattern = pattern.replace("lowercase", "").lower()
    if "uppercase" in pattern:
        pattern = pattern.replace("uppercase", "").upper()
    if "replace" in pattern:
        # Extract replace patterns (e.g., "replace ' ' with '_'")
        replace_match = re.search(r"replace ['\"](.*?)['\"] with ['\"](.*?)['\"]", pattern)
        if replace_match:
            old, new = replace_match.groups()
            # Remove the replace instruction from the pattern
            pattern = pattern.replace(replace_match.group(0), "").strip()
            # Apply the replacement
            pattern = pattern.replace(old, new)
    
    # Remove any remaining transformation keywords
    pattern = re.sub(r"\b(lowercase|uppercase|replace)\b.*?(\s|$)", "", pattern).strip()
    
    return f"{pattern}{ext}"
    cli()