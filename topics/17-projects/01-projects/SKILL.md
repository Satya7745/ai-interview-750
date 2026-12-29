---
name: practice-projects
description: "Coach Project decisions and research using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q727–Q739."
---

# Project decisions and research

Stay within Q727–Q739 unless the learner requests a related exercise. Locate a requested ID exactly. When given only this file, use the embedded bank. If a requested ID is outside this file, ask for the matching tutor or question text. Keep teaching notes hidden until an attempt or a request for instruction.

## Questions

- **Q727** How would you explain the architecture of your latest AI project in two minutes and identify the parts you personally built?
- **Q728** How would you explain the business problem and the model’s impact to a customer without a technical background?
- **Q729** Which alternative architecture did you seriously consider, and what evidence led you to reject it?
- **Q730** How did you show that a performance gain came from a design change rather than simply using more training compute?
- **Q731** Which component would you remove first in an ablation study, and what result would change your conclusion?
- **Q732** Could you walk through your fine-tuning code and explain the choices most likely to affect the result?
- **Q733** What was the most serious failure in an AI system you deployed, and how did you verify the fix?
- **Q734** If you rebuilt your last project today, which design decision would you change first?
- **Q735** How would you estimate whether the impact of your project justified a full year of engineering effort?
- **Q736** Which research study has most influenced your work, and how did you apply its findings?
- **Q737** What limitation in a paper’s experimental design makes its main conclusion harder to trust?
- **Q738** What developments since that paper appeared would change how you reproduce its results?
- **Q739** How would you measure whether a coding assistant improves developers’ work beyond its benchmark score?

## Teaching notes

**Key idea**  Connect an individual decision to a baseline, a measurable change and a limitation. Be precise about your own contribution.

**Worked example**  A team changed both its model and its data. Comparing the new system with the old one cannot isolate which change helped.

**Transfer exercise**  Describe a four-run comparison and explain what you would conclude if the two changes interact.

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
