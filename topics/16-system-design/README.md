[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# AI system design

**19 questions** · Q708–Q726 · 2 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q708–Q720 | [Applied AI systems](01-systems/) | [SKILL.md](01-systems/SKILL.md) |
| Q721–Q726 | [Chat services and shared infrastructure](02-infrastructure/) | [SKILL.md](02-infrastructure/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Applied AI systems</summary>

**Key idea**  Begin with the user decision, constraints and failure cost. Draw both the data path and the fallback.

**Worked example**  A fraud scorer that times out during checkout needs an explicit fallback. The right action depends on amount, risk and the cost of delay.

**Transfer exercise**  Design a degraded mode and give a metric that exposes the harm caused by that fallback.

[Try Q708–Q720](01-systems/)

</details>

<details>
<summary>Chat services and shared infrastructure</summary>

**Key idea**  Define ownership and ordering of state before splitting work across services. Budget for noisy neighbours.

**Worked example**  A slow client reconnects midway through a streamed answer. Sequence numbers let it ask for only the missing events.

**Transfer exercise**  Design a replay window and an overload policy that protects smaller tenants.

[Try Q721–Q726](02-infrastructure/)

</details>
