# Marking Workflow Reference

Use this reference when grading student submissions for a course assignment.

## Evidence Hierarchy

1. User's explicit instructions for the current marking task.
2. Assignment-specific marking criteria, rubric, prompt, brief, or assessment instructions.
3. Course outline general grading criteria.
4. Course grade sheet for student identity, grade ranges, weighting, and distribution.
5. Submitted files and accessible supporting materials.

If the sources conflict, prefer the more specific source and note the conflict in the overall report.

## File Discovery

Search the current teaching workspace and relevant course folder before asking the user for paths. Common locations include course-code folders, `Grade`, `W26GradeSheet`, course-outline folders, assignment subfolders, and extracted archive folders.

Look for:

- Course outlines: filenames containing `outline`, course code, semester, or assessment.
- Grade sheets: `.xlsx`, `.xls`, `.csv`, or `.tsv` files containing the course code, grade, marks, students, or assignment name.
- Assignment criteria: files or folders containing the assignment name, assessment number, rubric, criteria, marking scheme, prompt, brief, instructions, or requirements.
- Submissions: student folders, archive contents, LMS exports, code repositories, notebooks, documents, slides, PDFs, spreadsheets, media files, or mixed bundles.

When a file is cloud-placeholder-only, locked, corrupted, password-protected, unreadable, or in an unsupported format, record it in `Remarks` and in the report.

## Before Marking

1. Confirm the course and assignment from folder names, file names, grade sheets, or the user's prompt.
2. Extract or open archives only when needed to inspect submissions.
3. Read the grade sheet and identify the authoritative student list.
4. Find assignment-specific criteria. If missing, record that fallback was needed.
5. Determine how the assignment maps to a 100-point score. If the source scale differs, convert proportionally and explain the conversion in the report.
6. Determine any expected grade ranges or distribution from the grade sheet. Use the distribution as calibration, not as a reason to ignore evidence.

## Grading Procedure

For each student:

1. Match the submission to the student using the grade sheet name, ID, folder name, file name, or metadata.
2. Inspect all accessible required submission components.
3. Apply the assignment-specific criteria, or course criteria if assignment criteria are unavailable.
4. Assign a mark out of 100.
5. Write a short comment that names the strongest evidence and the main limitation.
6. Add remarks for missing, late, inaccessible, unmatched, duplicate, or ambiguous files.

Do not infer content from a file that cannot be opened. Do not assign credit for inaccessible material unless the criteria or user explicitly allow it.

## Visual Evidence in Office Documents

When `.docx`, `.pptx`, or other Office submissions may contain plots, screenshots, sketches, charts, or diagrams, verify visual evidence before applying any "missing image/plot" penalty.

For `.docx` files specifically:

1. Extract readable text, but never treat text extraction as complete evidence for visual content.
2. Render the document pages or inspect the document visually when a visual component is required.
3. Inspect the DOCX ZIP package for embedded media in all plausible locations, including:
   - `word/media/*`
   - root-level `media/*`
   - relationship targets in `word/_rels/document.xml.rels`, including absolute-looking targets such as `/media/image.png`
   - images referenced from headers, footers, drawings, alternate content, or VML/pict elements
4. Do not filter images by extension alone. Files ending in `.tmp`, missing extensions, or unusual names can still contain valid PNG/JPEG data; check file signatures or try opening them with an image library.
5. If the DOCX contains `w:drawing`, `w:pict`, chart, object, or embedded-package markers but no extracted media, inspect the relevant XML before concluding that the visual is absent.
6. Record in `Remarks` how the visual evidence was verified, especially when using nonstandard paths or extensions.

Only mark a plot, screenshot, or diagram as missing after both visual rendering and package/media inspection fail to find it.

## Grade Table Schema

Create a table with exactly these core columns unless the user asks for more:

| Student Name | Student ID | Mark (100/100) | Short Comment | Remarks |
|---|---:|---:|---|---|

Use names and IDs from the course grade sheet. If a submission cannot be matched to the grade sheet, include the best observed identifier and explain the mismatch in `Remarks`.

## Distribution Check

After assigning preliminary marks:

1. Compare the marks with grade ranges or distribution guidance from the grade sheet.
2. Look for inconsistent grading, outliers, or systematic drift.
3. Re-check borderline cases against the criteria.
4. Keep evidence-based marks; do not force a distribution if it contradicts the submitted work.
5. Summarize the distribution check in the report.

## Overall Report

Generate an overall report after grading the assignment. Include:

- Course and assignment identified.
- Files and folders consulted.
- Criteria used, including whether assignment-specific criteria were found.
- Grade sheet used for student information and distribution.
- Marking scale and any conversion to 100.
- Summary statistics: count marked, missing/unmatched submissions, inaccessible submissions, mean, median, min, max, and broad distribution if feasible.
- Notes on calibration, borderline cases, and recurring strengths or weaknesses.
- List of inaccessible or problematic files.
- Any assumptions or unresolved questions.

Keep the report concise but auditable. The user should be able to understand what was marked, what could not be marked, and how the marks were calibrated.

## Preferred Report Format

When creating a Markdown marking report, use this structure unless the user asks for a different format:

```markdown
# <Course> <Assignment> Marking Report

## Course and assignment
<Course code, course title, section/term if known, and assignment name.>

## Criteria used
<Specific rubric, assignment brief, PDF pages/slides, or fallback criteria. Include the weighting or scale used.>

## Grade sheet used
<Grade sheet filename and how it was used, such as student identity and recommended distribution.>

## Submission folder
<Submission folder path.>

## Marked count
<Number of students/submissions marked.>

## Missing/unmatched submissions
<List or concise summary. Say "None" if none.>

## Inaccessible/problematic files
<Unreadable, unsupported, corrupted, password-protected, cloud-placeholder-only, or otherwise problematic files. Also state if code execution was not possible and grading relied on static inspection.>

## Summary statistics
Mean <x>; median <x>; min <x>; max <x>.

## Distribution check
<Broad grade bands, percentages, and comparison with any recommended range. State clearly that distribution is calibration, not a forced curve.>

## Recurring strengths
<Common strengths observed across submissions.>

## Recurring weaknesses
<Common issues, omissions, or misunderstandings observed across submissions.>

## Assumptions
<Any weighting assumptions, rubric gaps, conversion decisions, or unresolved uncertainties.>

## Grade Table

| Student Name | Student ID | Mark (100/100) | Short Comment | Remarks |
|---|---:|---:|---|---|
| <Name> | <ID> | <Mark> | <Short evidence-based comment> | <Access, missing-work, calibration, or caveat remarks> |
```

For spreadsheet outputs, include the same grade table columns and, when feasible, a separate `Report` sheet using the same report sections as `Item` and `Detail` rows.
