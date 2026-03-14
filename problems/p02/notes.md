# p02 Notes

## Current Status
- `raw/p02/` input is not present in the repository yet.
- Because of that, a final problem type classification cannot be confirmed from actual evidence.
- No answer guessing is allowed. This file only prepares the next steps for classification and template selection once input arrives.

## Classification References
- Router document: `docs/playbooks/problem_type_router.md`
- Template document: `docs/playbooks/problem_templates.md`

## Input Check
- Source location: `raw/p02/`
- Problem workspace: `problems/p02/`
- Intermediate artifact location: `work/p02/`
- Items to inspect:
  - file count
  - extension distribution
  - single file or multiple files
  - whether the input mixes images, PDFs, media, JSON, or documents
  - whether a template file is included

## Classification Plan
1. Build a file inventory for `raw/p02/`.
2. Narrow down candidate problem types using file extensions and directory structure.
3. Open representative files and confirm whether the task is OCR, PDF search, data analysis, rule-based judgment, document writing, or simulation.
4. Choose one default pipeline from `problem_type_router.md`.
5. Apply the matching template from `problem_templates.md`.

## Current Hold State
- Classification status: `pending_input`
- Selected template: none
- Hold reason: `raw/p02/` is missing

## Fields To Fill After Input Arrives
- Problem type:
- Selected template:
- Key input files:
- Expected output format:
- Validation method:
