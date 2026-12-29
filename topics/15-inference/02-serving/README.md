[Home](../../../) · [Model inference and AI infrastructure](../) · [Copy tutor](SKILL.md)

# LLM serving, latency and throughput

### Q687

How does vLLM handle a request from admission to the final generated token?

### Q688

Why can prompt processing and token-by-token decoding have different performance bottlenecks?

### Q689

How would you estimate key–value cache memory from sequence length, batch size, layer count, head dimensions and precision?

### Q690

How does paged attention allocate and reclaim cache blocks as requests start and finish?

### Q691

How does continuous batching differ from dynamic batching when requests finish generating at different times?

### Q692

How can splitting a long prompt into smaller prefill batches affect other users’ response times?

### Q693

How would you use prefix caching when many requests start with the same system prompt?

### Q694

How does RadixAttention in SGLang organize and reuse shared prefixes?

### Q695

How does FlashAttention reduce memory traffic without changing the mathematical attention operation?

### Q696

When does speculative decoding improve throughput, and when can it add overhead?

### Q697

When would you run prefill and decoding on different machines despite the cost of moving cached state?

---

[← GPU memory, quantization and distributed training](../01-gpu/) · [Serving capacity and performance tests →](../03-capacity/)
