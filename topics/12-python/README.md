[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Python and software engineering

**71 questions** · Q489–Q559 · 6 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q489–Q503 | [Python fundamentals](01-python/) | [SKILL.md](01-python/SKILL.md) |
| Q504–Q513 | [NumPy, pandas and data manipulation](02-dataframes/) | [SKILL.md](02-dataframes/SKILL.md) |
| Q514–Q520 | [Python coding exercises](03-coding/) | [SKILL.md](03-coding/SKILL.md) |
| Q521–Q534 | [Strings, arrays and linked lists](04-arrays/) | [SKILL.md](04-arrays/SKILL.md) |
| Q535–Q545 | [Graphs, scheduling and dynamic programming](05-graphs/) | [SKILL.md](05-graphs/SKILL.md) |
| Q546–Q559 | [APIs and backend services](06-apis/) | [SKILL.md](06-apis/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Python fundamentals</summary>

**Key idea**  Python names refer to objects. Mutating an object and assigning a new object to a name have different effects.

**Worked example**  Two names refer to the same list. Appending through either name changes the shared list. Reassigning one name leaves the other binding intact.

**Transfer exercise**  Predict the result when a shallow copy contains a list that is later mutated.

[Try Q489–Q503](01-python/)

</details>

<details>
<summary>NumPy, pandas and data manipulation</summary>

**Key idea**  Check array shapes and table grain before transforming data. Predict the row count before joining.

**Worked example**  Two rows on the left match three on the right for the same key. An inner join returns six rows for that key.

**Transfer exercise**  Show how to enforce a many-to-one join and report unexpected duplicate keys.

[Try Q504–Q513](02-dataframes/)

</details>

<details>
<summary>Python coding exercises</summary>

**Key idea**  Choose an invariant before optimizing. State what has to be true after each input element.

**Worked example**  For a second distinct maximum, retain the two largest distinct values seen so far. A repeated maximum must not displace the second value.

**Transfer exercise**  Dry-run negative numbers, duplicates and a one-element input. Decide how to report missing results.

[Try Q514–Q520](03-coding/)

</details>

<details>
<summary>Strings, arrays and linked lists</summary>

**Key idea**  Make the cost of each pointer move explicit. State which portion of the input has already been solved.

**Worked example**  For a sorted list with negatives, the largest square comes from one end. Fill the output backwards and move only the chosen end.

**Transfer exercise**  Trace the pointer moves on −5, −2, 0, 3 and justify linear time.

[Try Q521–Q534](04-arrays/)

</details>

<details>
<summary>Graphs, scheduling and dynamic programming</summary>

**Key idea**  Define the state and allowed transitions. Look for cycles before relying on an ordering.

**Worked example**  A task depends on B, and B depends on A. No task in that pair can be the first one scheduled.

**Transfer exercise**  Use a three-task dependency graph to contrast topological order with shortest path.

[Try Q535–Q545](05-graphs/)

</details>

<details>
<summary>APIs and backend services</summary>

**Key idea**  Define the caller’s deadline and the operation’s side effects before selecting retries.

**Worked example**  Three attempts of 500 ms each cannot fit inside a one-second user deadline even before backoff.

**Transfer exercise**  Design a response for a job that outlives the request and describe how the caller checks progress.

[Try Q546–Q559](06-apis/)

</details>
