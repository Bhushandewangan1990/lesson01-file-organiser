# File Organiser Automation

## Business problem
Offices accumulate mixed files (invoices, reports, images) in shared folders.
Sorting them by hand wastes staff time and causes misfiled documents.

## What it does
- Scans an inbox folder and sorts files into documents / spreadsheets / images / others.
- Never overwrites an existing file.
- Supports `--dry-run` to preview changes before moving anything.
- Writes a log of every action and prints a JSON result for other tools.

## Architecture
Node-RED (trigger) -> Python script (worker) -> sorted folders + log + JSON result

## Tech stack
Python 3.12 (standard library only), Node-RED v5, Windows 11. All open source.

## How to run
1. `python -m venv .venv` then `.\.venv\Scripts\Activate.ps1`
2. Preview: `python organiser.py C:\path\to\inbox --dry-run`
3. Run: `python organiser.py C:\path\to\inbox`

## Example output
{"dry_run": false, "moved": [{"file": "invoice.pdf", "to": "documents"}], "errors": [], "count": 1}

## Limitations
Sorts by file extension only, not by content. Windows paths tested.

## Future improvements
AI-based sorting by content (Phase 2), email notification, scheduled runs.

## Screenshot
![Node-RED flow](node-red-flow.png)