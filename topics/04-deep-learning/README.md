[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Deep learning

**35 questions** · Q200–Q234 · 3 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q200–Q207 | [Neural networks and optimization](01-optimization/) | [SKILL.md](01-optimization/SKILL.md) |
| Q208–Q222 | [Training stability and normalization](02-training-stability/) | [SKILL.md](02-training-stability/SKILL.md) |
| Q223–Q234 | [Generative models and image synthesis](03-generative-models/) | [SKILL.md](03-generative-models/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Neural networks and optimization</summary>

**Key idea**  Backpropagation computes sensitivities. The optimizer decides how to turn them into steps.

**Worked example**  For loss (w − 3)² at w = 1, the gradient is −4. One gradient descent step of size 0.1 gives 1.4.

**Transfer exercise**  Repeat from the same weight with a step of 1.2 and compare losses.

[Try Q200–Q207](01-optimization/)

</details>

<details>
<summary>Training stability and normalization</summary>

**Key idea**  Track activation scales, gradient norms and parameter changes separately. A flat loss alone cannot identify a bug.

**Worked example**  A gradient can be nonzero while a weight stays fixed because the optimizer was built before the layer was added.

**Transfer exercise**  Propose a one-batch overfit test and list the tensors you would inspect first.

[Try Q208–Q222](02-training-stability/)

</details>

<details>
<summary>Generative models and image synthesis</summary>

**Key idea**  Compare how a model learns a distribution and how it samples. Separate diversity from fidelity.

**Worked example**  A generator can produce beautiful copies of a single face and still fail to represent the training population.

**Transfer exercise**  Design two checks that separate repeated samples from low-quality samples.

[Try Q223–Q234](03-generative-models/)

</details>
