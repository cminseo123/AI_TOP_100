# Problem Templates

These are base templates for common problem types. They are working templates, not answer content.

## 1. Image OCR / Table Reading

```text
[Problem Goal]
- What must be extracted:
- Final submission format:

[Input Materials]
- Source file:
- Page or region:

[Work Steps]
1. OCR or manual reading
2. Normalize numbers and named entities
3. Compare against options and constraints
4. Finalize the submission value

[Validation]
- Recheck typos
- Confirm units, commas, and letter case
```

## 2. Code Image / Custom Rules

```text
[Problem Goal]
- Interpretation target:
- Required output:

[Transcription]
- Where the source code or rules are stored:
- Ambiguous tokens:

[Execution Plan]
1. Write a transcription
2. Test with a minimal input
3. Build a rule table
4. Run with the real input

[Validation]
- Confirm stdin and stdout format
- Confirm case and whitespace limits
```

## 3. PDF / Document Search

```text
[Problem Goal]
- Text or sentence to find:
- Required page order or answer format:

[Document Structure]
- Total page count:
- Suspicious pages:

[Search Steps]
1. Extract text
2. Inspect rendered pages
3. Check for hidden text
4. Record evidence pages

[Validation]
- Check exact match requirements
- Check whitespace and punctuation rules
```

## 4. Rule-Based Judgment JSON

```text
[Problem Goal]
- Judgment unit:
- Output schema:

[Rule Summary]
- Clause numbers:
- Judgment criteria:

[Case Handling]
1. Extract facts
2. Map facts to clauses
3. Decide approve or deny
4. Fill the reason field

[Validation]
- Confirm that all ids are included
- Confirm that required fields are present
```

## 5. Video / Multimedia Analysis

```text
[Problem Goal]
- Media target to analyze:
- Final submission format:

[Input Materials]
- Source files or links:
- Subtitle or metadata availability:
- Question list:

[Work Steps]
1. Organize the media list
2. Create subtitle, timestamp, and key-scene notes
3. Record evidence ranges for each question
4. Separate numeric, named-entity, and multiple-choice answers
5. Cross-check before finalizing

[Validation]
- Confirm that each answer is tied to an evidence range
- Recheck times, numbers, and named entities
```

## 6. Large Data Analysis

```text
[Problem Goal]
- Aggregation, prediction, or sorting target:
- Submission format:

[Data Understanding]
- File list:
- Key fields:
- Missing values or exceptions:

[Processing Steps]
1. Load a sample
2. Confirm the schema
3. Implement calculation functions
4. Recheck with samples
5. Run on the full input

[Validation]
- Confirm row count and id count
- Confirm sorting, duplicates, and rounding rules
```

## 7. Document Writing Task

```text
[Problem Goal]
- Required document type:
- Sections that must be included:

[Evidence Collection]
- Source files:
- Dates, people, issues:

[Writing Steps]
1. Fix the template structure
2. Fill only with facts
3. Mark unclear items as TODO or hold
4. Clean up the final wording

[Validation]
- Keep the required template structure
- Remove speculative statements
```
