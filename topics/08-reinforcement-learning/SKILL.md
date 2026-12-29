---
name: study-reinforcement-learning
description: "Coach Reinforcement learning using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q341–Q363."
---

# Reinforcement learning

Use this self-contained category bank for Q341–Q363. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## States, actions, rewards and exploration

**Key idea**  A policy chooses actions. A value estimates future return under a policy. A discount downweights delayed rewards.

**Worked example**  With immediate reward 2, next reward 10 and discount 0.5, the two-step return is 7.

**Transfer exercise**  Compare that trajectory with an immediate terminal reward of 6 as the discount changes.

- **Q341** How would you describe an agent’s interaction with its environment as a Markov decision process?
- **Q342** How does the discount factor change the return an agent assigns to a sequence of rewards?
- **Q343** How do the state value and action value functions relate under a fixed policy?
- **Q344** How does the Bellman expectation equation change when the objective is to find the optimal policy?
- **Q345** How would you calculate a Q-learning target for a transition into a terminal state?
- **Q346** How would you balance exploration and exploitation when rewards arrive late?
- **Q347** How would you compare epsilon-greedy, upper confidence bound and Thompson sampling on the same set of bandit problems?
- **Q348** How would you derive a policy gradient from expected discounted return?
- **Q349** Why can subtracting a state-dependent baseline reduce the variance of a policy gradient estimate?
- **Q350** In an actor–critic system with a reward model, what does the critic still need to learn?

## Policy optimization for language models and agents

**Key idea**  Compare policies by task outcomes as well as reward. Inspect what the advantage estimate uses as a baseline.

**Worked example**  If four responses earn identical rewards, a group-relative comparison has no within-group preference signal.

**Transfer exercise**  Design a batch that exposes a reward shortcut and a separate test for actual task success.

- **Q351** Is proximal policy optimization on-policy or off-policy, and what does that imply for reusing old samples?
- **Q352** How do PPO clipping and a KL penalty constrain a policy update in different ways?
- **Q353** How does GRPO estimate relative advantage without a separate value model?
- **Q354** How would you debug a GRPO loop if the policy probability ratios barely changed after an update?
- **Q355** How would you choose between PPO, GRPO and GSPO for training a reasoning model?
- **Q356** How does a token-level loss change the influence of long responses in DAPO?
- **Q357** When would you use a rule-based reward instead of a learned reward model?
- **Q358** Why can reinforcement learning become unstable when an agent must complete a long sequence of actions?
- **Q359** How does compressing an agent’s history affect credit assignment for earlier actions?
- **Q360** How would you detect a model that earns a higher reward without getting better at the task?
- **Q361** How would you compare the cost of starting with supervised fine-tuning against training directly with reinforcement learning?
- **Q362** How would you keep generation, reward scoring and training in sync in an asynchronous reinforcement learning pipeline?
- **Q363** Which tests would convince you that a reinforcement learning run improved the policy enough to deploy it?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
