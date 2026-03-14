# AI_TOP_100 Workspace

This repository is a workspace for solving AI_TOP_100 competition problems. Its purpose is to preserve original materials, organize problem analysis, manage intermediate artifacts, and validate final submission formats in a consistent way.

Core rules:
- Do not modify source reference documents in `docs/context/`.
- Store original problem inputs in `raw/pXX/`.
- Store intermediate artifacts only in `work/pXX/`.
- Keep notes, solution code, and final answers in `problems/pXX/`.
- Do not guess answers. Prefer evidence-based analysis.

Folder roles:
- `docs/context/`: source reference documents such as competition rules and published problem information
- `docs/playbooks/`: summarized operating guides, routing rules, and templates
- `common/scripts/`: shared utilities such as output validation
- `common/prompts/`: prompt drafts for setup, routing, and final checks
- `raw/pXX/`: original input files for each problem, read-only in practice
- `work/pXX/`: intermediate artifacts such as OCR output, extracted text, logs, and temporary JSON files
- `problems/pXX/`: notes, solution code, and final answer files for each problem

Recommended workflow:
1. Put original problem inputs in `raw/pXX/`.
2. Classify the problem type and choose the matching template from `docs/playbooks/problem_templates.md`.
3. Record interpretation notes and evidence in `problems/pXX/notes.md`.
4. Use `problems/pXX/solve.py` for analysis and write intermediate artifacts to `work/pXX/`.
5. Before submission, validate the output format with `common/scripts/validate_output.py`.
