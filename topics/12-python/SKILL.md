---
name: study-python
description: "Coach Python and software engineering using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q489–Q559."
---

# Python and software engineering

Use this self-contained category bank for Q489–Q559. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Python fundamentals

**Key idea**  Python names refer to objects. Mutating an object and assigning a new object to a name have different effects.

**Worked example**  Two names refer to the same list. Appending through either name changes the shared list. Reassigning one name leaves the other binding intact.

**Transfer exercise**  Predict the result when a shallow copy contains a list that is later mutated.

- **Q489** How do lists and tuples differ, and when does immutability matter in a real application?
- **Q490** How do a NumPy array and a Python list differ in memory layout and arithmetic behaviour?
- **Q491** Why can a mutable default argument retain data from an earlier function call?
- **Q492** How do assignment, shallow copying and deep copying affect a nested list?
- **Q493** Why does modifying a list inside a Python function affect the caller, while rebinding the parameter does not?
- **Q494** How would you write a function that accepts both extra positional and extra keyword arguments?
- **Q495** How do break, continue and pass affect control flow inside a loop?
- **Q496** How would you rewrite a loop that filters and transforms a list as a list comprehension?
- **Q497** How does a generator preserve its state between calls, and when would you use one instead of a list?
- **Q498** How would you write a decorator that logs elapsed time even when the wrapped function raises an exception?
- **Q499** How would you illustrate encapsulation, abstraction, inheritance and polymorphism using a prediction service?
- **Q500** Which design pattern would you use to let an application switch model providers without changing its calling code?
- **Q501** How does the global interpreter lock affect CPU-bound Python threads in a standard CPython build?
- **Q502** When would you choose multiprocessing over multithreading for an AI workload?
- **Q503** What makes a Python task suitable for asynchronous execution, and when would async add little value?

## NumPy, pandas and data manipulation

**Key idea**  Check array shapes and table grain before transforming data. Predict the row count before joining.

**Worked example**  Two rows on the left match three on the right for the same key. An inner join returns six rows for that key.

**Transfer exercise**  Show how to enforce a many-to-one join and report unexpected duplicate keys.

- **Q504** How would you compute the mean, median and all modes of a list without using Python’s statistics libraries?
- **Q505** How would you use NumPy to calculate each element’s deviation from the array mean?
- **Q506** How would you select rows and columns in a NumPy array using integer indices and Boolean masks?
- **Q507** How would you scale every value in a NumPy array without writing an explicit loop?
- **Q508** How would you count missing values in each column of a pandas DataFrame?
- **Q509** How would you load a CSV in pandas, filter it to a date range and compute a mean for each group?
- **Q510** How would you combine two employee DataFrames and return the ten highest salaries?
- **Q511** How would you check whether a pandas merge unexpectedly multiplied the number of rows?
- **Q512** A five-column matrix contains consecutive integers starting at 1 in row order. How would you find the zero-based coordinates of 13 without scanning the matrix?
- **Q513** How would you write a Python training pipeline that cleans a dataset, fills missing values and fits a baseline model?

## Python coding exercises

**Key idea**  Choose an invariant before optimizing. State what has to be true after each input element.

**Worked example**  For a second distinct maximum, retain the two largest distinct values seen so far. A repeated maximum must not displace the second value.

**Transfer exercise**  Dry-run negative numbers, duplicates and a one-element input. Decide how to report missing results.

- **Q514** How would you find the first character that appears exactly once in a string using linear time?
- **Q515** How would you find the second-largest distinct value in a list in one pass?
- **Q516** How would you generate the first n Fibonacci numbers using constant extra space apart from the output?
- **Q517** How would you remove duplicates from a list of integers while preserving the order of first occurrence?
- **Q518** How would you find duplicate transactions by a specified field without comparing every pair?
- **Q519** How would you find the first occurrence of a target in a sorted array with duplicates in logarithmic time?
- **Q520** How would you sum the integers in an arbitrarily nested list using recursion and no loops?

## Strings, arrays and linked lists

**Key idea**  Make the cost of each pointer move explicit. State which portion of the input has already been solved.

**Worked example**  For a sorted list with negatives, the largest square comes from one end. Fill the output backwards and move only the chosen end.

**Transfer exercise**  Trace the pointer moves on −5, −2, 0, 3 and justify linear time.

- **Q521** How would you find the longest substring that contains no repeated characters?
- **Q522** How would you calculate the length of the longest common subsequence of two strings?
- **Q523** How would you return both the maximum sum and the corresponding contiguous subarray?
- **Q524** How would you square the entries of a sorted array containing negative values and return the squares in sorted order in linear time?
- **Q525** How would you find the longest run of consecutive integers in an unsorted array in expected linear time?
- **Q526** How would you find every distinct triplet of numbers that sums to zero?
- **Q527** How would you find the largest k values in a stream that cannot fit in memory?
- **Q528** How would you maintain the k most frequent error messages in a real-time log stream?
- **Q529** How would you merge k sorted arrays without sorting the combined output again?
- **Q530** How would you merge k sorted linked lists while reusing their existing nodes?
- **Q531** How would you round a list of real numbers to integers so their sum equals the rounded total and the absolute rounding error is minimal?
- **Q532** How would you reverse a singly linked list in place?
- **Q533** How would you reorder a linked list by alternating nodes from the front and back until you reach the middle?
- **Q534** How would you implement both recursive and iterative inorder traversal of a binary tree?

## Graphs, scheduling and dynamic programming

**Key idea**  Define the state and allowed transitions. Look for cycles before relying on an ordering.

**Worked example**  A task depends on B, and B depends on A. No task in that pair can be the first one scheduled.

**Transfer exercise**  Use a three-task dependency graph to contrast topological order with shortest path.

- **Q535** Among the longest root-to-leaf paths in a binary tree, how would you find the largest sum of node values?
- **Q536** How would you preprocess a tree to answer many lowest-common-ancestor queries efficiently?
- **Q537** How would you count islands in a binary grid using both breadth-first and depth-first search?
- **Q538** How would you order dependent jobs and detect whether a dependency cycle makes the schedule impossible?
- **Q539** Given currency pairs and exchange rates, how would you answer conversion queries through intermediate currencies without looping through cycles?
- **Q540** How would you assign overlapping bookings to the fewest possible tennis courts and return each booking’s assigned court?
- **Q541** How would you merge overlapping time intervals and return the remaining disjoint intervals in order?
- **Q542** How would you find the cheapest path from the top left to the bottom right of a cost grid if you can move only right or down?
- **Q543** Given an unlimited supply of each coin denomination, how would you find the fewest coins needed for a target amount?
- **Q544** How would you count distinct combinations of coins that make a target amount without counting different orders twice?
- **Q545** How would you generate every subset of a set of distinct integers?

## APIs and backend services

**Key idea**  Define the caller’s deadline and the operation’s side effects before selecting retries.

**Worked example**  Three attempts of 500 ms each cannot fit inside a one-second user deadline even before backoff.

**Transfer exercise**  Design a response for a job that outlives the request and describe how the caller checks progress.

- **Q546** How would you decide whether an API operation should use GET, POST, PUT, PATCH or DELETE?
- **Q547** How would you choose between FastAPI, Flask and Django for serving an AI model?
- **Q548** How would you wrap a trained scikit-learn model in a Flask prediction service?
- **Q549** How would you build a FastAPI prediction endpoint that rejects malformed requests using Pydantic?
- **Q550** How would you use FastAPI dependency injection to share authentication and model access across endpoints?
- **Q551** When should a long-running inference request move to a background worker?
- **Q552** Three APIs must run in sequence because each needs the previous result. How would you orchestrate them, and where would AI help?
- **Q553** How would you implement an exponential backoff helper in Python with a maximum retry count?
- **Q554** Which API failures should trigger a retry, and how would you prevent retries from exceeding the caller’s deadline?
- **Q555** When would you use a WebSocket rather than server-sent events for a streaming agent interface?
- **Q556** When would you choose webhooks over polling to deliver the result of an asynchronous job?
- **Q557** How would you trace an HTTP 500 response from a model API back to the failing operation?
- **Q558** An API returns a successful status code but incorrect results. How would you isolate the problem?
- **Q559** How would you scale PostgreSQL if a growing number of AI requests caused database latency to rise?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
