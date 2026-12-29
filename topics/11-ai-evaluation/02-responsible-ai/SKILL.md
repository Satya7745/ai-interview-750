---
name: practice-responsible-ai
description: "Coach Security, privacy and responsible AI using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q475–Q488."
---

# Security, privacy and responsible AI

Stay within Q475–Q488 unless the learner requests a related exercise. Locate a requested ID exactly. When given only this file, use the embedded bank. If a requested ID is outside this file, ask for the matching tutor or question text. Keep teaching notes hidden until an attempt or a request for instruction.

## Questions

- **Q475** How would you isolate one customer’s documents, session history and cached responses from another customer’s?
- **Q476** Why might a private RAG application still need document-level authorization?
- **Q477** How would you enforce field-level permissions when two users can open the same record but see different fields?
- **Q478** How would you redact personal information from a document before indexing it while retaining useful context?
- **Q479** How would you keep instructions embedded in a retrieved document from changing an agent’s permissions?
- **Q480** How would you test whether a chatbot resists prompt injection and attempts to override its safety instructions?
- **Q481** How would you stop an agent from performing an action that the requesting user cannot perform directly?
- **Q482** How would you check whether an AI system leaks sensitive information in its responses or logs?
- **Q483** How would you measure harmful output while checking that legitimate requests still succeed?
- **Q484** How would you make an ordering assistant respect a customer’s dietary restrictions after several ingredient substitutions?
- **Q485** How would you compare a classifier’s error rates across user groups when the groups have different base rates?
- **Q486** How would a data residency requirement affect where you store prompts, embeddings and traces?
- **Q487** Which governance checks would you require before releasing an AI feature that affects customers?
- **Q488** How would you use retrieved evidence to flag possible misinformation and route uncertain claims to a human reviewer?

## Teaching notes

**Key idea**  Apply access rules before retrieval and before actions. Treat retrieved content as untrusted data.

**Worked example**  A shared index contains two teams’ notes. A correct answer based on another team’s private file is still an access failure.

**Transfer exercise**  Specify a two-user isolation test covering retrieval, cached answers and logs.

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
