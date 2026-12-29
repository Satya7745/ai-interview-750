---
name: study-system-design
description: "Coach AI system design using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q708–Q726."
---

# AI system design

Use this self-contained category bank for Q708–Q726. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Applied AI systems

**Key idea**  Begin with the user decision, constraints and failure cost. Draw both the data path and the fallback.

**Worked example**  A fraud scorer that times out during checkout needs an explicit fallback. The right action depends on amount, risk and the cost of delay.

**Transfer exercise**  Design a degraded mode and give a metric that exposes the harm caused by that fallback.

- **Q708** How would you design an assistant that reports project status when tasks, documents and team discussions live in separate tools?
- **Q709** How would you size a streaming detection service that analyses one terabyte of security events per day?
- **Q710** How would you design an incident management agent that investigates alerts and waits for approval before taking consequential actions?
- **Q711** How would you prevent an automated recovery action from making a cloud incident worse?
- **Q712** How would you coordinate several agents that plan inventory, procurement and delivery for a supply chain?
- **Q713** How would you design a system that matches résumés to job descriptions and explains the ranking?
- **Q714** How would you assess instalment eligibility for new customers without purchase history or bank data?
- **Q715** How would you design a harmful-content detector for a video platform and evaluate errors that affect creators?
- **Q716** How would you design a low-latency fraud detection system on AWS and keep costs within the service budget?
- **Q717** A spam filter has high overall accuracy but misses many new campaigns. How would you redesign it for production?
- **Q718** How would you build a music store assistant and use LangSmith traces to demonstrate how it handles customer requests?
- **Q719** How would you design a call summarization service from audio ingestion to the final summary?
- **Q720** How would you let users ask questions over large CSV files while preserving the accuracy of numerical results?

## Chat services and shared infrastructure

**Key idea**  Define ownership and ordering of state before splitting work across services. Budget for noisy neighbours.

**Worked example**  A slow client reconnects midway through a streamed answer. Sequence numbers let it ask for only the missing events.

**Transfer exercise**  Design a replay window and an overload policy that protects smaller tenants.

- **Q721** How would you stream chat responses while keeping conversation history consistent across devices?
- **Q722** How would you share limited GPU capacity between free and paid users while meeting response-time targets?
- **Q723** How would you route requests across several LLM providers when each has different token limits, costs and availability?
- **Q724** How would you combine updates from multiple agents into one coherent response without losing their execution history?
- **Q725** How would you scale a document assistant to millions of files across many organizations while keeping their data isolated?
- **Q726** How would you distribute user data across ten Redis nodes to handle hot keys, large values and node failures?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
