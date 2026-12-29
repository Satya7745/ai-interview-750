![AI Interview 750 · 2026 research for 2027 interviews](downloads/cover.svg)

# AI Interview 750

**750 interview questions for 2027** across machine learning, data science and AI engineering. Study directly on GitHub or copy one topic’s tutor into an AI chat. Built by [Satya Vijay](https://github.com/Satya7745).

**[Browse 61 topics](topics/)** · **[Pick a role](paths/)** · **[All 750 in 30 days](paths/all-750/)** · **[PDF](downloads/questions.pdf)** · **[Word](https://github.com/Satya7745/ai-interview-750/raw/refs/heads/main/downloads/questions.docx)**

## Try one now

> **[Q401 · Retrieval failures](topics/09-rag/03-rag-eval/README.md#q401)**
>
> The right document is indexed but never appears in the results. How would you isolate the failing stage?

Take 60 seconds. Explain which evidence you would check first.

<details>
<summary>Check your reasoning and try the follow-up</summary>

Trace one failed query. Confirm the right chunk and version exist in the index. Using the same identity as the caller, check permissions and metadata filters. Inspect the candidates before the reranker, then compare them with the final list. If the chunk never entered the candidate set, compare exact and approximate search using the same embeddings. If it vanished later, inspect the ranking scores and cutoffs.

**Memory cue** · Find the first place the evidence disappears.

**Change one fact** · [The passage is already in the prompt, but the answer is wrong. What changes in your diagnosis?](topics/09-rag/03-rag-eval/README.md#q402)

</details>

## Turn a folder into a tutor

1. Open a [topic](topics/), a [category](#question-bank) or a [role](paths/). Select **SKILL.md**, then use GitHub’s **Copy raw file** button.
2. Paste the file into your preferred AI chat. Add a request like the one below. The [retrieval tutor](topics/09-rag/03-rag-eval/SKILL.md) includes the exact questions for this example.
3. Answer without notes. Ask for a checkpoint at the end and paste it into your next session to review weak areas.

```text
Mock interview me on Q401–Q403. Ask one question at a time.
Hold feedback until the end. Then teach the concept I missed
with one example and test me again under a different constraint.
```

**Using a coding agent?** Open the repository and point it at [the main tutor](SKILL.md). Try `Use SKILL.md to teach topics/10-agentic-ai/04-recovery` or `Run day 3 of paths/ai-engineer`. The main tutor routes by path, ID or concept. It needs file or web access for the full bank. A topic, category or seven-day role tutor contains its own questions and works when pasted alone.

**Prefer to practise offline?** Open the [one-file practice deck](downloads/practice.html), select **Download raw file**, then open the saved HTML file in your browser. Search by ID or keyword, try a question, reveal a topic lesson, then rate your recall. The deck schedules reviews in 1, 2, 4 or 7 days. Export your progress before switching devices. No account, server or API key is needed for self-study.

## Choose a study path

Each seven-day track has four questions per day and a self-contained tutor. For a complete first pass, use the [30-day route](paths/all-750/) with five rounds of five questions per day.

| Seven-day track | Outcome | Tutor |
| --- | --- | --- |
| [AI engineer](paths/ai-engineer/) | Build and evaluate an assistant that can answer from documents and take a safe action. | [Copy](paths/ai-engineer/SKILL.md) |
| [Machine learning engineer](paths/ml-engineer/) | Turn a prediction target into a tested, monitored service. | [Copy](paths/ml-engineer/SKILL.md) |
| [Data scientist](paths/data-scientist/) | Investigate a product decision and defend it with statistics, SQL and evidence. | [Copy](paths/data-scientist/SKILL.md) |
| [Applied scientist](paths/applied-scientist/) | Move from mathematical assumptions to a reproducible experiment. | [Copy](paths/applied-scientist/SKILL.md) |
| [Forward-deployed AI engineer](paths/forward-deployed/) | Turn an ambiguous customer request into a reliable pilot with clear acceptance criteria. | [Copy](paths/forward-deployed/SKILL.md) |

## Question bank

Each category opens into topic folders. The question pages preserve the original numbering. Category pages add optional lessons, examples and exercises.

| Questions | Category | Count | Tutor |
| --- | --- | --- | --- |
| Q001–Q085 | [Machine learning](topics/01-machine-learning/) | 85 | [Copy](topics/01-machine-learning/SKILL.md) |
| Q086–Q189 | [Data science](topics/02-data-science/) | 104 | [Copy](topics/02-data-science/SKILL.md) |
| Q190–Q199 | [Mathematics for machine learning](topics/03-math/) | 10 | [Copy](topics/03-math/SKILL.md) |
| Q200–Q234 | [Deep learning](topics/04-deep-learning/) | 35 | [Copy](topics/04-deep-learning/SKILL.md) |
| Q235–Q261 | [Computer vision and multimodal AI](topics/05-computer-vision/) | 27 | [Copy](topics/05-computer-vision/SKILL.md) |
| Q262–Q300 | [Natural language processing](topics/06-nlp/) | 39 | [Copy](topics/06-nlp/SKILL.md) |
| Q301–Q340 | [Generative AI and large language models](topics/07-generative-ai/) | 40 | [Copy](topics/07-generative-ai/SKILL.md) |
| Q341–Q363 | [Reinforcement learning](topics/08-reinforcement-learning/) | 23 | [Copy](topics/08-reinforcement-learning/SKILL.md) |
| Q364–Q413 | [Retrieval-augmented generation](topics/09-rag/) | 50 | [Copy](topics/09-rag/SKILL.md) |
| Q414–Q458 | [Agentic AI](topics/10-agentic-ai/) | 45 | [Copy](topics/10-agentic-ai/SKILL.md) |
| Q459–Q488 | [AI evaluation, security and governance](topics/11-ai-evaluation/) | 30 | [Copy](topics/11-ai-evaluation/SKILL.md) |
| Q489–Q559 | [Python and software engineering](topics/12-python/) | 71 | [Copy](topics/12-python/SKILL.md) |
| Q560–Q626 | [SQL and data engineering](topics/13-sql-data-engineering/) | 67 | [Copy](topics/13-sql-data-engineering/SKILL.md) |
| Q627–Q670 | [MLOps and cloud platforms](topics/14-mlops/) | 44 | [Copy](topics/14-mlops/SKILL.md) |
| Q671–Q707 | [Model inference and AI infrastructure](topics/15-inference/) | 37 | [Copy](topics/15-inference/SKILL.md) |
| Q708–Q726 | [AI system design](topics/16-system-design/) | 19 | [Copy](topics/16-system-design/SKILL.md) |
| Q727–Q750 | [Projects, research and forward-deployed engineering](topics/17-projects/) | 24 | [Copy](topics/17-projects/SKILL.md) |

## Where the questions came from

The [research notes](RESEARCH.md) link candidate reports from every month of 2026, plus examples from LinkedIn, LeetCode, Reddit and other communities. The collection combines reworded questions and practice exercises based on reported topics. Research closed on **29 December 2026**. Individual prompts may differ from what an interviewer asked.

[Read the sources](RESEARCH.md) · [Improve a question](CONTRIBUTING.md) · [Report an issue](https://github.com/Satya7745/ai-interview-750/issues/new)

If a question helped you explain a difficult idea, share its direct link with a friend or star the repository to find it again.
