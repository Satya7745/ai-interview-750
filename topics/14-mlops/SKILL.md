---
name: study-mlops
description: "Coach MLOps and cloud platforms using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q627–Q670."
---

# MLOps and cloud platforms

Use this self-contained category bank for Q627–Q670. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Reproducible training and model releases

**Key idea**  Link data, code, dependencies, model and configuration in one release record. Define rollback evidence.

**Worked example**  A model changes predictions after a library upgrade even though its weights are unchanged. A pinned environment makes the difference testable.

**Transfer exercise**  Compare a shadow deployment with a canary and name a failure only live responses can reveal.

- **Q627** How do git pull and git push affect local and remote branches?
- **Q628** How would you link a model in production to its training data, code and settings using a versioning tool such as DVC?
- **Q629** What would you log in MLflow to let another engineer reproduce and compare two training runs?
- **Q630** How would you decide which model version is ready to move from the registry into production?
- **Q631** How would you version prompts and model settings so that a bad release can be traced to a specific change?
- **Q632** What can go wrong when you load a model saved with pickle in a different environment?
- **Q633** What would you include in a Dockerfile for a model-serving application?
- **Q634** A model loads on your laptop but fails inside a container. How would you debug the difference?
- **Q635** Which tests would you require before releasing a change to a feature pipeline and its dependent model?
- **Q636** How would you keep two versions of a model running without allowing their dependencies to conflict?
- **Q637** When would you choose a canary rollout over a blue-green deployment for a model update?
- **Q638** How would you use shadow traffic to compare a new model with the current one without changing what users see?
- **Q639** What would trigger an automatic rollback if labels for the new model arrive several days later?
- **Q640** How would you distribute a large model file across a fleet without making every worker download it at once?

## Features, monitoring and drift

**Key idea**  Track input changes separately from changes in the relationship between inputs and labels.

**Worked example**  A holiday changes traffic mix. A new refund rule can also change labels for identical transactions. Only one is directly visible from inputs alone.

**Transfer exercise**  Plan one same-day check and one delayed check after labels arrive.

- **Q641** How would you design a feature store that supports both historical training and low-latency prediction?
- **Q642** How would you reconstruct only the feature values that were available at the time of each past prediction?
- **Q643** How would you serve features when some change once a day and others must update within seconds?
- **Q644** A feature pipeline passes all its tests. What production risks would you still look for during code review?
- **Q645** How would you measure the freshness, completeness and consistency of upstream features?
- **Q646** How would you tell data drift from concept drift or a change in the serving code?
- **Q647** Which indicators could reveal declining model quality before ground-truth labels arrive?
- **Q648** When would you keep a model running, roll it back or retrain it after a drift alert?
- **Q649** Would you retrain on a fixed schedule or after performance changes, and how would you choose?
- **Q650** How would you test whether a monitoring system catches drift quickly enough for high-volume fraud detection?
- **Q651** Which CPU, memory and GPU metrics would help explain a rise in prediction latency?
- **Q652** What would you log to trace a slow request across retrieval, model inference and tool execution?

## Azure, AWS, Google Cloud and Databricks

**Key idea**  Translate provider choices into constraints on identity, data location, latency and operating effort.

**Worked example**  A search service works locally under a developer account and fails after deployment under a workload identity. Check which principal reached the service.

**Transfer exercise**  Draw the permissions required for reading an index and calling a model without embedding keys.

- **Q653** How would you choose between Azure OpenAI, Amazon Bedrock and Vertex AI for a customer with strict data controls?
- **Q654** How does Microsoft Foundry support an application beyond the model access provided by Azure OpenAI?
- **Q655** How would you compare hosted, open-weight and fine-tuned models on the same evaluation set in Foundry?
- **Q656** Would you deploy a variable-volume inference service on serverless infrastructure or Azure Kubernetes Service, and why?
- **Q657** How would you give an Azure application access to a model endpoint without putting API keys in its code?
- **Q658** When would you choose a user-assigned managed identity over a system-assigned identity?
- **Q659** What permissions would an Azure Function need to use Azure AI Search, Key Vault and Azure OpenAI?
- **Q660** An application works locally but returns 401 or 403 after deployment. How would you distinguish the two failure modes?
- **Q661** How would you choose between built-in knowledge, Azure AI Search and custom retrieval for a Copilot Studio agent?
- **Q662** A Copilot Studio agent takes over 30 seconds to reply. How would you find out whether the delay is in retrieval, a flow or inference?
- **Q663** When would you use a connector, a Power Automate flow or a custom API to integrate an enterprise system?
- **Q664** A Cosmos DB lookup fails after 15 or 16 chunks, but only for files containing text and images. What would you inspect?
- **Q665** When would you deploy a model on EC2 instead of using SageMaker?
- **Q666** How would you use Amazon Bedrock AgentCore to run an agent that depends on external tools?
- **Q667** How would you connect CodeBuild, an ECR image repository and CodeDeploy in a model release pipeline?
- **Q668** How would you automate file transfers between S3 buckets and handle a failed transfer?
- **Q669** Which CloudWatch metrics and alerts would you set up for an inference workload?
- **Q670** How would you turn a ServiceNow onboarding request into automated provisioning in AWS and Databricks?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
