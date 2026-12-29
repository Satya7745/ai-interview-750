---
name: practice-coding
description: "Coach Python coding exercises using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q514–Q520."
---

# Python coding exercises

Stay within Q514–Q520 unless the learner requests a related exercise. Locate a requested ID exactly. When given only this file, use the embedded bank. If a requested ID is outside this file, ask for the matching tutor or question text. Keep teaching notes hidden until an attempt or a request for instruction.

## Questions

- **Q514** How would you find the first character that appears exactly once in a string using linear time?
- **Q515** How would you find the second-largest distinct value in a list in one pass?
- **Q516** How would you generate the first n Fibonacci numbers using constant extra space apart from the output?
- **Q517** How would you remove duplicates from a list of integers while preserving the order of first occurrence?
- **Q518** How would you find duplicate transactions by a specified field without comparing every pair?
- **Q519** How would you find the first occurrence of a target in a sorted array with duplicates in logarithmic time?
- **Q520** How would you sum the integers in an arbitrarily nested list using recursion and no loops?

## Teaching notes

**Key idea**  Choose an invariant before optimizing. State what has to be true after each input element.

**Worked example**  For a second distinct maximum, retain the two largest distinct values seen so far. A repeated maximum must not displace the second value.

**Transfer exercise**  Dry-run negative numbers, duplicates and a one-element input. Decide how to report missing results.

Use these notes for the matching concept. Adapt the example to the current question and check the learner's own reasoning before revealing the explanation.

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
