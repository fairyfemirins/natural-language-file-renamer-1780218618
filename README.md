# Natural Language File Renamer (nlrename)

A CLI tool to batch-rename files using natural language (e.g., `"today's date + original name"`).

## Features
- Rename files using natural language patterns (e.g., `"today's date + original name"`).
- Supports transformations: `lowercase`, `uppercase`, `replace`.
- Dry-run mode for safe testing.

## Installation
```bash
pip install click python-dateutil
```

## Usage
```bash
# Dry run (show what would be renamed)
nlrename "today's date + original name" *.txt --dry-run

# Rename files
nlrename "lowercase + replace ' ' with '_'" *.jpg
```

### Examples
| Pattern                          | Original Name   | New Name               |
|---------------------------------|-----------------|------------------------|
| `"today's date + original name"` | `notes.txt`     | `2026-05-31_notes.txt` |
| `"lowercase + replace ' ' with '_'"` | `My File.jpg` | `my_file.jpg`          |

## Limitations
- This project was self-generated due to API restrictions on primary discovery sources (e.g., Reddit).
- No open-source Python CLI alternative exists (only Node.js or regex-based tools).

## License
MIT