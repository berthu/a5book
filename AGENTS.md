<!-- From: /Users/alhu/git/a5book/AGENTS.md -->
# AGENTS.md — a5book

> This file is intended for AI coding agents. It describes the current state of the project, its conventions, and anything agents need to know before making changes.

---

## Project Overview

**Name:** `a5book`

**Purpose:** A minimal PDF booklet imposition tool. It takes a portrait PDF and produces a landscape PDF laid out so that, after double-sided printing (short-edge flip) and cutting each sheet in half, the resulting pages read in the original sequential order.

**Current State:** Core script (`impose.py`) and test utility (`make_test.py`) are implemented. No packaging or CI yet.

---

## Booklet Ordering Algorithm

The input PDF is treated as a sequence of portrait pages. Pages are grouped into **sheets** of 4 pages each. If the page count is not a multiple of 4, the sequence is padded with blank pages.

For each sheet *s* (0-indexed), with base page number `base = s * 4 + 1`:

| Side | Left half | Right half |
|------|-----------|------------|
| Front | `base + 0` | `base + 2` |
| Back  | `base + 3` | `base + 1` |

**Example (8-page input):**
- Output page 1 (front): 1 | 3
- Output page 2 (back):  4 | 2
- Output page 3 (front): 5 | 7
- Output page 4 (back):  8 | 6

Print the output double-sided with **flip on short edge**, then cut vertically down the middle of each landscape sheet.

---

## Technology Stack

- **Language:** Python 3
- **Dependency:** `pypdf` (PDF read/write/merge)
- **Dev dependency:** `reportlab` (only for generating test PDFs)

---

## Build and Test Commands

```bash
# Use the venv Python directly (avoids system PATH issues)
venv/bin/python impose.py input.pdf output.pdf

# Generate a numbered test PDF (e.g. 8 pages)
venv/bin/python make_test.py test.pdf 8
venv/bin/python impose.py test.pdf out.pdf

# Verify output page ordering
venv/bin/python -c "
from pypdf import PdfReader
r = PdfReader('out.pdf')
for i, p in enumerate(r.pages):
    print(f'Page {i+1}: {p.extract_text()!r}')
"
```

---

## Code Style Guidelines

- Follow the `karpathy-guidelines` skill installed in this project.
- Prefer simplicity: no classes or abstractions unless multiple entry points are needed.
- Keep the script runnable as a standalone CLI tool.

---

## Directory Structure

```
.
├── .agents/
│   └── skills/
│       └── karpathy-guidelines/
│           └── SKILL.md
├── .git/
├── venv/                  # Python virtual environment
├── AGENTS.md              # This file
├── impose.py              # Main imposition script
├── make_test.py           # Test PDF generator
└── skills-lock.json
```

---

## Notes for Future Agents

1. **Do not delete `.agents/` or `skills-lock.json`.**
2. If adding new dependencies, update this file and consider pinning versions.
3. The output page size is derived from the first input page: `width × 2` by `height`. All input pages are assumed to have the same dimensions.
4. Blank-page padding happens automatically when the input page count is not a multiple of 4.
