---
name: study-data-science
description: "Coach Data science using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q086–Q189."
---

# Data science

Use this self-contained category bank for Q086–Q189. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Data exploration, cleaning and feature engineering

**Key idea**  Trace each feature back to the moment it became available. Separate missingness, error and genuine extremes.

**Worked example**  A refund timestamp recorded after cancellation predicts churn perfectly in a historical table. It is unavailable at prediction time.

**Transfer exercise**  Sketch a safe snapshot for predicting churn on Monday and give one rule for late records.

- **Q086** What would you check first in an unfamiliar dataset, and how would you write that analysis in Python?
- **Q087** When a feature contains extreme values, how do you decide which to keep, transform or remove?
- **Q088** How would you write code to detect and replace outliers without learning thresholds from test data?
- **Q089** When can dropping rows with missing values bias a model?
- **Q090** How would you choose an imputation method for numerical and categorical features?
- **Q091** What should a real-time prediction service do when a required field is missing?
- **Q092** What problems can integer labels introduce when a categorical feature has no natural order?
- **Q093** How would you encode a feature with hundreds of categories if one-hot encoding made the dataset too wide?
- **Q094** How would you handle a feature that is usually zero but occasionally takes very large monetary values?
- **Q095** Which features would you standardize before model training, and when would scaling make little difference?
- **Q096** What does fixing random_state in a train–test split guarantee, and what can still change?
- **Q097** How would you build a scikit-learn pipeline that applies the same transformations in training and production?
- **Q098** How can a feature leak information about the target even when the target column is excluded?
- **Q099** Which five features would you create to predict whether a subscriber will cancel?
- **Q100** How would you prepare images, text and numerical fields for use in a single prediction model?
- **Q101** What data quality issue have you encountered in production, and how did you trace it to its source?
- **Q102** How would you choose a chart in Power BI to communicate the pattern that matters to a decision-maker?
- **Q103** How would you use a correlation matrix to investigate relationships among features without assuming causation?

## Probability and statistics

**Key idea**  Conditioning changes the denominator. Work with counts before you reach for a formula.

**Worked example**  In 1,000 cases, 10 are positive. If 9 positives and 90 negatives trigger an alert, only 9 of 99 alerts are correct.

**Transfer exercise**  Double the prevalence and hold the detector’s rates fixed. Predict what happens to alert precision.

- **Q104** What is a random variable, and how does it differ from the value you observe?
- **Q105** When would the median and interquartile range describe a dataset better than the mean and standard deviation?
- **Q106** How do covariance and correlation differ when you change the units of one variable?
- **Q107** Can two variables have zero correlation and still be dependent, and what example demonstrates it?
- **Q108** How would you derive the expected value and variance of the sum of two dependent random variables?
- **Q109** How would you generate two standard normal variables with a specified correlation?
- **Q110** How would you derive the maximum likelihood estimates of the mean and variance of a normal distribution?
- **Q111** Why is the usual maximum likelihood estimate of a normal population’s variance biased in small samples?
- **Q112** Given a joint probability density, how would you obtain the conditional density of one variable given the other?
- **Q113** Only 1% of transactions are fraudulent. A detector flags 90% of fraud and 5% of legitimate transactions. What fraction of its alerts are true fraud?
- **Q114** What properties define a normal distribution, and how would you check whether they fit your data?
- **Q115** When would you use a Student’s t-distribution instead of a normal distribution?
- **Q116** What does the central limit theorem say about sample means, and under what conditions does it apply?

## Probability puzzles and statistical inference

**Key idea**  Name the sample space or null model before doing arithmetic. A p-value describes data under that model.

**Worked example**  In a fair two-toss experiment, three outcomes contain a head. Only one contains two heads.

**Transfer exercise**  Compare being told that at least one toss was heads with being told that the first was heads.

- **Q117** If the first card drawn from a standard deck is an ace, what is the probability that the next card is also an ace without replacement?
- **Q118** How would you generate a fair binary outcome from independent tosses of a coin with an unknown but fixed probability of heads between 0 and 1?
- **Q119** How would you generate a uniform integer from 1 to 10 using only a function that returns a uniform integer from 1 to 7?
- **Q120** Two cuts are chosen independently and uniformly along a one-metre stick. What is the probability that the three pieces can form a triangle?
- **Q121** One of nine identical-looking balls is heavier. What is the minimum number of balance-scale weighings needed to guarantee you find it?
- **Q122** What makes a sequence of states a Markov chain, and how would you estimate its transition probabilities?
- **Q123** How would you construct a confidence interval for a population mean from a sample?
- **Q124** How would you state the null and alternative hypotheses for a test of a change in conversion rate?
- **Q125** At a significance level of 5%, what does a p-value above 0.05 allow you to conclude?
- **Q126** What would Type I and Type II errors mean in an experiment to improve sign-ups?
- **Q127** How does a confidence interval help you interpret a statistically significant result with a very small estimated effect?
- **Q128** How would you test whether two groups have different conversion rates when very few users convert?
- **Q129** Why does testing many metrics increase the chance of a false positive, and how would you correct for it?
- **Q130** When would you use a z-test, a t-test or a one-way analysis of variance?
- **Q131** How would you select a sample of users to study a feature without overrepresenting frequent users?
- **Q132** How would you implement KL divergence between two discrete distributions, including cases with zero probabilities?

## Experiments and causal inference

**Key idea**  Randomize at a unit that limits spillover. Select one success metric and a guardrail before launch.

**Worked example**  A new route affects nearby drivers. Randomizing drivers individually may change the controls’ wait times too.

**Transfer exercise**  Design a city-by-time experiment with a washout period and a rider safety metric.

- **Q133** How would you test a new thumbnail design on the YouTube homepage, and what would count as success?
- **Q134** If a new homepage thumbnail gets more clicks, how would you distinguish a lasting gain from a novelty effect?
- **Q135** How would you choose an experiment’s sample size given the effect you want to detect and the power you need?
- **Q136** A notifications experiment was meant to split users equally, but the observed groups differ in size. How would you investigate?
- **Q137** How would you randomize a sign-up experiment when visitors do not yet have account IDs?
- **Q138** How would you test a delivery feature when changing the experience of one customer can affect nearby customers?
- **Q139** How would you choose the length of a switchback experiment’s time blocks if treatment effects can carry over?
- **Q140** How would you check whether propensity score matching made two observational groups comparable?
- **Q141** How would you test a new order for homepage rows when several rows show the same titles and long-term retention is the goal?
- **Q142** Which measures would tell you whether a new feed ranking improves engagement at the expense of user well-being?
- **Q143** Offline scores improved, but an online experiment shows no gain. In what order would you check possible causes?
- **Q144** An experiment raises click-through rate but lowers revenue. What would you investigate before deciding whether to launch?
- **Q145** Which primary and guardrail metrics would you use to evaluate a change to an advertising campaign?
- **Q146** When would you choose a randomized test, difference-in-differences or a synthetic control?
- **Q147** How would you estimate the effect of delivery fees on order volume if you could use only observational data?
- **Q148** Why could a regression of orders on delivery fees give a biased estimate when fees change with demand?
- **Q149** How would you estimate the impact of a promotion offered in only one region?

## Product analytics and business cases

**Key idea**  Define a numerator, denominator and observation window. Check what a product change does to each.

**Worked example**  Group calls replace several two-person calls. Calls per user fall even while unique people reached and talk time rise.

**Transfer exercise**  Propose a metric for connection quality and one that exposes a bad experience hidden by the average.

- **Q150** A week after a short-video feature launches, what data would you collect to tell whether it is working?
- **Q151** How would you compare viewer satisfaction if some users watch both short videos and other content on the same day?
- **Q152** What evidence from group chats would help you decide whether to add group video calls?
- **Q153** When could a drop in calls per user still be a good outcome after adding group calls?
- **Q154** How would you decide whether an increase in engagement is worth a fall in retention?
- **Q155** How would you define success for a ride-hailing service expanding into a new market?
- **Q156** Which factors would you use to predict food delivery time at the moment an order is placed?
- **Q157** How would you distinguish a fraudulent order from a legitimate order that happens to look unusual?
- **Q158** How would you design a churn prediction pipeline from data collection to intervention, and how would you govern access to its data?
- **Q159** How would you estimate the number of paracetamol tablets ordered in Bengaluru in one day?

## Time series, demand forecasting and anomaly detection

**Key idea**  A backtest should replay what you knew at each forecast date. Compare with a seasonal baseline.

**Worked example**  For a Monday forecast, compare with last Monday. A rolling mean that includes today’s final sales leaks the outcome.

**Transfer exercise**  Lay out three rolling forecast dates and explain how to score a store that often sells zero units.

- **Q160** How would you forecast demand for a newly listed product with no sales history?
- **Q161** How would you predict demand for an item with long stretches of zero sales?
- **Q162** How would you build lag features without letting future observations enter the training set?
- **Q163** What does first differencing do to a time series, and when would you apply it?
- **Q164** What do the three orders in an ARIMA model represent?
- **Q165** How would you tell a repeating seasonal pattern from a long-term trend in daily sales?
- **Q166** How would you check whether forecast residuals still contain useful information about future errors?
- **Q167** Why can a random train–test split overstate forecast quality, and how would you backtest across several dates?
- **Q168** How might a random forest and an ARIMA model behave differently when revenue keeps rising beyond its historical range?
- **Q169** How would you forecast from biased historical records and communicate the uncertainty in your estimate?
- **Q170** How would you forecast demand for individual restaurants and measure whether the forecasts help operations?
- **Q171** How would you detect anomalies in a stream of 10,000 readings per second while keeping detection delay low?

## Recommendation systems and ranking

**Key idea**  Candidate retrieval sets the ceiling. Ranking orders the items that survived retrieval.

**Worked example**  Of ten relevant items, retrieval finds six. Even a perfect reranker cannot put more than six of those ten in the final list.

**Transfer exercise**  Separate a retrieval failure from a ranking failure on a ten-item catalogue.

- **Q172** How would you choose between content-based and collaborative filtering for a movie recommender?
- **Q173** How would you compute similarity between two items from users’ interaction histories?
- **Q174** What user, item and context features would you build for a recommendation model?
- **Q175** How would you implement the forward pass of a two-tower retrieval model in PyTorch?
- **Q176** How would you compare a two-tower candidate generator with a generative retrieval model?
- **Q177** Which features and labels would you use to rank restaurants for a search query?
- **Q178** Where would you get training labels for a recommender when users rarely give explicit ratings?
- **Q179** How would you sample positive and negative examples for candidate retrieval?
- **Q180** Why can sampling too many popular items bias a recommendation model, and how would you correct it?
- **Q181** How would you recommend items to a new user before you have interaction history?
- **Q182** How would you model a user’s recent actions when their short-term interests differ from their usual preferences?
- **Q183** How would you use delayed sales outcomes from an advertiser’s CRM to train an ad ranking model?
- **Q184** How would you construct labels for a funnel that includes clicks, leads and eventual purchases?
- **Q185** When would you train on more engagement objectives than you use for final ranking?
- **Q186** How does progressive layered extraction separate shared and task-specific information in a multitask model?
- **Q187** How do residual quantization with a variational autoencoder and residual k-means differ when creating item codes?
- **Q188** What causes codebook collapse in a recommender, and how would you detect and correct it?
- **Q189** How would you stop a generative recommender from suggesting items that do not exist?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
