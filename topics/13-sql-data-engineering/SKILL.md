---
name: study-sql-data-engineering
description: "Coach SQL and data engineering using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q560–Q626."
---

# SQL and data engineering

Use this self-contained category bank for Q560–Q626. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## SQL queries and analytics

**Key idea**  State what one output row represents. Check NULLs, duplicate keys and unmatched rows with a tiny table.

**Worked example**  A left join keeps a department with no staff. Counting the matched staff ID gives zero while counting rows gives one.

**Transfer exercise**  Predict the result of moving a staff filter from the join condition into WHERE.

- **Q560** How would an inner join and a left join handle unmatched rows and duplicate keys?
- **Q561** What difference does UNION ALL make compared with UNION when two inputs contain duplicates?
- **Q562** Which conditions belong in WHERE and which belong in HAVING in an aggregate query?
- **Q563** When would you use a window function instead of GROUP BY?
- **Q564** How would you compare the execution plans for a join and a subquery that produce the same result?
- **Q565** How would you find email addresses that occur more than once in a customer table?
- **Q566** How do COUNT(*) and COUNT(column) differ when the column contains null values?
- **Q567** How would you retain only the latest record for each user if two updates can share a timestamp?
- **Q568** How would you number messages within each conversation as new rows arrive without scanning the full chat history?
- **Q569** If several missing days of messages arrive late, how would you repair the numbering of messages already processed?
- **Q570** How would you return the average mark for each department, including those with no students, from student and department tables?
- **Q571** How would you count distinct attendees for every event if an attendance table can contain duplicate scans?
- **Q572** How would you return every employee earning more than the company-wide average?
- **Q573** How would you find all employees tied for the highest salary in each department?

## Window functions and business metrics

**Key idea**  A window preserves rows. Its partition, ordering and frame determine which rows contribute.

**Worked example**  Scores 9, 9 and 7 get ranks 1, 1, 3 but dense ranks 1, 1, 2. Decide whether the problem wants rows or distinct scores.

**Transfer exercise**  Write a query for the second distinct salary and test it on a department with one salary.

- **Q574** How would you return the second-highest distinct salary per department, and how would ties affect RANK and DENSE_RANK?
- **Q575** How would you calculate month-over-month growth in order count when some months have no orders?
- **Q576** How would you identify each user’s longest streak of consecutive login dates?
- **Q577** From an activity log, how would you return one row per user per day with a count for each action?
- **Q578** How would you count distinct viewers, commenters and people who liked each post by day?
- **Q579** How would you calculate a rolling seven-day active user count without double-counting people who return on several days?
- **Q580** From daily user events, how would you flag cohorts whose seven-day retention fell by more than 10% relative to the previous week?
- **Q581** How would you calculate total advertising spend for a campaign between two dates?
- **Q582** How would you compare conversion rates in two cities while keeping clicks that never converted in the denominator?
- **Q583** How would you find the ten titles with the highest viewing completion rates among users who signed up last quarter, counting only first views?
- **Q584** How would you rank restaurants by completed order volume without counting duplicate delivery records?
- **Q585** How would you calculate daily revenue and a running revenue total for each business unit?
- **Q586** A query slows down as the events table grows. How would you identify the most expensive part of the execution plan?
- **Q587** What does EXPLAIN ANALYZE reveal that a plain EXPLAIN plan cannot?

## Data models and pipelines

**Key idea**  Choose a stable grain, a key and an update rule. Replaying the same input should have a predictable result.

**Worked example**  Appending a retried daily batch duplicates revenue. A merge on a stable event key can make the repeat harmless.

**Transfer exercise**  Handle a corrected order amount and a deleted order without losing the historical audit trail.

- **Q588** Which fact and dimension tables would you build to analyse daily engagement with short videos?
- **Q589** How would you choose between a star schema and a snowflake schema for an analytics warehouse?
- **Q590** How would you preserve the history of changes to a customer’s attributes using slowly changing dimensions?
- **Q591** How do a data lake, a warehouse and a lakehouse differ in how they store and serve data?
- **Q592** When would you store an AI application’s input data in object storage instead of a SQL database?
- **Q593** When would you transform data before loading it, and when would you transform it after loading?
- **Q594** How would you resolve ambiguous event definitions before building a pipeline that calculates business metrics?
- **Q595** When would you replace a batch import with event-driven incremental ingestion?
- **Q596** How would you use change data capture to keep a downstream table current as source rows change or disappear?
- **Q597** How would you make an ingestion job safe to rerun after a partial failure?
- **Q598** How would you backfill a feature table without corrupting features that production models are already reading?
- **Q599** How would you build a reusable Python framework for validating data across multiple pipelines?
- **Q600** How would you verify a generated SQL script when the agent’s choice of source tables is difficult to inspect?
- **Q601** How would you orchestrate dependent ingestion and transformation steps in Azure Data Factory?
- **Q602** How does an Airflow task graph differ from the execution graph Spark builds for a job?
- **Q603** How would you schedule a daily sales pipeline in Airflow so that only failed steps need to run again?
- **Q604** How would you send one alert after n consecutive pipeline failures and reset the count after a success?

## Spark and Databricks

**Key idea**  Look for the operation that moves records between workers. Compare task sizes before adding hardware.

**Worked example**  One key owns half the data. A hash partition on that key sends half the workload to one partition.

**Transfer exercise**  Sketch a two-stage aggregation for the hot key and explain how to preserve the total.

- **Q605** How do the Spark driver and executors divide work across jobs, stages and tasks?
- **Q606** Why can a wide Spark transformation trigger a shuffle while a narrow transformation can run within each partition?
- **Q607** How do lazy evaluation and persistence affect repeated actions on the same Spark DataFrame?
- **Q608** How would you size a Spark cluster for 100 GB of input, and what else would you need to know before choosing the number of workers?
- **Q609** How would you use PySpark to compute grouped totals while retaining each row’s rank within its group?
- **Q610** When would Spark choose a broadcast hash join instead of a broadcast nested-loop join?
- **Q611** How would you diagnose a skewed PySpark join when one task takes much longer than the rest?
- **Q612** Which signals in the Spark UI would help you trace an executor out-of-memory error?
- **Q613** Why do thousands of small files slow down a Databricks job, and how would you fix the problem?
- **Q614** How would you handle a new source column in a Delta Lake table without breaking existing readers?
- **Q615** What could go wrong if you run VACUUM on a Delta table with an aggressive retention period?
- **Q616** How would you decide between Apache Iceberg and Delta Lake for a shared data platform?

## Streaming and event processing

**Key idea**  Distinguish when something happened from when the system saw it. Decide when late data stops changing results.

**Worked example**  An event generated at 10:59 arrives at 11:03. Its event-time window is the earlier hour even if processing happens later.

**Transfer exercise**  Choose a lateness policy for a live dashboard and a separate policy for billing.

- **Q617** How would you build a real-time ingestion pipeline using Event Hubs, Databricks and Delta Lake?
- **Q618** What causes Kafka consumer lag to grow even when incoming traffic stays constant?
- **Q619** Why might a consumer group leave some Kafka partitions unread?
- **Q620** How would you connect Flink to Kafka and decide when a processing window should close?
- **Q621** How would you represent event time and processing time when a record can arrive late?
- **Q622** How would you use a watermark to limit streaming state while still handling late events?
- **Q623** If a streaming job has a ten-second deadline, how would you separate source delays from slow processing?
- **Q624** How would you recover a large backlog of corrupt records from a dead-letter queue without duplicating valid output?
- **Q625** A streaming job writes to two destinations. How would you keep their records consistent if one write fails?
- **Q626** How would you verify exactly-once processing after a stateful streaming job restarts?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
