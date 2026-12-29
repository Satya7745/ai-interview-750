[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Agentic AI

**45 questions** · Q414–Q458 · 5 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q414–Q422 | [Agent design, tool use and orchestration](01-agent-loop/) | [SKILL.md](01-agent-loop/SKILL.md) |
| Q423–Q435 | [Function calling and multi-agent systems](02-tools/) | [SKILL.md](02-tools/SKILL.md) |
| Q436–Q448 | [State and memory](03-memory/) | [SKILL.md](03-memory/SKILL.md) |
| Q449–Q453 | [Failure recovery and human oversight](04-recovery/) | [SKILL.md](04-recovery/SKILL.md) |
| Q454–Q458 | [Model Context Protocol and agent communication](05-mcp/) | [SKILL.md](05-mcp/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Agent design, tool use and orchestration</summary>

**Key idea**  Separate choosing an action from executing it. Define an observable stop condition and a budget.

**Worked example**  A support agent repeatedly searches for the same missing order. A repeated-call check can stop it and ask for the correct identifier.

**Transfer exercise**  Draw the state transitions for success, missing input and cancellation.

[Try Q414–Q422](01-agent-loop/)

</details>

<details>
<summary>Function calling and multi-agent systems</summary>

**Key idea**  A valid tool call can still be the wrong action. Check intent, permission, arguments and outcome separately.

**Worked example**  Looking up a booking and cancelling it can both accept the same booking ID. A schema cannot decide whether cancellation was requested.

**Transfer exercise**  Give a tool contract for a read-only lookup and a different approval rule for a cancellation.

[Try Q423–Q435](02-tools/)

</details>

<details>
<summary>State and memory</summary>

**Key idea**  Working state serves this run. Long-term memory needs ownership, freshness and a correction path.

**Worked example**  A saved preference says morning meetings. The current request explicitly asks for an evening slot. Honour the current instruction for this booking.

**Transfer exercise**  Design a test for stale preferences and another for accidentally mixing two users’ memories.

[Try Q436–Q448](03-memory/)

</details>

<details>
<summary>Failure recovery and human oversight</summary>

**Key idea**  A timed-out side effect has an unknown outcome. Reconcile it before retrying.

**Worked example**  A ticket may already exist when its creation response is lost. A stable request key and a status check can avoid a duplicate.

**Transfer exercise**  Draw the retry path for a tool with no status endpoint and specify when to ask a human.

[Try Q449–Q453](04-recovery/)

</details>

<details>
<summary>Model Context Protocol and agent communication</summary>

**Key idea**  Distinguish the host’s policy, the client’s protocol connection and the server’s capabilities.

**Worked example**  An editor can connect to one server for documents and another for tickets. Discovering a write tool does not authorize a write.

**Transfer exercise**  Trace one read from discovery to result and point out where access should be checked.

[Try Q454–Q458](05-mcp/)

</details>
