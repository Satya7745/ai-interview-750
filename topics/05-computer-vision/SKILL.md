---
name: study-computer-vision
description: "Coach Computer vision and multimodal AI using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q235–Q261."
---

# Computer vision and multimodal AI

Use this self-contained category bank for Q235–Q261. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Image classification, detection and segmentation

**Key idea**  Classification labels an image, detection locates instances and segmentation labels pixels.

**Worked example**  Two boxes each cover 100 pixels and share 40. Their union is 160 pixels, giving an IoU of 0.25.

**Transfer exercise**  Explain how raising the matching threshold changes a crowded-scene evaluation.

- **Q235** Why would you choose a convolutional network over a fully connected network for an image?
- **Q236** How do stride and padding affect the size of a convolution’s output?
- **Q237** How do gradients pass through a max-pooling layer when it has no trainable weights?
- **Q238** Which image augmentations would preserve the label in your application, and which could change it?
- **Q239** How would you detect edges in an image using OpenCV?
- **Q240** How would you detect litter on a street when some of it is hidden in tree shadows?
- **Q241** When is a Siamese network more useful than a standard image classifier?
- **Q242** How would you choose a real-time detector for a device with limited memory and compute?
- **Q243** How does a YOLO detector turn image features into candidate boxes and class scores?
- **Q244** Why might several bounding boxes describe the same object, and how does non-maximum suppression resolve that?
- **Q245** How would you compute the intersection over union of two boxes that might be disjoint, nested or touching?
- **Q246** How would you match predictions to ground truth and calculate average precision for each object class?
- **Q247** How would you assemble training data for an object detector when a few classes dominate the dataset?
- **Q248** How would you use a promptable segmentation model to track an object across video frames?
- **Q249** Given two images of equal size, how would you find the smallest rectangle containing every pixel that changed?
- **Q250** When is a point a better output than a bounding box for a vision-language model?

## Vision transformers and multimodal systems

**Key idea**  Count visual tokens before budgeting compute. Alignment connects representations across modalities.

**Worked example**  A 224 × 224 image split into non-overlapping 16 × 16 patches yields 196 patch tokens before special tokens.

**Transfer exercise**  Double both image dimensions and compare token count and full attention score count.

- **Q251** How does a vision transformer represent an image differently from a convolutional network?
- **Q252** How does the image encoder work in a two-tower image–text model?
- **Q253** What change would you make to improve CLIP, and how would you test it?
- **Q254** How would you build and validate a dataset of paired images, videos and text?
- **Q255** With a fixed budget, how would you measure the quality of multilingual image, question and answer triples?
- **Q256** How would you turn a video into a sequence of inputs for a multimodal language model?
- **Q257** How does multimodal rotary position encoding represent time and spatial position?
- **Q258** When would you choose a general vision-language model over a specialized model for your domain?
- **Q259** Why might a vision-language model describe an object that is absent from an image?
- **Q260** How would you compare post-training, retrieval and explicit checks as ways to reduce visual hallucinations?
- **Q261** How would you design a multimodal language model, and when would a diffusion transformer be a poor fit?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
