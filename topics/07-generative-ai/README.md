[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Generative AI and large language models

**40 questions** · Q301–Q340 · 4 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q301–Q312 | [Pretraining and token generation](01-pretraining/) | [SKILL.md](01-pretraining/SKILL.md) |
| Q313–Q321 | [Prompt design and model behaviour](02-prompting/) | [SKILL.md](02-prompting/SKILL.md) |
| Q322–Q331 | [Fine-tuning and synthetic data](03-fine-tuning/) | [SKILL.md](03-fine-tuning/SKILL.md) |
| Q332–Q340 | [Post-training and preference learning](04-preferences/) | [SKILL.md](04-preferences/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Pretraining and token generation</summary>

**Key idea**  Next-token learning shifts labels by one position. Sampling controls how a trained distribution becomes output.

**Worked example**  A sequence A B C D yields input A B C and targets B C D. Each prediction must respect the causal mask.

**Transfer exercise**  Design a tiny test that would fail if the model saw a future token.

[Try Q301–Q312](01-pretraining/)

</details>

<details>
<summary>Prompt design and model behaviour</summary>

**Key idea**  Make the task and output contract measurable. Keep examples separate from the held-out checks.

**Worked example**  An intent classifier always emits valid JSON but routes refunds to sales. Format validation passes while task accuracy fails.

**Transfer exercise**  Write a minimal format check and a semantic test for an ambiguous request.

[Try Q313–Q321](02-prompting/)

</details>

<details>
<summary>Fine-tuning and synthetic data</summary>

**Key idea**  Tune for repeatable behaviour. Evaluate against a frozen baseline on examples the model did not train on.

**Worked example**  A support model trained on one customer’s phrasing can look strong if paraphrased copies occur in the test set.

**Transfer exercise**  Split by customer and intent, then define one test for losing a previously useful ability.

[Try Q322–Q331](03-fine-tuning/)

</details>

<details>
<summary>Post-training and preference learning</summary>

**Key idea**  A preference pair compares two responses to the same prompt. Incidental patterns can become shortcuts.

**Worked example**  If preferred answers are always longer, a reward model may learn to reward length even when accuracy is unchanged.

**Transfer exercise**  Build a length-matched pair and a counterexample where the shorter answer should win.

[Try Q332–Q340](04-preferences/)

</details>
