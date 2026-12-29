[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# SQL and data engineering

**67 questions** · Q560–Q626 · 5 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q560–Q573 | [SQL queries and analytics](01-queries/) | [SKILL.md](01-queries/SKILL.md) |
| Q574–Q587 | [Window functions and business metrics](02-windows/) | [SKILL.md](02-windows/SKILL.md) |
| Q588–Q604 | [Data models and pipelines](03-pipelines/) | [SKILL.md](03-pipelines/SKILL.md) |
| Q605–Q616 | [Spark and Databricks](04-spark/) | [SKILL.md](04-spark/SKILL.md) |
| Q617–Q626 | [Streaming and event processing](05-streaming/) | [SKILL.md](05-streaming/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>SQL queries and analytics</summary>

**Key idea**  State what one output row represents. Check NULLs, duplicate keys and unmatched rows with a tiny table.

**Worked example**  A left join keeps a department with no staff. Counting the matched staff ID gives zero while counting rows gives one.

**Transfer exercise**  Predict the result of moving a staff filter from the join condition into WHERE.

[Try Q560–Q573](01-queries/)

</details>

<details>
<summary>Window functions and business metrics</summary>

**Key idea**  A window preserves rows. Its partition, ordering and frame determine which rows contribute.

**Worked example**  Scores 9, 9 and 7 get ranks 1, 1, 3 but dense ranks 1, 1, 2. Decide whether the problem wants rows or distinct scores.

**Transfer exercise**  Write a query for the second distinct salary and test it on a department with one salary.

[Try Q574–Q587](02-windows/)

</details>

<details>
<summary>Data models and pipelines</summary>

**Key idea**  Choose a stable grain, a key and an update rule. Replaying the same input should have a predictable result.

**Worked example**  Appending a retried daily batch duplicates revenue. A merge on a stable event key can make the repeat harmless.

**Transfer exercise**  Handle a corrected order amount and a deleted order without losing the historical audit trail.

[Try Q588–Q604](03-pipelines/)

</details>

<details>
<summary>Spark and Databricks</summary>

**Key idea**  Look for the operation that moves records between workers. Compare task sizes before adding hardware.

**Worked example**  One key owns half the data. A hash partition on that key sends half the workload to one partition.

**Transfer exercise**  Sketch a two-stage aggregation for the hot key and explain how to preserve the total.

[Try Q605–Q616](04-spark/)

</details>

<details>
<summary>Streaming and event processing</summary>

**Key idea**  Distinguish when something happened from when the system saw it. Decide when late data stops changing results.

**Worked example**  An event generated at 10:59 arrives at 11:03. Its event-time window is the earlier hour even if processing happens later.

**Transfer exercise**  Choose a lateness policy for a live dashboard and a separate policy for billing.

[Try Q617–Q626](05-streaming/)

</details>
