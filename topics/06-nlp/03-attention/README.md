[Home](../../../) · [Natural language processing](../) · [Copy tutor](SKILL.md)

# Attention and transformer architecture

### Q285

How are query, key and value vectors computed from the input to an attention layer?

### Q286

Why are attention scores divided by the square root of the key dimension?

### Q287

Where do the queries, keys and values come from in self-attention and in cross-attention?

### Q288

How would you implement multi-head attention and verify the shape of every intermediate tensor?

### Q289

How would you test that a causal attention mask prevents a token from seeing future positions?

### Q290

Why stack several transformer blocks instead of putting more attention heads into a single block?

### Q291

Where would you add residual connections in a transformer, and why?

### Q292

What changes when normalization is applied before a transformer sublayer instead of after it?

### Q293

How do RoPE and ALiBi encode the distance between tokens?

### Q294

How much time and memory does standard self-attention require as the sequence length grows?

### Q295

How do grouped-query attention and multi-head latent attention reduce the cost of cached attention?

### Q296

What information can sparse attention lose compared with full attention?

### Q297

What happens to an input token as it passes through a Llama decoder block?

### Q298

How do the training objectives of BERT and GPT affect which tokens each model can attend to?

### Q299

Where do mixture-of-experts layers fit in a transformer, and how does the router choose which experts process each token?

### Q300

How would you implement a transformer decoder from scratch and test it on a short sequence?

---

[← Sequence models and transformers](../02-sequences/) · [Pretraining and token generation →](../../07-generative-ai/01-pretraining/)
