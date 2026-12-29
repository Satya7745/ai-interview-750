---
name: study-inference
description: "Coach Model inference and AI infrastructure using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q671–Q707."
---

# Model inference and AI infrastructure

Use this self-contained category bank for Q671–Q707. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## GPU memory, quantization and distributed training

**Key idea**  Budget weights, activations, gradients, optimizer state and overhead separately. Report bytes and units.

**Worked example**  One billion dense FP16 weights take two billion bytes before any runtime state. INT8 halves the raw weight storage, excluding scales.

**Transfer exercise**  Estimate inference memory for a larger model and identify which costs still grow with sequence length.

- **Q671** How would you estimate memory for the weights, gradients, optimizer state and activations of a seven-billion-parameter model?
- **Q672** How do FP32, FP16 and BF16 differ in precision, range and memory requirements?
- **Q673** How would you implement INT8 quantization and dequantization for an FP32 tensor using NumPy?
- **Q674** How do you choose the scale and zero point for asymmetric quantization when the tensor contains outliers?
- **Q675** How would you quantize an embedding table and measure the effect on a character-level language model?
- **Q676** How would you choose among GPTQ, AWQ and SmoothQuant for a model and target GPU?
- **Q677** When would you use quantization-aware training instead of quantizing a trained model?
- **Q678** How would you verify that exporting an image model to TensorRT improved latency without sacrificing accuracy?
- **Q679** How does fully sharded data parallel training reduce per-GPU memory compared with distributed data parallel training?
- **Q680** How would you choose between tensor parallelism and pipeline parallelism for a model too large for one GPU?
- **Q681** How does expert parallelism distribute work in a mixture-of-experts model?
- **Q682** How would you estimate the operations, activation memory and communication required by a sharded feed-forward layer?
- **Q683** How do CUDA grids, thread blocks and warps map a tensor operation onto a GPU?
- **Q684** When would you use shared memory instead of repeatedly reading from global memory?
- **Q685** How would you implement layer normalization as a Triton kernel and check the accuracy of its parallel reduction?
- **Q686** How would you distinguish an out-of-memory error during weight loading from one during backpropagation or decoding?

## LLM serving, latency and throughput

**Key idea**  Prompt processing and token generation have different bottlenecks. Separate first-token latency from time per output token.

**Worked example**  Sharing a long identical prefix can save repeated prompt computation. It does little for two requests with unrelated prefixes.

**Transfer exercise**  Compare two traffic mixes and predict which benefits more from prefix caching.

- **Q687** How does vLLM handle a request from admission to the final generated token?
- **Q688** Why can prompt processing and token-by-token decoding have different performance bottlenecks?
- **Q689** How would you estimate key–value cache memory from sequence length, batch size, layer count, head dimensions and precision?
- **Q690** How does paged attention allocate and reclaim cache blocks as requests start and finish?
- **Q691** How does continuous batching differ from dynamic batching when requests finish generating at different times?
- **Q692** How can splitting a long prompt into smaller prefill batches affect other users’ response times?
- **Q693** How would you use prefix caching when many requests start with the same system prompt?
- **Q694** How does RadixAttention in SGLang organize and reuse shared prefixes?
- **Q695** How does FlashAttention reduce memory traffic without changing the mathematical attention operation?
- **Q696** When does speculative decoding improve throughput, and when can it add overhead?
- **Q697** When would you run prefill and decoding on different machines despite the cost of moving cached state?

## Serving capacity and performance tests

**Key idea**  Throughput counts completed work per unit time. Percentiles describe the distribution of delays.

**Worked example**  A full batch of 8 completed every 50 ms gives an idealized 160 requests per second before overhead. A user may still wait in a queue.

**Transfer exercise**  Choose a load test that exposes high tail latency while average throughput stays healthy.

- **Q698** How would you choose limits on concurrent sequences and batched tokens for a busy inference server?
- **Q699** Which metric would you use to trigger horizontal autoscaling for an LLM service on Kubernetes?
- **Q700** A service’s p50 latency is stable, but p95 and p99 have doubled. How would you interpret and investigate the change?
- **Q701** How would you reduce time to first token without slowing down the rest of the response?
- **Q702** A fine-tuned BERT service is too expensive to operate. What would you profile before changing the model?
- **Q703** How would you speed up a character-level language model while proving that its output stays exactly the same?
- **Q704** How would you benchmark a self-hosted inference service against a managed cloud endpoint using the same workload?
- **Q705** If one GPU processes a batch of up to 16 requests in 100 milliseconds, what is its theoretical maximum throughput?
- **Q706** How would you schedule large and small models on eight GPUs when demand exceeds available capacity?
- **Q707** How would you decide which inference requests to queue, reject or serve from cache under overload?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
