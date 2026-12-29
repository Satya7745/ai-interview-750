[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Retrieval-augmented generation

**50 questions** · Q364–Q413 · 3 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q364–Q378 | [Document ingestion and indexing](01-ingestion/) | [SKILL.md](01-ingestion/SKILL.md) |
| Q379–Q400 | [Vector search, ranking and query planning](02-retrieval/) | [SKILL.md](02-retrieval/SKILL.md) |
| Q401–Q413 | [Retrieval failures and answer quality](03-rag-eval/) | [SKILL.md](03-rag-eval/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Document ingestion and indexing</summary>

**Key idea**  Keep the information needed to interpret a passage with the passage itself. Track its version and origin.

**Worked example**  A table row containing 42 is ambiguous until the column heading, unit and reporting period travel with it.

**Transfer exercise**  Split a two-page table into retrievable records and show how an updated page replaces old records.

[Try Q364–Q378](01-ingestion/)

</details>

<details>
<summary>Vector search, ranking and query planning</summary>

**Key idea**  Measure the candidates before measuring the reranker. Search methods fail in different ways.

**Worked example**  Dense search finds useful descriptions, while a literal search can recover an exact part number. A reranker can only reorder its inputs.

**Transfer exercise**  Draw two top-three result lists with one overlap and combine them using reciprocal rank fusion.

[Try Q379–Q400](02-retrieval/)

</details>

<details>
<summary>Retrieval failures and answer quality</summary>

**Key idea**  Trace a claim from source to index, retrieved set, final context and generated answer. Find the first broken link.

**Worked example**  The correct paragraph appears in the top twenty but disappears when the prompt is trimmed to five. Generation never receives the evidence.

**Transfer exercise**  Compare supplying a known-good passage with increasing the retrieval limit. Explain what each test isolates.

[Try Q401–Q413](03-rag-eval/)

</details>
