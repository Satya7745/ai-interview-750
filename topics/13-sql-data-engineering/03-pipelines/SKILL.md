---
name: practice-pipelines
description: "Coach Data models and pipelines using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q588–Q604."
---

# Data models and pipelines

Stay within Q588–Q604 unless the learner requests a related exercise. Locate a requested ID exactly. When given only this file, use the embedded bank. If a requested ID is outside this file, ask for the matching tutor or question text. Keep teaching notes hidden until an attempt or a request for instruction.

## Questions

- **Q588** Which fact and dimension tables would you build to analyse daily engagement with short videos?
- **Q589** How would you choose between a star schema and a snowflake schema for an analytics warehouse?
- **Q590** How would you preserve the history of changes to a customer’s attributes using slowly changing dimensions?
- **Q591** How do a data lake, a warehouse and a lakehouse differ in how they store and serve data?
- **Q592** When would you store an AI application’s input data in object storage instead of a SQL database?
- **Q593** When would you transform data before loading it, and when would you transform it after loading?
- **Q594** How would you resolve ambiguous event definitions before building a pipeline that calculates business metrics?
- **Q595** When would you replace a batch import with event-driven incremental ingestion?
- **Q596** How would you use change data capture to keep a downstream table current as source rows change or disappear?
- **Q597** How would you make an ingestion job safe to rerun after a partial failure?
- **Q598** How would you backfill a feature table without corrupting features that production models are already reading?
- **Q599** How would you build a reusable Python framework for validating data across multiple pipelines?
- **Q600** How would you verify a generated SQL script when the agent’s choice of source tables is difficult to inspect?
- **Q601** How would you orchestrate dependent ingestion and transformation steps in Azure Data Factory?
- **Q602** How does an Airflow task graph differ from the execution graph Spark builds for a job?
- **Q603** How would you schedule a daily sales pipeline in Airflow so that only failed steps need to run again?
- **Q604** How would you send one alert after n consecutive pipeline failures and reset the count after a success?

## Teaching notes

**Key idea**  Choose a stable grain, a key and an update rule. Replaying the same input should have a predictable result.

**Worked example**  Appending a retried daily batch duplicates revenue. A merge on a stable event key can make the repeat harmless.

**Transfer exercise**  Handle a corrected order amount and a deleted order without losing the historical audit trail.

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
