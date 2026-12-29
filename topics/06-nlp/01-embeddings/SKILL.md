---
name: practice-embeddings
description: "Coach Text preparation, classification and embeddings using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q262–Q276."
---

# Text preparation, classification and embeddings

Stay within Q262–Q276 unless the learner requests a related exercise. Locate a requested ID exactly. When given only this file, use the embedded bank. If a requested ID is outside this file, ask for the matching tutor or question text. Keep teaching notes hidden until an attempt or a request for instruction.

## Questions

- **Q262** When would you use stemming instead of lemmatization, and how could the choice affect your task?
- **Q263** How would you convert raw text into numerical features for a traditional classifier?
- **Q264** How does TF-IDF weight a term that appears in nearly every document?
- **Q265** What is negative sampling, and why does it reduce the cost of Word2Vec training?
- **Q266** How would you use TF-IDF features to predict a continuous value with linear regression?
- **Q267** How would you create training examples for the skip-gram and continuous bag-of-words versions of Word2Vec?
- **Q268** Why does a static embedding give the same word one vector even when it has two meanings?
- **Q269** How would you use BERT to find phrases that have the same meaning but share few words?
- **Q270** How would you compute cosine similarity for two embeddings, and how would you handle a zero vector?
- **Q271** Which approaches would you compare for named entity recognition in a new domain?
- **Q272** How would you extract names, skills and locations from résumés that follow different formats?
- **Q273** How would you recognize duplicate résumés when their formatting or wording changes?
- **Q274** How would you classify call transcripts and evaluate the results for each call type beyond overall accuracy?
- **Q275** How would you build a bigram model that samples the next word according to observed frequencies?
- **Q276** How would you choose the order of an n-gram model when longer contexts are rare?

## Teaching notes

**Key idea**  Sparse features reward matching words. Dense embeddings can bring different phrases close in meaning.

**Worked example**  A ticket labelled “cannot sign in” may match “login failed” despite little word overlap. An exact error code still needs literal matching.

**Transfer exercise**  Construct a false semantic match and a missed exact match for a support search engine.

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
