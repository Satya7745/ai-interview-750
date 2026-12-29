---
name: study-agentic-ai
description: "Coach Agentic AI using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q414–Q458."
---

# Agentic AI

Use this self-contained category bank for Q414–Q458. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Agent design, tool use and orchestration

**Key idea**  Separate choosing an action from executing it. Define an observable stop condition and a budget.

**Worked example**  A support agent repeatedly searches for the same missing order. A repeated-call check can stop it and ask for the correct identifier.

**Transfer exercise**  Draw the state transitions for success, missing input and cancellation.

- **Q414** From a user request to a finished task, what work belongs to the model, the runtime and the tools?
- **Q415** What state must a minimal agent loop maintain, and how does it decide when to stop?
- **Q416** A user cancels a task while an agent is generating text and calling a tool. How should cancellation propagate?
- **Q417** A task that once took two minutes now takes fifteen. How would you locate the slowdown and verify the fix?
- **Q418** When would a direct API call be simpler and more reliable than using an agent?
- **Q419** How would you decide which parts of a workflow should follow fixed rules and which should be planned by a model?
- **Q420** What makes an agent different from a chatbot that remembers earlier messages?
- **Q421** How would you classify a user’s intent and route it to the correct tool or workflow?
- **Q422** How does a ReAct agent use the result of one action to decide what to do next?

## Function calling and multi-agent systems

**Key idea**  A valid tool call can still be the wrong action. Check intent, permission, arguments and outcome separately.

**Worked example**  Looking up a booking and cancelling it can both accept the same booking ID. A schema cannot decide whether cancellation was requested.

**Transfer exercise**  Give a tool contract for a read-only lookup and a different approval rule for a cancellation.

- **Q423** How does a function-calling model turn a natural-language request into structured arguments?
- **Q424** How would you register tools so an agent can discover what they do and what inputs they accept?
- **Q425** How would you validate arguments at execution time even if the model generated valid JSON?
- **Q426** How would you adapt a tool’s output when its data format differs from what the model expects?
- **Q427** When a task requires several tools, how would you determine which calls can run in parallel?
- **Q428** How would you implement a Python agent that selects a tool, calls it and uses its result to answer a question?
- **Q429** How would you keep an agent from misinterpreting the output of a predictive model?
- **Q430** When does splitting a task across multiple agents improve the result enough to justify the extra cost?
- **Q431** How would you divide a task among a planner, a researcher and an executor?
- **Q432** What would make you choose LangGraph, CrewAI or a custom orchestrator for a multi-agent application?
- **Q433** How would you compare the OpenAI Agents SDK and Semantic Kernel for a workflow that passes tasks between agents?
- **Q434** How would you build an AutoGen workflow in which several agents analyse the same document?
- **Q435** How would you organize an agent, its tools and its execution flow using Google ADK?

## State and memory

**Key idea**  Working state serves this run. Long-term memory needs ownership, freshness and a correction path.

**Worked example**  A saved preference says morning meetings. The current request explicitly asks for an evening slot. Honour the current instruction for this booking.

**Transfer exercise**  Design a test for stale preferences and another for accidentally mixing two users’ memories.

- **Q436** When would you use a LangGraph state graph instead of a simple LangChain pipeline?
- **Q437** What do nodes, edges and state represent in a LangGraph application?
- **Q438** How would you route a request between a prediction model, a retriever and an LLM using conditional edges?
- **Q439** What happens if two LangGraph nodes update the same field, and how would you define a reducer?
- **Q440** How would you use checkpoints to resume an interrupted agent without repeating completed actions?
- **Q441** How would you stream node results from a LangGraph workflow to a browser using FastAPI and server-sent events?
- **Q442** How would you add a retrieval tool and conversational memory to a LangGraph agent?
- **Q443** What belongs in short-term conversation state, and what should persist across sessions?
- **Q444** What should happen when an old preference in long-term memory conflicts with the user’s current request?
- **Q445** How would you summarize a long conversation without losing decisions, constraints or unfinished tasks?
- **Q446** How would you search years of conversation history without loading it all into a prompt?
- **Q447** How would you test whether an agent remembers the right facts and forgets outdated information?
- **Q448** How would you implement a LangGraph summarizer that carries forward only the information needed for the next stage?

## Failure recovery and human oversight

**Key idea**  A timed-out side effect has an unknown outcome. Reconcile it before retrying.

**Worked example**  A ticket may already exist when its creation response is lost. A stable request key and a status check can avoid a duplicate.

**Transfer exercise**  Draw the retry path for a tool with no status endpoint and specify when to ask a human.

- **Q449** How would you detect an agent that keeps calling the same tool without making progress?
- **Q450** How would you recover when a tool times out and you do not know whether it completed the action?
- **Q451** A workflow fails halfway through eight tool calls. How would you trace the failure and resume safely?
- **Q452** Where would you put human approval into an agent workflow, and what context would the reviewer need?
- **Q453** How would you make a long-running workflow auditable across failures, approvals and retries?

## Model Context Protocol and agent communication

**Key idea**  Distinguish the host’s policy, the client’s protocol connection and the server’s capabilities.

**Worked example**  An editor can connect to one server for documents and another for tickets. Discovering a write tool does not authorize a write.

**Transfer exercise**  Trace one read from discovery to result and point out where access should be checked.

- **Q454** What does the model decide, and how do the host, client and server divide the work in the Model Context Protocol (MCP)?
- **Q455** How do MCP tools differ from resources, and when would you expose each?
- **Q456** What messages pass between the client and server from tool discovery to execution?
- **Q457** How would you connect several MCP servers to one agent while keeping tool access separate?
- **Q458** When would you use the Agent2Agent protocol instead of exposing another capability through MCP?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
