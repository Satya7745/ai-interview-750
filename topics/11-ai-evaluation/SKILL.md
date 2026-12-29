---
name: study-ai-evaluation
description: "Coach AI evaluation, security and governance using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q459–Q488."
---

# AI evaluation, security and governance

Use this self-contained category bank for Q459–Q488. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Testing model and agent behaviour

**Key idea**  Use a held-out set with clear criteria. Check automated judges against independent human decisions on the same cases.

**Worked example**  A fluent answer may omit a required date. A single overall score can hide the difference between factual errors and missing facts.

**Transfer exercise**  Create a tiny rubric and compare the cost of false approvals with false rejections.

- **Q459** How would you design a test strategy for an AI feature whose output can change across runs?
- **Q460** How would you build and maintain a reference dataset for regression testing?
- **Q461** How would you evaluate a subjective task when few users provide feedback?
- **Q462** How would you select examples for an LLM judge so that rare but serious errors are represented?
- **Q463** How would you verify that an LLM judge agrees with qualified human reviewers?
- **Q464** How would you measure agreement among human annotators when some labels are much more common than others?
- **Q465** How would you train a classifier when several annotators disagree on the same examples?
- **Q466** How would you score a call summary for both factual accuracy and missing information?
- **Q467** How would you measure hallucinations when an answer mixes true and unsupported statements?
- **Q468** How would you write a function that scores each answer sentence against its strongest supporting passage and flags unsupported sentences?
- **Q469** How would you measure errors made by a hallucination detector before letting it block responses?
- **Q470** How would you measure agent success if a good final message could hide an incorrect tool action?
- **Q471** How would you use DeepEval to locate the step that caused an agent’s answer to lose relevance?
- **Q472** How would you connect a self-hosted language model to Langfuse while keeping sensitive prompt content out of traces?
- **Q473** How would you test that an agent chose the right tool, supplied the right arguments and handled the result correctly?
- **Q474** How would you automate AI regression tests in CI/CD without blocking releases because of random variation?

## Security, privacy and responsible AI

**Key idea**  Apply access rules before retrieval and before actions. Treat retrieved content as untrusted data.

**Worked example**  A shared index contains two teams’ notes. A correct answer based on another team’s private file is still an access failure.

**Transfer exercise**  Specify a two-user isolation test covering retrieval, cached answers and logs.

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

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
