---
name: study-generative-ai
description: "Coach Generative AI and large language models using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q301–Q340."
---

# Generative AI and large language models

Use this self-contained category bank for Q301–Q340. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Pretraining and token generation

**Key idea**  Next-token learning shifts labels by one position. Sampling controls how a trained distribution becomes output.

**Worked example**  A sequence A B C D yields input A B C and targets B C D. Each prediction must respect the causal mask.

**Transfer exercise**  Design a tiny test that would fail if the model saw a future token.

- **Q301** How does generative AI differ from a model that predicts a fixed class label?
- **Q302** How would you turn a large collection of raw web pages into a clean pretraining corpus?
- **Q303** How would you detect near-duplicate documents and remove evaluation examples from the training data?
- **Q304** How would you choose the mix of domains and languages in an LLM’s training set?
- **Q305** If the input tokens are [1, 2, 3, 4] and the next token is 5, what training targets should a causal language model use?
- **Q306** What shape should the final logits have for a batch of sequences, and how are those logits produced?
- **Q307** Why is cross-entropy used for next-token prediction, and which two distributions does it compare?
- **Q308** How would scaling laws guide your choice between increasing model size and training on more tokens?
- **Q309** Which tokens count towards a model’s context window, and how would you reserve room for the answer?
- **Q310** Why can a longer prompt increase both cost and time to the first token?
- **Q311** How does temperature change the probabilities of candidate tokens?
- **Q312** How do top-k and top-p sampling differ, and what happens when both are enabled?

## Prompt design and model behaviour

**Key idea**  Make the task and output contract measurable. Keep examples separate from the held-out checks.

**Worked example**  An intent classifier always emits valid JSON but routes refunds to sales. Format validation passes while task accuracy fails.

**Transfer exercise**  Write a minimal format check and a semantic test for an ambiguous request.

- **Q313** Why might a model keep repeating the same phrase, and how would you investigate it?
- **Q314** How would you select prompt examples that cover edge cases without exceeding the context window?
- **Q315** How would you compare zero-shot and few-shot prompts for routing requests to the correct intent?
- **Q316** What first prompt would you give a coding assistant to build a leave calendar, and which details would you specify?
- **Q317** How would you reliably get a structured response that an application can validate?
- **Q318** How would you route easy requests to a small model and reserve a larger reasoning model for harder cases?
- **Q319** How would you teach an assistant to recognize questions beyond its knowledge cutoff and express uncertainty?
- **Q320** How would you decide whether a task needs a better prompt, retrieval or fine-tuning?
- **Q321** When would you use a language model only as a fallback in a prediction pipeline?

## Fine-tuning and synthetic data

**Key idea**  Tune for repeatable behaviour. Evaluate against a frozen baseline on examples the model did not train on.

**Worked example**  A support model trained on one customer’s phrasing can look strong if paraphrased copies occur in the test set.

**Transfer exercise**  Split by customer and intent, then define one test for losing a previously useful ability.

- **Q322** What changes in the data and training objective between pretraining and instruction tuning?
- **Q323** How would you select, clean and sample examples for supervised fine-tuning?
- **Q324** How would you check the quality of synthetic training examples before mixing them with human-labelled data?
- **Q325** How would you choose a learning rate for fine-tuning relative to the one used in pretraining?
- **Q326** What would make you choose full fine-tuning over a parameter-efficient method?
- **Q327** With a limited budget, how would you choose the model size, training data and evaluation plan for fine-tuning an open-weight model?
- **Q328** How does LoRA update a weight matrix while keeping the original weights frozen?
- **Q329** Why is one low-rank matrix often initialized to zero and the other to random values?
- **Q330** How does QLoRA change memory use and training compared with LoRA?
- **Q331** How would you check whether fine-tuning on one domain damaged the model’s performance elsewhere?

## Post-training and preference learning

**Key idea**  A preference pair compares two responses to the same prompt. Incidental patterns can become shortcuts.

**Worked example**  If preferred answers are always longer, a reward model may learn to reward length even when accuracy is unchanged.

**Transfer exercise**  Build a length-matched pair and a counterexample where the shorter answer should win.

- **Q332** How would you improve a seven-billion-parameter model’s coding ability for an enterprise customer?
- **Q333** If supervised examples already reflect user preferences, what could reinforcement learning from human feedback add?
- **Q334** How would you collect preference comparisons and train a reward model from them?
- **Q335** How would you decide whether reinforcement learning from AI feedback (RLAIF) can replace human feedback for a particular task?
- **Q336** How would you construct chosen and rejected responses for direct preference optimization?
- **Q337** How would you express the DPO loss using a policy model and a reference model?
- **Q338** When would you prefer DPO to reinforcement learning with a separate reward model?
- **Q339** How would you distil a large model into a smaller model and measure which capabilities it lost?
- **Q340** How does on-policy distillation differ from training on a fixed collection of teacher responses?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
