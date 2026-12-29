[Home](../../) · [All topics](../) · [Copy category tutor](SKILL.md)

# Natural language processing

**39 questions** · Q262–Q300 · 3 topics

| Questions | Topic | Tutor |
| --- | --- | --- |
| Q262–Q276 | [Text preparation, classification and embeddings](01-embeddings/) | [SKILL.md](01-embeddings/SKILL.md) |
| Q277–Q284 | [Sequence models and transformers](02-sequences/) | [SKILL.md](02-sequences/SKILL.md) |
| Q285–Q300 | [Attention and transformer architecture](03-attention/) | [SKILL.md](03-attention/SKILL.md) |

## Study notes

Try the questions from memory first. Open a note for an example and a fresh exercise.

<details>
<summary>Text preparation, classification and embeddings</summary>

**Key idea**  Sparse features reward matching words. Dense embeddings can bring different phrases close in meaning.

**Worked example**  A ticket labelled “cannot sign in” may match “login failed” despite little word overlap. An exact error code still needs literal matching.

**Transfer exercise**  Construct a false semantic match and a missed exact match for a support search engine.

[Try Q262–Q276](01-embeddings/)

</details>

<details>
<summary>Sequence models and transformers</summary>

**Key idea**  Tokenization chooses units. The architecture determines how those units share information.

**Worked example**  A causal decoder can use only its prefix when predicting the next token. A bidirectional encoder can use both sides of a masked token.

**Transfer exercise**  Trace which positions may influence the third position in a five-token input under each mask.

[Try Q277–Q284](02-sequences/)

</details>

<details>
<summary>Attention and transformer architecture</summary>

**Key idea**  Queries look for keys. The resulting weights mix values. Check the shape of the score matrix first.

**Worked example**  Three queries and five keys yield fifteen scores in one head. Normalizing each row gives a mixture over five values.

**Transfer exercise**  Mask two keys, draw one valid row of probabilities and compute a weighted sum.

[Try Q285–Q300](03-attention/)

</details>
