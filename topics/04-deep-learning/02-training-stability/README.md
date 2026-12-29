[Home](../../../) · [Deep learning](../) · [Copy tutor](SKILL.md)

# Training stability and normalization

### Q208

How would you use gradient accumulation to train with a larger effective batch on a small GPU?

### Q209

Why can gradients vanish as they move through a deep network?

### Q210

How would you investigate exploding gradients when the training loss suddenly becomes unstable?

### Q211

When would you replace ReLU with Leaky ReLU?

### Q212

How does a SwiGLU layer gate information, and how does it differ from a ReLU layer?

### Q213

How does dropout behave during training and inference?

### Q214

Which dimensions do batch normalization and layer normalization use to compute their statistics?

### Q215

How would you implement RMS normalization in PyTorch, and how does it differ from layer normalization?

### Q216

How would you implement softmax without overflow when logits are very large?

### Q217

How would you implement the forward and backward passes of softmax cross-entropy and check your gradients?

### Q218

A PyTorch training loop runs without errors, but the loss stays flat. Which tensors and updates would you inspect?

### Q219

How would you verify that a model ported from TensorFlow to PyTorch produces the same predictions before retraining?

### Q220

When fine-tuning a pretrained network, how would you decide which layers to freeze?

### Q221

How would you adapt a pretrained model to a new sensor that records different features when only a few new examples have labels?

### Q222

How would you represent a power grid as a graph and model how it changes over time?

---

[← Neural networks and optimization](../01-optimization/) · [Generative models and image synthesis →](../03-generative-models/)
