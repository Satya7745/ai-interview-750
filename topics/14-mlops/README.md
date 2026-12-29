[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# MLOps and cloud platforms

**44 questions** · Q627–Q670 · 3 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q627–Q640 | [Reproducible training and model releases](01-releases/) | [SKILL.md](01-releases/SKILL.md) |
| Q641–Q652 | [Features, monitoring and drift](02-monitoring/) | [SKILL.md](02-monitoring/SKILL.md) |
| Q653–Q670 | [Azure, AWS, Google Cloud and Databricks](03-cloud/) | [SKILL.md](03-cloud/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Reproducible training and model releases</summary>

**Key idea**  Link data, code, dependencies, model and configuration in one release record. Define rollback evidence.

**Worked example**  A model changes predictions after a library upgrade even though its weights are unchanged. A pinned environment makes the difference testable.

**Transfer exercise**  Compare a shadow deployment with a canary and name a failure only live responses can reveal.

[Try Q627–Q640](01-releases/)

</details>

<details>
<summary>Features, monitoring and drift</summary>

**Key idea**  Track input changes separately from changes in the relationship between inputs and labels.

**Worked example**  A holiday changes traffic mix. A new refund rule can also change labels for identical transactions. Only one is directly visible from inputs alone.

**Transfer exercise**  Plan one same-day check and one delayed check after labels arrive.

[Try Q641–Q652](02-monitoring/)

</details>

<details>
<summary>Azure, AWS, Google Cloud and Databricks</summary>

**Key idea**  Translate provider choices into constraints on identity, data location, latency and operating effort.

**Worked example**  A search service works locally under a developer account and fails after deployment under a workload identity. Check which principal reached the service.

**Transfer exercise**  Draw the permissions required for reading an index and calling a model without embedding keys.

[Try Q653–Q670](03-cloud/)

</details>
