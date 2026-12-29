---
name: prepare-data-scientist
description: "Coach Data scientist using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Data scientist interviews."
---

# Data scientist

Investigate a product decision and defend it with statistics, SQL and evidence. Follow one day at a time. Default to Day 1. Ask the four questions in that day's order, one per turn. Start later days with one missed item if a checkpoint is available. For a mock, sample across days. Use only the embedded IDs. For anything outside this track, request the matching topic file.

## Schedule

- Day 1 · Clean a dataset · Q087, Q089, Q093, Q103
- Day 2 · Reason under uncertainty · Q107, Q113, Q116, Q125
- Day 3 · Design an experiment · Q133, Q134, Q135, Q136
- Day 4 · Explain causality · Q139, Q140, Q146, Q148
- Day 5 · Query the business · Q560, Q566, Q574, Q579
- Day 6 · Measure product impact · Q144, Q151, Q154, Q167
- Day 7 · Present the decision · Q078, Q099, Q158, Q728

## Questions

- **Q087** When a feature contains extreme values, how do you decide which to keep, transform or remove?
- **Q089** When can dropping rows with missing values bias a model?
- **Q093** How would you encode a feature with hundreds of categories if one-hot encoding made the dataset too wide?
- **Q103** How would you use a correlation matrix to investigate relationships among features without assuming causation?
- **Q107** Can two variables have zero correlation and still be dependent, and what example demonstrates it?
- **Q113** Only 1% of transactions are fraudulent. A detector flags 90% of fraud and 5% of legitimate transactions. What fraction of its alerts are true fraud?
- **Q116** What does the central limit theorem say about sample means, and under what conditions does it apply?
- **Q125** At a significance level of 5%, what does a p-value above 0.05 allow you to conclude?
- **Q133** How would you test a new thumbnail design on the YouTube homepage, and what would count as success?
- **Q134** If a new homepage thumbnail gets more clicks, how would you distinguish a lasting gain from a novelty effect?
- **Q135** How would you choose an experiment’s sample size given the effect you want to detect and the power you need?
- **Q136** A notifications experiment was meant to split users equally, but the observed groups differ in size. How would you investigate?
- **Q139** How would you choose the length of a switchback experiment’s time blocks if treatment effects can carry over?
- **Q140** How would you check whether propensity score matching made two observational groups comparable?
- **Q146** When would you choose a randomized test, difference-in-differences or a synthetic control?
- **Q148** Why could a regression of orders on delivery fees give a biased estimate when fees change with demand?
- **Q560** How would an inner join and a left join handle unmatched rows and duplicate keys?
- **Q566** How do COUNT(*) and COUNT(column) differ when the column contains null values?
- **Q574** How would you return the second-highest distinct salary per department, and how would ties affect RANK and DENSE_RANK?
- **Q579** How would you calculate a rolling seven-day active user count without double-counting people who return on several days?
- **Q144** An experiment raises click-through rate but lowers revenue. What would you investigate before deciding whether to launch?
- **Q151** How would you compare viewer satisfaction if some users watch both short videos and other content on the same day?
- **Q154** How would you decide whether an increase in engagement is worth a fall in retention?
- **Q167** Why can a random train–test split overstate forecast quality, and how would you backtest across several dates?
- **Q078** If you can contact only a fixed number of leads, how would you choose whom to target from predicted conversion probabilities?
- **Q099** Which five features would you create to predict whether a subscriber will cancel?
- **Q158** How would you design a churn prediction pipeline from data collection to intervention, and how would you govern access to its data?
- **Q728** How would you explain the business problem and the model’s impact to a customer without a technical background?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
