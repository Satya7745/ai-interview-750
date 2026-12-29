---
name: prepare-ai-engineer
description: "Coach AI engineer using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of AI engineer interviews."
---

# AI engineer

Build and evaluate an assistant that can answer from documents and take a safe action. Follow one day at a time. Default to Day 1. Ask the four questions in that day's order, one per turn. Start later days with one missed item if a checkpoint is available. For a mock, sample across days. Use only the embedded IDs. For anything outside this track, request the matching topic file.

## Schedule

- Day 1 · Understand generation · Q285, Q289, Q305, Q311
- Day 2 · Choose a model and prompt · Q314, Q317, Q320, Q328
- Day 3 · Get useful evidence · Q369, Q371, Q385, Q388
- Day 4 · Diagnose a bad answer · Q401, Q402, Q410, Q463
- Day 5 · Use tools safely · Q419, Q425, Q450, Q454
- Day 6 · Serve and monitor · Q479, Q652, Q689, Q701
- Day 7 · Defend the design · Q708, Q710, Q725, Q733

## Questions

- **Q285** How are query, key and value vectors computed from the input to an attention layer?
- **Q289** How would you test that a causal attention mask prevents a token from seeing future positions?
- **Q305** If the input tokens are [1, 2, 3, 4] and the next token is 5, what training targets should a causal language model use?
- **Q311** How does temperature change the probabilities of candidate tokens?
- **Q314** How would you select prompt examples that cover edge cases without exceeding the context window?
- **Q317** How would you reliably get a structured response that an application can validate?
- **Q320** How would you decide whether a task needs a better prompt, retrieval or fine-tuning?
- **Q328** How does LoRA update a weight matrix while keeping the original weights frozen?
- **Q369** How would you reconstruct a table that spans several pages when only the first page contains its column headings?
- **Q371** How would you choose chunk size and overlap, and how would you measure the effect of each?
- **Q385** A search engine finds related shipping documents but misses an exact shipment ID. How would you fix it?
- **Q388** How does a cross-encoder reranker differ from a bi-encoder retriever?
- **Q401** The right document is indexed but never appears in the results. How would you isolate the failing stage?
- **Q402** The right passage is in the prompt, but the model still gives the wrong answer. What would you check next?
- **Q410** How would you use RAGAS to distinguish poor context precision from poor answer relevance?
- **Q463** How would you verify that an LLM judge agrees with qualified human reviewers?
- **Q419** How would you decide which parts of a workflow should follow fixed rules and which should be planned by a model?
- **Q425** How would you validate arguments at execution time even if the model generated valid JSON?
- **Q450** How would you recover when a tool times out and you do not know whether it completed the action?
- **Q454** What does the model decide, and how do the host, client and server divide the work in the Model Context Protocol (MCP)?
- **Q479** How would you keep instructions embedded in a retrieved document from changing an agent’s permissions?
- **Q652** What would you log to trace a slow request across retrieval, model inference and tool execution?
- **Q689** How would you estimate key–value cache memory from sequence length, batch size, layer count, head dimensions and precision?
- **Q701** How would you reduce time to first token without slowing down the rest of the response?
- **Q708** How would you design an assistant that reports project status when tasks, documents and team discussions live in separate tools?
- **Q710** How would you design an incident management agent that investigates alerts and waits for approval before taking consequential actions?
- **Q725** How would you scale a document assistant to millions of files across many organizations while keeping their data isolated?
- **Q733** What was the most serious failure in an AI system you deployed, and how did you verify the fix?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
