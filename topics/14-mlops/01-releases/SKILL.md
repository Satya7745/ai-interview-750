---
name: practice-releases
description: "Coach Reproducible training and model releases using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q627–Q640."
---

# Reproducible training and model releases

Stay within Q627–Q640 unless the learner requests a related exercise. Locate a requested ID exactly. When given only this file, use the embedded bank. If a requested ID is outside this file, ask for the matching tutor or question text. Keep teaching notes hidden until an attempt or a request for instruction.

## Questions

- **Q627** How do git pull and git push affect local and remote branches?
- **Q628** How would you link a model in production to its training data, code and settings using a versioning tool such as DVC?
- **Q629** What would you log in MLflow to let another engineer reproduce and compare two training runs?
- **Q630** How would you decide which model version is ready to move from the registry into production?
- **Q631** How would you version prompts and model settings so that a bad release can be traced to a specific change?
- **Q632** What can go wrong when you load a model saved with pickle in a different environment?
- **Q633** What would you include in a Dockerfile for a model-serving application?
- **Q634** A model loads on your laptop but fails inside a container. How would you debug the difference?
- **Q635** Which tests would you require before releasing a change to a feature pipeline and its dependent model?
- **Q636** How would you keep two versions of a model running without allowing their dependencies to conflict?
- **Q637** When would you choose a canary rollout over a blue-green deployment for a model update?
- **Q638** How would you use shadow traffic to compare a new model with the current one without changing what users see?
- **Q639** What would trigger an automatic rollback if labels for the new model arrive several days later?
- **Q640** How would you distribute a large model file across a fleet without making every worker download it at once?

## Teaching notes

**Key idea**  Link data, code, dependencies, model and configuration in one release record. Define rollback evidence.

**Worked example**  A model changes predictions after a library upgrade even though its weights are unchanged. A pinned environment makes the difference testable.

**Transfer exercise**  Compare a shadow deployment with a canary and name a failure only live responses can reveal.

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
