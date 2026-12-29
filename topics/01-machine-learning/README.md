[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Machine learning

**85 questions** · Q001–Q085 · 8 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q001–Q009 | [Learning methods and model selection](01-model-selection/) | [SKILL.md](01-model-selection/SKILL.md) |
| Q010–Q015 | [Model validation and tuning](02-validation/) | [SKILL.md](02-validation/SKILL.md) |
| Q016–Q021 | [Features and model interpretation](03-features/) | [SKILL.md](03-features/SKILL.md) |
| Q022–Q036 | [Linear and logistic regression](04-regression/) | [SKILL.md](04-regression/SKILL.md) |
| Q037–Q050 | [Decision trees and ensembles](05-trees/) | [SKILL.md](05-trees/SKILL.md) |
| Q051–Q059 | [Support vectors, nearest neighbours and Naive Bayes](06-classifiers/) | [SKILL.md](06-classifiers/SKILL.md) |
| Q060–Q069 | [Clustering and dimensionality reduction](07-clustering/) | [SKILL.md](07-clustering/SKILL.md) |
| Q070–Q085 | [Evaluation, class imbalance and model errors](08-metrics/) | [SKILL.md](08-metrics/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Learning methods and model selection</summary>

**Key idea**  Start with the decision. The target, metric and baseline follow from what someone will do with the prediction.

**Worked example**  A shop can predict tomorrow’s sales in rupees or whether stock will run out. The same history supports regression or classification.

**Transfer exercise**  Choose a target for ordering bread, then change the decision to sending a low-stock alert.

[Try Q001–Q009](01-model-selection/)

</details>

<details>
<summary>Model validation and tuning</summary>

**Key idea**  Split data the way the model will meet it. Fit every learned transformation on the training fold.

**Worked example**  If a customer appears in both splits, a model can remember them. Group by customer to measure performance on new customers.

**Transfer exercise**  Draw the split for next month’s purchases by existing customers and explain why it differs.

[Try Q010–Q015](02-validation/)

</details>

<details>
<summary>Features and model interpretation</summary>

**Key idea**  Importance describes what a fitted model uses. Correlated features can hide each other’s contribution.

**Worked example**  Shuffling one copy of a duplicated income column may do little because the other copy still carries the signal.

**Transfer exercise**  Compare shuffling both columns together with retraining after removing both. State what each test measures.

[Try Q016–Q021](03-features/)

</details>

<details>
<summary>Linear and logistic regression</summary>

**Key idea**  Linear regression models a numeric mean. Logistic regression makes the log odds linear in the inputs.

**Worked example**  A logistic coefficient of ln(2) doubles the odds for a one-unit increase, holding other inputs fixed. A probability of 1/3 then becomes 1/2.

**Transfer exercise**  Convert a probability of 0.2 to odds, double them and convert back. Explain the change without jargon.

[Try Q022–Q036](04-regression/)

</details>

<details>
<summary>Decision trees and ensembles</summary>

**Key idea**  A decision tree scores the weighted improvement after a split. Bagging averages varied trees. Boosting builds on earlier errors.

**Worked example**  A node with two positives and two negatives has Gini impurity 0.5. Two pure children reduce it to zero.

**Transfer exercise**  Move one positive into the negative child and recompute the weighted gain.

[Try Q037–Q050](05-trees/)

</details>

<details>
<summary>Support vectors, nearest neighbours and Naive Bayes</summary>

**Key idea**  SVMs use a margin, k-nearest neighbours use local distances and Naive Bayes combines class-conditional evidence.

**Worked example**  In a distance calculation, salary in rupees can overwhelm age in years. Training-set scaling changes who counts as a neighbour.

**Transfer exercise**  Pick a model for sparse word counts and identify one assumption a repeated phrase could violate.

[Try Q051–Q059](06-classifiers/)

</details>

<details>
<summary>Clustering and dimensionality reduction</summary>

**Key idea**  Clusters depend on the distance and shape you assume. PCA keeps directions of high variance.

**Worked example**  Two concentric rings can defeat a nearest-centroid split. A density method can follow each ring if the gap and sampling support it.

**Transfer exercise**  Sketch what happens when the neighbourhood radius is tiny, then when it spans both rings.

[Try Q060–Q069](07-clustering/)

</details>

<details>
<summary>Evaluation, class imbalance and model errors</summary>

**Key idea**  Precision asks how many alerts were right. Recall asks how many real cases were caught.

**Worked example**  Among 20 real cases, a model flags 15 correctly and raises 5 false alarms. Both scores happen to be 75%.

**Transfer exercise**  Add 10 false alarms without changing the true positives. Recompute both scores and defend a threshold.

[Try Q070–Q085](08-metrics/)

</details>
