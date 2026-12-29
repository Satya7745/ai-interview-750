[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Reinforcement learning

**23 questions** · Q341–Q363 · 2 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q341–Q350 | [States, actions, rewards and exploration](01-rl-basics/) | [SKILL.md](01-rl-basics/SKILL.md) |
| Q351–Q363 | [Policy optimization for language models and agents](02-policy-learning/) | [SKILL.md](02-policy-learning/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>States, actions, rewards and exploration</summary>

**Key idea**  A policy chooses actions. A value estimates future return under a policy. A discount downweights delayed rewards.

**Worked example**  With immediate reward 2, next reward 10 and discount 0.5, the two-step return is 7.

**Transfer exercise**  Compare that trajectory with an immediate terminal reward of 6 as the discount changes.

[Try Q341–Q350](01-rl-basics/)

</details>

<details>
<summary>Policy optimization for language models and agents</summary>

**Key idea**  Compare policies by task outcomes as well as reward. Inspect what the advantage estimate uses as a baseline.

**Worked example**  If four responses earn identical rewards, a group-relative comparison has no within-group preference signal.

**Transfer exercise**  Design a batch that exposes a reward shortcut and a separate test for actual task success.

[Try Q351–Q363](02-policy-learning/)

</details>
