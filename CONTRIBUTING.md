[Home](README.md) · [Research](RESEARCH.md)

# Improve a question

A good correction helps another learner say something more precise. Use [an issue](https://github.com/Satya7745/ai-interview-750/issues/new/choose) or a small pull request.

- **Wording or accuracy** — Give the question ID, your proposed wording and one example showing why the change matters.
- **New interview report** — Share a public link, role, approximate interview month if known, and the concept in your own words. Keep personal details, confidential materials and restricted assessments out of submissions.
- **Teaching improvement** — Include a small counterexample, a common mix-up and a way to score a response fairly.

## Before opening a pull request

1. Search for the concept and check whether an existing question already tests it. Preserve published IDs and keep the original 2026 edition stable. Suggest additions separately for a future edition.
2. Keep questions in their topic README. Put coaching in the matching topic and category SKILL.md files. Check role tracks and the offline deck for copies of the same ID. Flag any download that also needs updating.
3. Run `python3 check.py` from the repository root with Python 3.9 or later. The checker verifies the published edition against the Word document, its topic pages, embedded banks, track IDs, deck data and local links.
4. Copy the changed tutor into a fresh chat and request a mock. The first turn should ask one question without revealing the answer. Test an incorrect response in Learn mode as well.

To report a private detail that should be removed, identify the file and question ID without repeating that detail in a public issue.
