[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Data science

**104 questions** · Q086–Q189 · 7 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q086–Q103 | [Data exploration, cleaning and feature engineering](01-data-quality/) | [SKILL.md](01-data-quality/SKILL.md) |
| Q104–Q116 | [Probability and statistics](02-probability/) | [SKILL.md](02-probability/SKILL.md) |
| Q117–Q132 | [Probability puzzles and statistical inference](03-inference/) | [SKILL.md](03-inference/SKILL.md) |
| Q133–Q149 | [Experiments and causal inference](04-experiments/) | [SKILL.md](04-experiments/SKILL.md) |
| Q150–Q159 | [Product analytics and business cases](05-product/) | [SKILL.md](05-product/SKILL.md) |
| Q160–Q171 | [Time series, demand forecasting and anomaly detection](06-forecasting/) | [SKILL.md](06-forecasting/SKILL.md) |
| Q172–Q189 | [Recommendation systems and ranking](07-ranking/) | [SKILL.md](07-ranking/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Data exploration, cleaning and feature engineering</summary>

**Key idea**  Trace each feature back to the moment it became available. Separate missingness, error and genuine extremes.

**Worked example**  A refund timestamp recorded after cancellation predicts churn perfectly in a historical table. It is unavailable at prediction time.

**Transfer exercise**  Sketch a safe snapshot for predicting churn on Monday and give one rule for late records.

[Try Q086–Q103](01-data-quality/)

</details>

<details>
<summary>Probability and statistics</summary>

**Key idea**  Conditioning changes the denominator. Work with counts before you reach for a formula.

**Worked example**  In 1,000 cases, 10 are positive. If 9 positives and 90 negatives trigger an alert, only 9 of 99 alerts are correct.

**Transfer exercise**  Double the prevalence and hold the detector’s rates fixed. Predict what happens to alert precision.

[Try Q104–Q116](02-probability/)

</details>

<details>
<summary>Probability puzzles and statistical inference</summary>

**Key idea**  Name the sample space or null model before doing arithmetic. A p-value describes data under that model.

**Worked example**  In a fair two-toss experiment, three outcomes contain a head. Only one contains two heads.

**Transfer exercise**  Compare being told that at least one toss was heads with being told that the first was heads.

[Try Q117–Q132](03-inference/)

</details>

<details>
<summary>Experiments and causal inference</summary>

**Key idea**  Randomize at a unit that limits spillover. Select one success metric and a guardrail before launch.

**Worked example**  A new route affects nearby drivers. Randomizing drivers individually may change the controls’ wait times too.

**Transfer exercise**  Design a city-by-time experiment with a washout period and a rider safety metric.

[Try Q133–Q149](04-experiments/)

</details>

<details>
<summary>Product analytics and business cases</summary>

**Key idea**  Define a numerator, denominator and observation window. Check what a product change does to each.

**Worked example**  Group calls replace several two-person calls. Calls per user fall even while unique people reached and talk time rise.

**Transfer exercise**  Propose a metric for connection quality and one that exposes a bad experience hidden by the average.

[Try Q150–Q159](05-product/)

</details>

<details>
<summary>Time series, demand forecasting and anomaly detection</summary>

**Key idea**  A backtest should replay what you knew at each forecast date. Compare with a seasonal baseline.

**Worked example**  For a Monday forecast, compare with last Monday. A rolling mean that includes today’s final sales leaks the outcome.

**Transfer exercise**  Lay out three rolling forecast dates and explain how to score a store that often sells zero units.

[Try Q160–Q171](06-forecasting/)

</details>

<details>
<summary>Recommendation systems and ranking</summary>

**Key idea**  Candidate retrieval sets the ceiling. Ranking orders the items that survived retrieval.

**Worked example**  Of ten relevant items, retrieval finds six. Even a perfect reranker cannot put more than six of those ten in the final list.

**Transfer exercise**  Separate a retrieval failure from a ranking failure on a ten-item catalogue.

[Try Q172–Q189](07-ranking/)

</details>
