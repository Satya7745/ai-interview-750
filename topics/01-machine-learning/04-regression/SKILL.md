---
name: practice-regression
description: "Coach Linear and logistic regression using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q022–Q036."
---

# Linear and logistic regression

Stay within Q022–Q036 unless the learner requests a related exercise. Locate a requested ID exactly. When given only this file, use the embedded bank. If a requested ID is outside this file, ask for the matching tutor or question text. Keep teaching notes hidden until an attempt or a request for instruction.

## Questions

- **Q022** What assumptions does logistic regression make about the relationship between the inputs and the outcome?
- **Q023** How does the sigmoid function turn a linear score into a probability?
- **Q024** How would you derive the binary cross-entropy loss from the likelihood of the observed labels?
- **Q025** How would you derive the gradient of logistic regression loss with respect to the weights?
- **Q026** Why might you choose cross-entropy over mean squared error for a binary classifier?
- **Q027** How would you choose an optimization method for fitting logistic regression?
- **Q028** What happens to the coefficients of unregularized logistic regression when the classes are perfectly separable?
- **Q029** Which assumptions of linear regression matter for prediction, and which matter for statistical inference?
- **Q030** How would you check for violations of regression assumptions using residuals?
- **Q031** What does R² measure, and why might adjusted R² fall when you add another predictor?
- **Q032** How do you detect multicollinearity, and what would you change if the coefficients became unstable?
- **Q033** How does fitting a line with absolute error change the result compared with using squared error?
- **Q034** How would you implement linear regression in plain Python without a model-fitting library?
- **Q035** How would you initialize the coefficients for linear regression and check whether gradient descent is converging?
- **Q036** How would you implement linear regression in PyTorch using automatic differentiation?

## Teaching notes

**Key idea**  Linear regression models a numeric mean. Logistic regression makes the log odds linear in the inputs.

**Worked example**  A logistic coefficient of ln(2) doubles the odds for a one-unit increase, holding other inputs fixed. A probability of 1/3 then becomes 1/2.

**Transfer exercise**  Convert a probability of 0.2 to odds, double them and convert back. Explain the change without jargon.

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
