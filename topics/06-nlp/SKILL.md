---
name: study-nlp
description: "Coach Natural language processing using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q262–Q300."
---

# Natural language processing

Use this self-contained category bank for Q262–Q300. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Text preparation, classification and embeddings

**Key idea**  Sparse features reward matching words. Dense embeddings can bring different phrases close in meaning.

**Worked example**  A ticket labelled “cannot sign in” may match “login failed” despite little word overlap. An exact error code still needs literal matching.

**Transfer exercise**  Construct a false semantic match and a missed exact match for a support search engine.

- **Q262** When would you use stemming instead of lemmatization, and how could the choice affect your task?
- **Q263** How would you convert raw text into numerical features for a traditional classifier?
- **Q264** How does TF-IDF weight a term that appears in nearly every document?
- **Q265** What is negative sampling, and why does it reduce the cost of Word2Vec training?
- **Q266** How would you use TF-IDF features to predict a continuous value with linear regression?
- **Q267** How would you create training examples for the skip-gram and continuous bag-of-words versions of Word2Vec?
- **Q268** Why does a static embedding give the same word one vector even when it has two meanings?
- **Q269** How would you use BERT to find phrases that have the same meaning but share few words?
- **Q270** How would you compute cosine similarity for two embeddings, and how would you handle a zero vector?
- **Q271** Which approaches would you compare for named entity recognition in a new domain?
- **Q272** How would you extract names, skills and locations from résumés that follow different formats?
- **Q273** How would you recognize duplicate résumés when their formatting or wording changes?
- **Q274** How would you classify call transcripts and evaluate the results for each call type beyond overall accuracy?
- **Q275** How would you build a bigram model that samples the next word according to observed frequencies?
- **Q276** How would you choose the order of an n-gram model when longer contexts are rare?

## Sequence models and transformers

**Key idea**  Tokenization chooses units. The architecture determines how those units share information.

**Worked example**  A causal decoder can use only its prefix when predicting the next token. A bidirectional encoder can use both sides of a masked token.

**Transfer exercise**  Trace which positions may influence the third position in a five-token input under each mask.

- **Q277** How does a recurrent neural network carry information from one step to the next?
- **Q278** How do the gates in LSTMs and GRUs differ, and what do they help the network remember?
- **Q279** How would an encoder–decoder model turn an input sequence into an output of a different length?
- **Q280** Which limitations of recurrent networks motivated the transformer architecture?
- **Q281** How would you choose between an encoder-only model like BERT, a decoder-only model like GPT and an encoder–decoder model like T5?
- **Q282** How does a tokenizer learn its vocabulary from a corpus?
- **Q283** How would you implement byte-pair encoding with a minimum pair frequency and a reversible decoder?
- **Q284** How would you use a trie to find the longest matching token at each position in a string?

## Attention and transformer architecture

**Key idea**  Queries look for keys. The resulting weights mix values. Check the shape of the score matrix first.

**Worked example**  Three queries and five keys yield fifteen scores in one head. Normalizing each row gives a mixture over five values.

**Transfer exercise**  Mask two keys, draw one valid row of probabilities and compute a weighted sum.

- **Q285** How are query, key and value vectors computed from the input to an attention layer?
- **Q286** Why are attention scores divided by the square root of the key dimension?
- **Q287** Where do the queries, keys and values come from in self-attention and in cross-attention?
- **Q288** How would you implement multi-head attention and verify the shape of every intermediate tensor?
- **Q289** How would you test that a causal attention mask prevents a token from seeing future positions?
- **Q290** Why stack several transformer blocks instead of putting more attention heads into a single block?
- **Q291** Where would you add residual connections in a transformer, and why?
- **Q292** What changes when normalization is applied before a transformer sublayer instead of after it?
- **Q293** How do RoPE and ALiBi encode the distance between tokens?
- **Q294** How much time and memory does standard self-attention require as the sequence length grows?
- **Q295** How do grouped-query attention and multi-head latent attention reduce the cost of cached attention?
- **Q296** What information can sparse attention lose compared with full attention?
- **Q297** What happens to an input token as it passes through a Llama decoder block?
- **Q298** How do the training objectives of BERT and GPT affect which tokens each model can attend to?
- **Q299** Where do mixture-of-experts layers fit in a transformer, and how does the router choose which experts process each token?
- **Q300** How would you implement a transformer decoder from scratch and test it on a short sequence?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
