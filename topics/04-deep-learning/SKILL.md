---
name: study-deep-learning
description: "Coach Deep learning using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q200–Q234."
---

# Deep learning

Use this self-contained category bank for Q200–Q234. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Neural networks and optimization

**Key idea**  Backpropagation computes sensitivities. The optimizer decides how to turn them into steps.

**Worked example**  For loss (w − 3)² at w = 1, the gradient is −4. One gradient descent step of size 0.1 gives 1.4.

**Transfer exercise**  Repeat from the same weight with a step of 1.2 and compare losses.

- **Q200** How would you design a small neural network for classification and explain what each layer learns?
- **Q201** How would you implement a multilayer perceptron in PyTorch?
- **Q202** What happens during one training step, from the forward pass through backpropagation to the weight update?
- **Q203** How would you use the chain rule to compute the gradient of a loss with respect to a hidden layer’s weights?
- **Q204** Is dividing a loss by ten equivalent to dividing the learning rate by ten for every optimizer?
- **Q205** How do batch, stochastic and mini-batch gradient descent differ in cost and convergence?
- **Q206** What information does Adam track that ordinary stochastic gradient descent does not?
- **Q207** How does AdamW apply weight decay differently from adding an L2 penalty to Adam?

## Training stability and normalization

**Key idea**  Track activation scales, gradient norms and parameter changes separately. A flat loss alone cannot identify a bug.

**Worked example**  A gradient can be nonzero while a weight stays fixed because the optimizer was built before the layer was added.

**Transfer exercise**  Propose a one-batch overfit test and list the tensors you would inspect first.

- **Q208** How would you use gradient accumulation to train with a larger effective batch on a small GPU?
- **Q209** Why can gradients vanish as they move through a deep network?
- **Q210** How would you investigate exploding gradients when the training loss suddenly becomes unstable?
- **Q211** When would you replace ReLU with Leaky ReLU?
- **Q212** How does a SwiGLU layer gate information, and how does it differ from a ReLU layer?
- **Q213** How does dropout behave during training and inference?
- **Q214** Which dimensions do batch normalization and layer normalization use to compute their statistics?
- **Q215** How would you implement RMS normalization in PyTorch, and how does it differ from layer normalization?
- **Q216** How would you implement softmax without overflow when logits are very large?
- **Q217** How would you implement the forward and backward passes of softmax cross-entropy and check your gradients?
- **Q218** A PyTorch training loop runs without errors, but the loss stays flat. Which tensors and updates would you inspect?
- **Q219** How would you verify that a model ported from TensorFlow to PyTorch produces the same predictions before retraining?
- **Q220** When fine-tuning a pretrained network, how would you decide which layers to freeze?
- **Q221** How would you adapt a pretrained model to a new sensor that records different features when only a few new examples have labels?
- **Q222** How would you represent a power grid as a graph and model how it changes over time?

## Generative models and image synthesis

**Key idea**  Compare how a model learns a distribution and how it samples. Separate diversity from fidelity.

**Worked example**  A generator can produce beautiful copies of a single face and still fail to represent the training population.

**Transfer exercise**  Design two checks that separate repeated samples from low-quality samples.

- **Q223** What do generative and discriminative models learn about the data?
- **Q224** How do the encoder, bottleneck and decoder work together in an autoencoder?
- **Q225** What changes when an encoder predicts a distribution over latent variables instead of a single vector?
- **Q226** How would you derive the evidence lower bound for a variational autoencoder?
- **Q227** Why does the reparameterization trick let gradients pass through a sampling step?
- **Q228** How would you recognize that a variational autoencoder’s decoder is ignoring the latent variables?
- **Q229** How would you compare adversarial training and diffusion for an image generation product?
- **Q230** What are the generator and discriminator trying to achieve in a generative adversarial network, and how would you spot mode collapse?
- **Q231** How would you derive the distribution of a noisy image at a given step of a diffusion process?
- **Q232** What does a diffusion model learn to predict during denoising?
- **Q233** How does a diffusion transformer process a noisy image and its conditioning information?
- **Q234** How would you evaluate image quality and adherence to a text prompt separately?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
