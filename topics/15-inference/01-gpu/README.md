[Home](../../../) · [Model inference and AI infrastructure](../) · [Copy tutor](SKILL.md)

# GPU memory, quantization and distributed training

### Q671

How would you estimate memory for the weights, gradients, optimizer state and activations of a seven-billion-parameter model?

### Q672

How do FP32, FP16 and BF16 differ in precision, range and memory requirements?

### Q673

How would you implement INT8 quantization and dequantization for an FP32 tensor using NumPy?

### Q674

How do you choose the scale and zero point for asymmetric quantization when the tensor contains outliers?

### Q675

How would you quantize an embedding table and measure the effect on a character-level language model?

### Q676

How would you choose among GPTQ, AWQ and SmoothQuant for a model and target GPU?

### Q677

When would you use quantization-aware training instead of quantizing a trained model?

### Q678

How would you verify that exporting an image model to TensorRT improved latency without sacrificing accuracy?

### Q679

How does fully sharded data parallel training reduce per-GPU memory compared with distributed data parallel training?

### Q680

How would you choose between tensor parallelism and pipeline parallelism for a model too large for one GPU?

### Q681

How does expert parallelism distribute work in a mixture-of-experts model?

### Q682

How would you estimate the operations, activation memory and communication required by a sharded feed-forward layer?

### Q683

How do CUDA grids, thread blocks and warps map a tensor operation onto a GPU?

### Q684

When would you use shared memory instead of repeatedly reading from global memory?

### Q685

How would you implement layer normalization as a Triton kernel and check the accuracy of its parallel reduction?

### Q686

How would you distinguish an out-of-memory error during weight loading from one during backpropagation or decoding?

---

[← Azure, AWS, Google Cloud and Databricks](../../14-mlops/03-cloud/) · [LLM serving, latency and throughput →](../02-serving/)
