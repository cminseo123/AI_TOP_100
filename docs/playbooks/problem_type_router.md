# Problem Type Router

This document groups AI_TOP_100 style problems into common types and summarizes a default handling pipeline for each type.

## 1. Image OCR / Visual Reasoning

Target inputs:
- posters
- scans
- menus
- puzzles
- tables
- screenshots

Default pipeline:
1. Inspect the original files in `raw/`.
2. Create an inventory in `work/`.
3. Extract text with OCR or manual reading.
4. Normalize the extracted results.
5. Select only the values required by the problem.
6. Convert them into the submission format.
7. Run validation checks.

## 2. Code in Images / Custom Rule Interpretation

Target inputs:
- code screenshots
- obfuscated code images
- pseudocode
- custom language rules

Default pipeline:
1. Extract code or rules from the image.
2. Manually verify ambiguous tokens.
3. Save a transcription in `work/`.
4. Test with a small input.
5. Run with the problem input conditions.
6. Validate the output format.

## 3. Document / PDF Search

Target inputs:
- PDF body text
- hidden text layers
- tables
- multi-page documents

Default pipeline:
1. Build a page or section index.
2. Use both text extraction and rendered page inspection.
3. Check for hidden layers, low-contrast text, and image-only pages.
4. Record the evidence location for each question.
5. Structure only the required answers.
6. Validate the submission format.

## 4. Video / Multimedia Analysis

Target inputs:
- video files
- audio files
- subtitles
- time-based question answering

Default pipeline:
1. Separate the media list from the question list.
2. Create subtitle, timestamp, and key-scene notes.
3. Record evidence ranges for each question.
4. Separate numeric, named-entity, and multiple-choice answers.
5. Cross-check answers before finalizing.

## 5. Rule-Based Document Judgment

Target inputs:
- review cases
- approval or denial tasks
- checklists
- rule-based JSON outputs

Default pipeline:
1. Split the rule document into clauses.
2. Extract case facts.
3. Build a clause mapping table.
4. Decide approval or denial and record the reason clause.
5. Convert the result into the required JSON schema.
6. Validate required fields.

## 6. Large Structured Data Analysis

Target inputs:
- logs
- events
- menu data
- battle data
- statistical datasets

Default pipeline:
1. Inspect the schema.
2. Normalize fields and search for exceptions.
3. Implement aggregation logic for the problem.
4. Verify with small samples.
5. Generate the final result.
6. Validate the format.

## 7. Simulation / Search / Optimization

Target inputs:
- parking problems
- pathfinding
- state transitions
- minimum-move tasks

Default pipeline:
1. Define states and constraints.
2. Implement an input parser.
3. Secure a simulator or validator if available.
4. Implement the search strategy.
5. Save reproducible logs.
6. Validate feasibility and minimality.

## 8. Composite Work Document Writing

Target inputs:
- handoff documents
- planning documents
- reports
- multi-source business tasks

Default pipeline:
1. Confirm the required output structure.
2. Extract facts by source.
3. Separate dates, numbers, owners, and TODO items.
4. Remove unsupported statements.
5. Write into the required template.
6. Check format and missing sections.
