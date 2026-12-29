---
name: practice-detection
description: "Coach Image classification, detection and segmentation using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q235–Q250."
---

# Image classification, detection and segmentation

Stay within Q235–Q250 unless the learner requests a related exercise. Locate a requested ID exactly. When given only this file, use the embedded bank. If a requested ID is outside this file, ask for the matching tutor or question text. Keep teaching notes hidden until an attempt or a request for instruction.

## Questions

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

## Teaching notes

**Key idea**  Classification labels an image, detection locates instances and segmentation labels pixels.

**Worked example**  Two boxes each cover 100 pixels and share 40. Their union is 160 pixels, giving an IoU of 0.25.

**Transfer exercise**  Explain how raising the matching threshold changes a crowded-scene evaluation.

Use these notes for the matching concept. Adapt the example to the current question and check the learner's own reasoning before revealing the explanation.

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
