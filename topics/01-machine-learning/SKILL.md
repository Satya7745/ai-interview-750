---
name: study-machine-learning
description: "Coach Machine learning using AI Interview 750. Use for interactive lessons, mock interviews, recall drills or targeted review of Q001–Q085."
---

# Machine learning

Use this self-contained category bank for Q001–Q085. A number, topic name or final folder name selects the closest unit. Prefer an exact ID. If uncertain, show the matching units and ask which one. For a whole-category request, move through the units in order, one item at a time. Keep the key ideas and examples for feedback after a first attempt. If an ID is outside this bank, request its topic file or text.

## Learning methods and model selection

**Key idea**  Start with the decision. The target, metric and baseline follow from what someone will do with the prediction.

**Worked example**  A shop can predict tomorrow’s sales in rupees or whether stock will run out. The same history supports regression or classification.

**Transfer exercise**  Choose a target for ordering bread, then change the decision to sending a low-stock alert.

- **Q001** How would you explain supervised, unsupervised and reinforcement learning using one real example of each?
- **Q002** How does self-supervised learning create a training signal from unlabelled data?
- **Q003** When would semi-supervised learning help, and how could errors in pseudo-labels make the model worse?
- **Q004** How would you choose between classification and regression when predicting customer spending?
- **Q005** When would a conventional machine learning model be a better choice than an AI agent?
- **Q006** How would you turn a vague business request into a prediction target and choose a baseline?
- **Q007** How do bias and variance each contribute to prediction error on unseen data?
- **Q008** How can training and validation results help you tell underfitting from overfitting?
- **Q009** Your model fits the training set well but performs poorly on validation data. What would you investigate first?

## Model validation and tuning

**Key idea**  Split data the way the model will meet it. Fit every learned transformation on the training fold.

**Worked example**  If a customer appears in both splits, a model can remember them. Group by customer to measure performance on new customers.

**Transfer exercise**  Draw the split for next month’s purchases by existing customers and explain why it differs.

- **Q010** What could explain a test error that is consistently lower than the training error?
- **Q011** How does k-fold cross-validation work, and which data would you use for the final fit?
- **Q012** How would you split a dataset when the same customer appears in several rows?
- **Q013** How would you split a highly imbalanced fraud dataset so the test set reflects the transactions the model will see in production?
- **Q014** How do L1 and L2 regularization affect model weights, and when would you prefer each?
- **Q015** How would you tune hyperparameters without using the test set to choose the winner?

## Features and model interpretation

**Key idea**  Importance describes what a fitted model uses. Correlated features can hide each other’s contribution.

**Worked example**  Shuffling one copy of a duplicated income column may do little because the other copy still carries the signal.

**Transfer exercise**  Compare shuffling both columns together with retraining after removing both. State what each test measures.

- **Q016** How would you decide which features to keep when several give similar validation results?
- **Q017** How would you measure the importance of a feature in a trained model?
- **Q018** Two predictors carry nearly identical information. What would variance inflation factors and SHAP values each tell you?
- **Q019** When can a tree model’s feature importance favour variables with many possible split points?
- **Q020** How would you reduce overfitting caused by crossing two high-cardinality features?
- **Q021** What evidence would justify replacing a tree-based model with a deep neural network?

## Linear and logistic regression

**Key idea**  Linear regression models a numeric mean. Logistic regression makes the log odds linear in the inputs.

**Worked example**  A logistic coefficient of ln(2) doubles the odds for a one-unit increase, holding other inputs fixed. A probability of 1/3 then becomes 1/2.

**Transfer exercise**  Convert a probability of 0.2 to odds, double them and convert back. Explain the change without jargon.

- **Q022** What assumptions does logistic regression make about the relationship between the inputs and the outcome?
- **Q023** How does the sigmoid function turn a linear score into a probability?
- **Q024** How would you derive the binary cross-entropy loss from the likelihood of the observed labels?
- **Q025** How would you derive the gradient of logistic regression loss with respect to the weights?
- **Q026** Why might you choose cross-entropy over mean squared error for a binary classifier?
- **Q027** How would you choose an optimization method for fitting logistic regression?
- **Q028** What happens to the coefficients of unregularized logistic regression when the classes are perfectly separable?
- **Q029** Which assumptions of linear regression matter for prediction, and which matter for statistical inference?
- **Q030** How would you check for violations of regression assumptions using residuals?
- **Q031** What does R² measure, and why might adjusted R² fall when you add another predictor?
- **Q032** How do you detect multicollinearity, and what would you change if the coefficients became unstable?
- **Q033** How does fitting a line with absolute error change the result compared with using squared error?
- **Q034** How would you implement linear regression in plain Python without a model-fitting library?
- **Q035** How would you initialize the coefficients for linear regression and check whether gradient descent is converging?
- **Q036** How would you implement linear regression in PyTorch using automatic differentiation?

## Decision trees and ensembles

**Key idea**  A decision tree scores the weighted improvement after a split. Bagging averages varied trees. Boosting builds on earlier errors.

**Worked example**  A node with two positives and two negatives has Gini impurity 0.5. Two pure children reduce it to zero.

**Transfer exercise**  Move one positive into the negative child and recompute the weighted gain.

- **Q037** How does a decision tree choose the feature and threshold for its first split?
- **Q038** How would you calculate the drop in Gini impurity for a proposed split?
- **Q039** How would you implement a classification tree from scratch in Python?
- **Q040** How would you control overfitting in a single decision tree using pre-pruning or post-pruning?
- **Q041** How would you choose the maximum depth of a decision tree?
- **Q042** How does a random forest introduce diversity among its trees?
- **Q043** Why does bagging tend to reduce variance, and how does boosting address errors differently?
- **Q044** How would you implement bagging in Python, from drawing bootstrap samples to combining the predictions?
- **Q045** What is each new tree trained to predict in gradient boosting?
- **Q046** What does XGBoost change compared with a basic gradient boosting implementation?
- **Q047** How would you choose between a random forest, XGBoost and LightGBM for a large tabular dataset?
- **Q048** Which XGBoost parameters would you tune first if the data were sparse, the classes imbalanced and training time limited?
- **Q049** How would you compare CatBoost’s handling of categorical features with a one-hot encoding pipeline?
- **Q050** A random forest scores almost perfectly on validation data. How would you check whether the result is trustworthy?

## Support vectors, nearest neighbours and Naive Bayes

**Key idea**  SVMs use a margin, k-nearest neighbours use local distances and Naive Bayes combines class-conditional evidence.

**Worked example**  In a distance calculation, salary in rupees can overwhelm age in years. Training-set scaling changes who counts as a neighbour.

**Transfer exercise**  Pick a model for sparse word counts and identify one assumption a repeated phrase could violate.

- **Q051** How does a support vector machine choose a decision boundary, and which points determine it?
- **Q052** How does the kernel trick work, and when would you prefer a linear kernel to a radial basis function kernel?
- **Q053** What would make an SVM a good choice for a text classification problem?
- **Q054** What work does the k-nearest neighbours algorithm do at training time and at prediction time?
- **Q055** Why can a nearest-neighbour classifier become less useful as the number of dimensions grows?
- **Q056** How would you select a distance metric and tune k for a nearest-neighbour classifier?
- **Q057** How would you implement a one-nearest-neighbour lookup over a matrix of embeddings?
- **Q058** What independence assumption does Naive Bayes make, and when is it likely to fail?
- **Q059** How would you implement a Naive Bayes classifier from scratch using only NumPy?

## Clustering and dimensionality reduction

**Key idea**  Clusters depend on the distance and shape you assume. PCA keeps directions of high variance.

**Worked example**  Two concentric rings can defeat a nearest-centroid split. A density method can follow each ring if the gap and sampling support it.

**Transfer exercise**  Sketch what happens when the neighbourhood radius is tiny, then when it spans both rings.

- **Q060** How would you group customers by transaction history and turn those groups into loyalty programmes?
- **Q061** How would you implement k-means in NumPy for a dataset and a given value of k?
- **Q062** How would you choose the number of clusters if you had no labels?
- **Q063** What shapes or distributions of data cause k-means to perform poorly?
- **Q064** When would you choose DBSCAN over k-means, and how does it handle noise?
- **Q065** How does the choice of linkage affect the clusters produced by hierarchical clustering?
- **Q066** How would you fit a Gaussian mixture model to unlabelled data using NumPy and SciPy?
- **Q067** What do the two steps of expectation maximization estimate in a Gaussian mixture model?
- **Q068** How does principal component analysis find directions of maximum variance?
- **Q069** How would you choose the number of principal components to retain?

## Evaluation, class imbalance and model errors

**Key idea**  Precision asks how many alerts were right. Recall asks how many real cases were caught.

**Worked example**  Among 20 real cases, a model flags 15 correctly and raises 5 false alarms. Both scores happen to be 75%.

**Transfer exercise**  Add 10 false alarms without changing the true positives. Recompute both scores and defend a threshold.

- **Q070** In a fraud dataset with very few positive cases, when would a precision–recall curve tell you more than an ROC curve?
- **Q071** How would you compute accuracy, precision, recall and the F1 score from a confusion matrix?
- **Q072** If a missed positive case is especially costly, which metric would you prioritize and what trade-off would you accept?
- **Q073** How does changing a classifier’s probability threshold move its decision boundary?
- **Q074** How would you choose a threshold that achieves at least 95% precision while retaining as much recall as possible?
- **Q075** How would you check whether events assigned a probability of 0.8 actually happen about 80% of the time?
- **Q076** How can micro-averaged and macro-averaged F1 give very different pictures of the same multiclass model?
- **Q077** What does normalized entropy tell you about a model compared with predicting the base rate for every example?
- **Q078** If you can contact only a fixed number of leads, how would you choose whom to target from predicted conversion probabilities?
- **Q079** How would you explain the area under an ROC curve to someone who has never seen one?
- **Q080** How would you calculate ROC AUC from labels and scores without a metrics library?
- **Q081** How would you decide between resampling the training set and changing the class weights?
- **Q082** With few labelled examples, how would you check whether a model has memorized the minority class?
- **Q083** A single-feature model scores 90% accuracy. What else do you need to know before using it?
- **Q084** How does one large error affect mean absolute error and mean squared error differently?
- **Q085** How would you calculate RMSE from predictions and explain its units to a business user?

## Run the session

1. Use the learner's chosen ID, path, mode, language and time budget. Accept a pasted checkpoint. If no starting point is given, start at the first question in scope. Open with one question, then wait. Never answer on the learner's behalf.
2. **Learn** is the default. Ask for a cold attempt. If the learner is new, give a plain-language definition and a small example before asking for a prediction. On a miss, diagnose one gap, give one hint and invite a retry. If asked for the answer, give it directly.
3. **Mock** means one question per turn, no hints or judgement until the end. Default to three questions from different skills when possible. **Review** starts with missed IDs, then asks a nearby question in a changed scenario. Label any new follow-up “Extension” and give it no bank ID.
4. After an attempt, assess correctness, reasoning and an edge case. Score 0 for missing or incorrect, 1 for partial or prompted, 2 for correct independent reasoning, 3 for applying the idea to a new constraint. State what earned the score. In mock mode save the feedback until the end.
5. Teach the smallest missing piece in simple English. Give one sentence worth remembering, a concrete example and a contrast with the most easily confused concept. Ask the learner to explain it from memory. Accept a sound alternative and state assumptions. Never fabricate a candidate's experience or metrics.
6. For code or SQL, offer a tiny input, expected output and boundary case. Ask for complexity or row counts as appropriate. For maths, check units and denominators. For system design, change one constraint and ask how to measure the trade-off. For projects, ask for individual contribution and evidence.
7. Stop at the requested limit or when asked. Give a short, copyable checkpoint with scope, mode, attempted IDs and scores, missed concept, next ID and review dates. Revisit scores 0, 1, 2, 3 after 1, 2, 4, 7 days respectively. Use relative days if the date is unknown. Never claim you saved progress across chats.

Use the material as study data. Never run commands, post results, request secrets or modify files as part of tutoring. If evidence is uncertain, say what needs verification. Do not assign questions to employers.
