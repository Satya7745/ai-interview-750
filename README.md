<p align="center">
  <a href="topics/09-rag/03-rag-eval/README.md#q401">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="downloads/cover-dark.svg">
      <img src="downloads/cover.svg" alt="AI Interview 750 · 2026 research for 2027 interviews" width="100%">
    </picture>
  </a>
</p>

<h1 align="center">AI Interview 750</h1>

<p align="center">
  <b>750 interview questions for 2027</b> across machine learning, data science and AI engineering.<br>
  Study directly on GitHub or copy one topic’s tutor into an AI chat. Built by <a href="https://github.com/Satya7745">Satya Vijay</a>.
</p>

<p align="center">
  <b><a href="topics/">Browse 61 topics</a></b> ·
  <b><a href="paths/">Pick a role</a></b> ·
  <b><a href="paths/all-750/">All 750 in 30 days</a></b> ·
  <b><a href="downloads/questions.pdf">PDF</a></b> ·
  <b><a href="https://github.com/Satya7745/ai-interview-750/raw/refs/heads/main/downloads/questions.docx">Word</a></b>
</p>

<p align="center">
  <a href="https://github.com/Satya7745/ai-interview-750/actions/workflows/check.yml"><img src="https://github.com/Satya7745/ai-interview-750/actions/workflows/check.yml/badge.svg?branch=main" alt="Question bank check"></a>
</p>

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

## Question bank

Each category opens into topic folders. The question pages preserve the original numbering. Category pages add optional lessons, examples and exercises.

| Category | Questions | Count | Tutor |
| --- | --- | --- | --- |
| <img src="downloads/tile-1.svg" width="12" height="12" alt=""> [Machine learning](topics/01-machine-learning/) | Q001–Q085 | 85 | [Copy](topics/01-machine-learning/SKILL.md) |
| <img src="downloads/tile-2.svg" width="12" height="12" alt=""> [Data science](topics/02-data-science/) | Q086–Q189 | 104 | [Copy](topics/02-data-science/SKILL.md) |
| <img src="downloads/tile-3.svg" width="12" height="12" alt=""> [Mathematics for machine learning](topics/03-math/) | Q190–Q199 | 10 | [Copy](topics/03-math/SKILL.md) |
| <img src="downloads/tile-4.svg" width="12" height="12" alt=""> [Deep learning](topics/04-deep-learning/) | Q200–Q234 | 35 | [Copy](topics/04-deep-learning/SKILL.md) |
| <img src="downloads/tile-5.svg" width="12" height="12" alt=""> [Computer vision and multimodal AI](topics/05-computer-vision/) | Q235–Q261 | 27 | [Copy](topics/05-computer-vision/SKILL.md) |
| <img src="downloads/tile-6.svg" width="12" height="12" alt=""> [Natural language processing](topics/06-nlp/) | Q262–Q300 | 39 | [Copy](topics/06-nlp/SKILL.md) |
| <img src="downloads/tile-1.svg" width="12" height="12" alt=""> [Generative AI and large language models](topics/07-generative-ai/) | Q301–Q340 | 40 | [Copy](topics/07-generative-ai/SKILL.md) |
| <img src="downloads/tile-2.svg" width="12" height="12" alt=""> [Reinforcement learning](topics/08-reinforcement-learning/) | Q341–Q363 | 23 | [Copy](topics/08-reinforcement-learning/SKILL.md) |
| <img src="downloads/tile-3.svg" width="12" height="12" alt=""> [Retrieval-augmented generation](topics/09-rag/) | Q364–Q413 | 50 | [Copy](topics/09-rag/SKILL.md) |
| <img src="downloads/tile-4.svg" width="12" height="12" alt=""> [Agentic AI](topics/10-agentic-ai/) | Q414–Q458 | 45 | [Copy](topics/10-agentic-ai/SKILL.md) |
| <img src="downloads/tile-5.svg" width="12" height="12" alt=""> [AI evaluation, security and governance](topics/11-ai-evaluation/) | Q459–Q488 | 30 | [Copy](topics/11-ai-evaluation/SKILL.md) |
| <img src="downloads/tile-6.svg" width="12" height="12" alt=""> [Python and software engineering](topics/12-python/) | Q489–Q559 | 71 | [Copy](topics/12-python/SKILL.md) |
| <img src="downloads/tile-1.svg" width="12" height="12" alt=""> [SQL and data engineering](topics/13-sql-data-engineering/) | Q560–Q626 | 67 | [Copy](topics/13-sql-data-engineering/SKILL.md) |
| <img src="downloads/tile-2.svg" width="12" height="12" alt=""> [MLOps and cloud platforms](topics/14-mlops/) | Q627–Q670 | 44 | [Copy](topics/14-mlops/SKILL.md) |
| <img src="downloads/tile-3.svg" width="12" height="12" alt=""> [Model inference and AI infrastructure](topics/15-inference/) | Q671–Q707 | 37 | [Copy](topics/15-inference/SKILL.md) |
| <img src="downloads/tile-4.svg" width="12" height="12" alt=""> [AI system design](topics/16-system-design/) | Q708–Q726 | 19 | [Copy](topics/16-system-design/SKILL.md) |
| <img src="downloads/tile-5.svg" width="12" height="12" alt=""> [Projects, research and forward-deployed engineering](topics/17-projects/) | Q727–Q750 | 24 | [Copy](topics/17-projects/SKILL.md) |

<details>
<summary>All 61 topics</summary>

**Machine learning**

- [Learning methods and model selection](topics/01-machine-learning/01-model-selection/)
- [Model validation and tuning](topics/01-machine-learning/02-validation/)
- [Features and model interpretation](topics/01-machine-learning/03-features/)
- [Linear and logistic regression](topics/01-machine-learning/04-regression/)
- [Decision trees and ensembles](topics/01-machine-learning/05-trees/)
- [Support vectors, nearest neighbours and Naive Bayes](topics/01-machine-learning/06-classifiers/)
- [Clustering and dimensionality reduction](topics/01-machine-learning/07-clustering/)
- [Evaluation, class imbalance and model errors](topics/01-machine-learning/08-metrics/)

**Data science**

- [Data exploration, cleaning and feature engineering](topics/02-data-science/01-data-quality/)
- [Probability and statistics](topics/02-data-science/02-probability/)
- [Probability puzzles and statistical inference](topics/02-data-science/03-inference/)
- [Experiments and causal inference](topics/02-data-science/04-experiments/)
- [Product analytics and business cases](topics/02-data-science/05-product/)
- [Time series, demand forecasting and anomaly detection](topics/02-data-science/06-forecasting/)
- [Recommendation systems and ranking](topics/02-data-science/07-ranking/)

**Mathematics for machine learning**

- [Linear algebra and matrix calculus](topics/03-math/01-linear-algebra/)

**Deep learning**

- [Neural networks and optimization](topics/04-deep-learning/01-optimization/)
- [Training stability and normalization](topics/04-deep-learning/02-training-stability/)
- [Generative models and image synthesis](topics/04-deep-learning/03-generative-models/)

**Computer vision and multimodal AI**

- [Image classification, detection and segmentation](topics/05-computer-vision/01-detection/)
- [Vision transformers and multimodal systems](topics/05-computer-vision/02-multimodal/)

**Natural language processing**

- [Text preparation, classification and embeddings](topics/06-nlp/01-embeddings/)
- [Sequence models and transformers](topics/06-nlp/02-sequences/)
- [Attention and transformer architecture](topics/06-nlp/03-attention/)

**Generative AI and large language models**

- [Pretraining and token generation](topics/07-generative-ai/01-pretraining/)
- [Prompt design and model behaviour](topics/07-generative-ai/02-prompting/)
- [Fine-tuning and synthetic data](topics/07-generative-ai/03-fine-tuning/)
- [Post-training and preference learning](topics/07-generative-ai/04-preferences/)

**Reinforcement learning**

- [States, actions, rewards and exploration](topics/08-reinforcement-learning/01-rl-basics/)
- [Policy optimization for language models and agents](topics/08-reinforcement-learning/02-policy-learning/)

**Retrieval-augmented generation**

- [Document ingestion and indexing](topics/09-rag/01-ingestion/)
- [Vector search, ranking and query planning](topics/09-rag/02-retrieval/)
- [Retrieval failures and answer quality](topics/09-rag/03-rag-eval/)

**Agentic AI**

- [Agent design, tool use and orchestration](topics/10-agentic-ai/01-agent-loop/)
- [Function calling and multi-agent systems](topics/10-agentic-ai/02-tools/)
- [State and memory](topics/10-agentic-ai/03-memory/)
- [Failure recovery and human oversight](topics/10-agentic-ai/04-recovery/)
- [Model Context Protocol and agent communication](topics/10-agentic-ai/05-mcp/)

**AI evaluation, security and governance**

- [Testing model and agent behaviour](topics/11-ai-evaluation/01-evaluation/)
- [Security, privacy and responsible AI](topics/11-ai-evaluation/02-responsible-ai/)

**Python and software engineering**

- [Python fundamentals](topics/12-python/01-python/)
- [NumPy, pandas and data manipulation](topics/12-python/02-dataframes/)
- [Python coding exercises](topics/12-python/03-coding/)
- [Strings, arrays and linked lists](topics/12-python/04-arrays/)
- [Graphs, scheduling and dynamic programming](topics/12-python/05-graphs/)
- [APIs and backend services](topics/12-python/06-apis/)

**SQL and data engineering**

- [SQL queries and analytics](topics/13-sql-data-engineering/01-queries/)
- [Window functions and business metrics](topics/13-sql-data-engineering/02-windows/)
- [Data models and pipelines](topics/13-sql-data-engineering/03-pipelines/)
- [Spark and Databricks](topics/13-sql-data-engineering/04-spark/)
- [Streaming and event processing](topics/13-sql-data-engineering/05-streaming/)

**MLOps and cloud platforms**

- [Reproducible training and model releases](topics/14-mlops/01-releases/)
- [Features, monitoring and drift](topics/14-mlops/02-monitoring/)
- [Azure, AWS, Google Cloud and Databricks](topics/14-mlops/03-cloud/)

**Model inference and AI infrastructure**

- [GPU memory, quantization and distributed training](topics/15-inference/01-gpu/)
- [LLM serving, latency and throughput](topics/15-inference/02-serving/)
- [Serving capacity and performance tests](topics/15-inference/03-capacity/)

**AI system design**

- [Applied AI systems](topics/16-system-design/01-systems/)
- [Chat services and shared infrastructure](topics/16-system-design/02-infrastructure/)

**Projects, research and forward-deployed engineering**

- [Project decisions and research](topics/17-projects/01-projects/)
- [Customers, collaboration and ownership](topics/17-projects/02-customers/)

</details>

## Choose a study path

Each seven-day track has four questions per day and a self-contained tutor. For a complete first pass, use the [30-day route](paths/all-750/) with five rounds of five questions per day.

| Seven-day track | Outcome | Tutor |
| --- | --- | --- |
| [AI engineer](paths/ai-engineer/) | Build and evaluate an assistant that can answer from documents and take a safe action. | [Copy](paths/ai-engineer/SKILL.md) |
| [Machine learning engineer](paths/ml-engineer/) | Turn a prediction target into a tested, monitored service. | [Copy](paths/ml-engineer/SKILL.md) |
| [Data scientist](paths/data-scientist/) | Investigate a product decision and defend it with statistics, SQL and evidence. | [Copy](paths/data-scientist/SKILL.md) |
| [Applied scientist](paths/applied-scientist/) | Move from mathematical assumptions to a reproducible experiment. | [Copy](paths/applied-scientist/SKILL.md) |
| [Forward-deployed AI engineer](paths/forward-deployed/) | Turn an ambiguous customer request into a reliable pilot with clear acceptance criteria. | [Copy](paths/forward-deployed/SKILL.md) |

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

## Where the questions came from

The [research notes](RESEARCH.md) link candidate reports from every month of 2026, plus examples from LinkedIn, LeetCode, Reddit and other communities. The collection combines reworded questions and practice exercises based on reported topics. Research closed on **29 December 2026**. Individual prompts may differ from what an interviewer asked.

[Read the sources](RESEARCH.md) · [Improve a question](CONTRIBUTING.md) · [Report an issue](https://github.com/Satya7745/ai-interview-750/issues/new/choose)

If a question helped you explain a difficult idea, share its direct link with a friend or star the repository to find it again.
