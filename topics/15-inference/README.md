[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Model inference and AI infrastructure

**37 questions** · Q671–Q707 · 3 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q671–Q686 | [GPU memory, quantization and distributed training](01-gpu/) | [SKILL.md](01-gpu/SKILL.md) |
| Q687–Q697 | [LLM serving, latency and throughput](02-serving/) | [SKILL.md](02-serving/SKILL.md) |
| Q698–Q707 | [Serving capacity and performance tests](03-capacity/) | [SKILL.md](03-capacity/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>GPU memory, quantization and distributed training</summary>

**Key idea**  Budget weights, activations, gradients, optimizer state and overhead separately. Report bytes and units.

**Worked example**  One billion dense FP16 weights take two billion bytes before any runtime state. INT8 halves the raw weight storage, excluding scales.

**Transfer exercise**  Estimate inference memory for a larger model and identify which costs still grow with sequence length.

[Try Q671–Q686](01-gpu/)

</details>

<details>
<summary>LLM serving, latency and throughput</summary>

**Key idea**  Prompt processing and token generation have different bottlenecks. Separate first-token latency from time per output token.

**Worked example**  Sharing a long identical prefix can save repeated prompt computation. It does little for two requests with unrelated prefixes.

**Transfer exercise**  Compare two traffic mixes and predict which benefits more from prefix caching.

[Try Q687–Q697](02-serving/)

</details>

<details>
<summary>Serving capacity and performance tests</summary>

**Key idea**  Throughput counts completed work per unit time. Percentiles describe the distribution of delays.

**Worked example**  A full batch of 8 completed every 50 ms gives an idealized 160 requests per second before overhead. A user may still wait in a queue.

**Transfer exercise**  Choose a load test that exposes high tail latency while average throughput stays healthy.

[Try Q698–Q707](03-capacity/)

</details>
