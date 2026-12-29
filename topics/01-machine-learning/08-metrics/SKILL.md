---
name: practice-metrics
description: "Coach Evaluation, class imbalance and model errors using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q070–Q085."
---

# Evaluation, class imbalance and model errors

Stay within Q070–Q085 unless the learner requests a related exercise. Locate a requested ID exactly. When given only this file, use the embedded bank. If a requested ID is outside this file, ask for the matching tutor or question text. Keep teaching notes hidden until an attempt or a request for instruction.

## Questions

- **Q070** In a fraud dataset with very few positive cases, when would a precision–recall curve tell you more than an ROC curve?
- **Q071** How would you compute accuracy, precision, recall and the F1 score from a confusion matrix?
- **Q072** If a missed positive case is especially costly, which metric would you prioritize and what trade-off would you accept?
- **Q073** How does changing a classifier’s probability threshold move its decision boundary?
- **Q074** How would you choose a threshold that achieves at least 95% precision while retaining as much recall as possible?
- **Q075** How would you check whether events assigned a probability of 0.8 actually happen about 80% of the time?
- **Q076** How can micro-averaged and macro-averaged F1 give very different pictures of the same multiclass model?
- **Q077** What does normalized entropy tell you about a model compared with predicting the base rate for every example?
- **Q078** If you can contact only a fixed number of leads, how would you choose whom to target from predicted conversion probabilities?
- **Q079** How would you explain the area under an ROC curve to someone who has never seen one?
- **Q080** How would you calculate ROC AUC from labels and scores without a metrics library?
- **Q081** How would you decide between resampling the training set and changing the class weights?
- **Q082** With few labelled examples, how would you check whether a model has memorized the minority class?
- **Q083** A single-feature model scores 90% accuracy. What else do you need to know before using it?
- **Q084** How does one large error affect mean absolute error and mean squared error differently?
- **Q085** How would you calculate RMSE from predictions and explain its units to a business user?

## Teaching notes

**Key idea**  Precision asks how many alerts were right. Recall asks how many real cases were caught.

**Worked example**  Among 20 real cases, a model flags 15 correctly and raises 5 false alarms. Both scores happen to be 75%.

**Transfer exercise**  Add 10 false alarms without changing the true positives. Recompute both scores and defend a threshold.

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
