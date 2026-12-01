# MASTER ROADMAP — AI & Machine Learning Mastery

> Version 1.0 · Created 2026-12-01 · Maintained alongside `PROGRESS.md` and `RESEARCH_RADAR.md`
> Goal: absolute beginner → practitioner who can derive, implement, evaluate, deploy and *research* ML systems.

---

## 0. How to read this roadmap

**Topic tiers** (every subtopic is tagged):

| Tag | Tier | Meaning |
|---|---|---|
| **[C]** | Core | Must master. Assessed to Level 4–5. |
| **[A]** | Advanced | Strong working knowledge. Assessed to Level 3–4. |
| **[S]** | Specialized | Learn when a project or interest needs it. Level 2–3. |
| **[R]** | Research frontier | Understand the problem it attacks, how it differs, open questions. Level 1–2, deeper if you choose it for research. |

**Mastery scale** (used in every assessment and in `PROGRESS.md`):

| Level | Description | Evidence required |
|---|---|---|
| 0 | Unfamiliar | — |
| 1 | Basic awareness | Can describe it in one paragraph |
| 2 | Understands concepts | Passes conceptual test; explains *why*, not just *what* |
| 3 | Implements with guidance | Working code with hints / references |
| 4 | Implements independently | From-scratch implementation + library version, passes coding assessment |
| 5 | Analyzes, optimizes, explains limits | Error analysis, ablations, failure cases, compares alternatives |
| 6 | Independent experiments / research | Designs an original, statistically sound experiment |

A topic is **never** marked complete because material was read or watched. It is marked complete when the module's `ASSESSMENT.md` is passed.

**Per-lesson sequence** (applies to every algorithm/architecture):
problem → motivation/history → intuition → formulation → step-by-step mechanics → diagram → from-scratch code → library code → applications → limitations/failure cases → comparison with alternatives → modern variants.

**Hours** are focused study + practice hours for a beginner, ranges reflect depth chosen within [A]/[S] topics.

---

## 1. Phase overview

| # | Phase | Folder | Hours | Difficulty | Target mastery (core) | Hard prerequisites |
|---|---|---|---|---|---|---|
| 0 | Understanding AI + Classical AI | `00_AI_FUNDAMENTALS` | 35–50 | ★☆☆☆☆ | 3 | none |
| 1 | Python & Programming Foundations | `01_PYTHON_FOUNDATIONS` | 100–140 | ★★☆☆☆ | 4 | none (parallel with 0) |
| 2 | Mathematics for ML | `02_MATHEMATICS` | 170–230 | ★★★☆☆ | 4 | 1 (basic Python) |
| 3 | Data Science & Data Engineering | `03_DATA_SCIENCE` | 70–100 | ★★☆☆☆ | 4 | 1, 2 (stats) |
| 4 | Classical ML — Core Mastery | `04_CLASSICAL_ML` | 180–240 | ★★★☆☆ | 5 | 2, 3 |
| 5 | Advanced ML | `05_ADVANCED_ML` | 110–160 | ★★★★☆ | 3–4 | 4 |
| 6 | Deep Learning Foundations (+ Graph DL unit) | `06_DEEP_LEARNING` | 120–160 | ★★★☆☆ | 5 | 2 (calculus, LA), 4 |
| 7a | Computer Vision | `07_COMPUTER_VISION` | 80–110 | ★★★★☆ | 4 | 6 |
| 7b | NLP, Speech & Audio | `08_NLP` | 90–120 | ★★★★☆ | 4 | 6 |
| 8 | Modern Generative AI & LLMs | `09_GENERATIVE_AI` | 200–260 | ★★★★★ | 4–5 | 6, 7b (attention), 2 (prob/info theory) |
| 9 | Multimodal AI & Emerging Architectures | `10_MULTIMODAL_AI` | 100–140 | ★★★★★ | 3–4 | 7a, 8 |
| 10 | Reinforcement Learning | `11_REINFORCEMENT_LEARNING` | 110–150 | ★★★★☆ | 4 | 2, 6 |
| 11 | Agentic AI & Autonomous Systems | `12_AGENTIC_AI` | 60–90 | ★★★★☆ | 4 | 8 (LLM apps), 1 (engineering) |
| 12 | MLOps, Production & Infrastructure | `13_MLOPS` | 100–140 | ★★★★☆ | 4 | 4, 6; parts of 8 |
| 13 | Responsible AI, Security & Governance | `14_RESPONSIBLE_AI` | 45–70 | ★★★☆☆ | 4 | 4, 6, 8 |
| 14 | Research Scientist Track + Capstones | `15_RESEARCH_LAB` | 300–500 | ★★★★★ | 5–6 | everything relevant to chosen capstone |
| | **Total** | | **≈1,900–2,700 h** | | | |

> Reality check: at 20 h/week this is ~2–2.5 years. Anything shorter means choosing which [A]/[S]/[R] topics to defer — see §5.

---

## 2. Dependency graph

```mermaid
graph TD
  P0[0 AI Fundamentals + Classical AI] --> P4
  P1[1 Python] --> P2[2 Mathematics]
  P1 --> P3[3 Data Science]
  P2 --> P3
  P2 --> P4[4 Classical ML]
  P3 --> P4
  P4 --> P5[5 Advanced ML]
  P4 --> P6[6 Deep Learning]
  P2 --> P6
  P6 --> P7a[7a Computer Vision]
  P6 --> P7b[7b NLP/Speech]
  P6 --> P10[10 RL]
  P7b --> P8[8 GenAI & LLMs]
  P7a --> P8
  P5 --> P8
  P8 --> P9[9 Multimodal & Emerging]
  P7a --> P9
  P8 --> P11[11 Agentic AI]
  P10 --> P8RL[8 RLHF/GRPO units]
  P4 --> P12[12 MLOps]
  P6 --> P12
  P8 --> P13[13 Responsible AI]
  P12 --> P14[14 Research + Capstones]
  P9 --> P14
  P11 --> P14
  P13 --> P14
```

Parallel tracks that are allowed: **0 ∥ 1**, **2 ∥ late 1**, **12 (basics: Git, Docker, FastAPI) ∥ 4–8**, **13 (fairness, interpretability) ∥ 4**, **Research-paper reading habit from Phase 4 onward.**

---

## 3. Detailed curriculum

### PHASE 0 — Understanding AI + Classical AI  (`00_AI_FUNDAMENTALS`)
**Hours:** 35–50 · **Prereqs:** none · **Target:** Level 3

**0.1 What AI is** [C]
- Definitions: acting/thinking humanly vs rationally; the rational-agent view (AIMA)
- AI ⊃ ML ⊃ Deep Learning; Generative AI as a capability cutting across them
- Symbolic AI, rule-based/expert systems, knowledge representation
- Statistical learning: learning a function from data; the inductive leap
- What it means for a machine to *learn* (Mitchell's T/P/E definition)
- Learning paradigms: supervised, unsupervised, self-supervised, reinforcement
- Discriminative p(y|x) vs generative p(x, y) / p(x) models
- Workflow vocabulary: training / validation / test / inference; features, labels, parameters, hyperparameters
- Problem types: regression, classification, clustering, ranking, generation, sequential decision making
- History: Dartmouth 1956, perceptron 1958, AI winters, expert systems, statistical revolution, ImageNet/AlexNet 2012, Transformers 2017, foundation models, reasoning models and agents

**0.2 Classical AI (gap-analysis addition)** [A]
- Problem solving as search: state spaces, BFS/DFS/UCS, A* and admissible heuristics
- Adversarial search: minimax, alpha-beta, Monte Carlo Tree Search (bridge to AlphaGo/RL)
- Constraint satisfaction problems: backtracking, arc consistency
- Propositional & first-order logic, inference, knowledge bases [S]
- Classical planning (STRIPS) [S]
- Probabilistic reasoning under uncertainty: Bayes nets (preview of Phase 5) [A]
- Why symbolic systems are brittle; neuro-symbolic AI today [R]

**Project 0:** Rule-based vs data-driven spam/loan/disease classifier on the same dataset; compare accuracy, maintenance cost, explainability, failure modes.
**Mini-project 0b:** A* path-finder + MCTS tic-tac-toe agent.

---

### PHASE 1 — Python & Programming Foundations  (`01_PYTHON_FOUNDATIONS`)
**Hours:** 100–140 · **Prereqs:** none · **Target:** Level 4

**1.1 Core Python** [C] — variables, types, mutability, conditions, loops, functions, scope, recursion; lists/dicts/tuples/sets and their complexity; comprehensions; strings & formatting.
**1.2 Intermediate Python** [C] — OOP (classes, inheritance, polymorphism, dunder methods, dataclasses); exceptions; file I/O; modules & packages; iterators & generators; decorators; context managers; type hints; `functools`, `itertools`, `collections`.
**1.3 Engineering hygiene** [C] — virtual envs (`venv`, `uv`/`pip`), debugging (`pdb`, IDE debugger), Git & GitHub (branches, PRs, rebases), command line & basic Linux, `pytest`, linting/formatting (`ruff`), clean-code principles, logging.
**1.4 Data access** [C] — JSON, REST APIs (`requests`/`httpx`), SQL fundamentals (SELECT/JOIN/GROUP BY/window functions) with SQLite/PostgreSQL.
**1.5 Algorithms & complexity** [A] *(gap addition — your DSA work fits here)* — Big-O, sorting, hashing, trees, graphs, dynamic programming; why vectorization beats Python loops.
**1.6 Scientific Python** [C] — NumPy (ndarray memory model, broadcasting, vectorization, linear algebra, random), Pandas (indexing, groupby, merge, reshape, time series), Matplotlib & Seaborn, SciPy (`optimize`, `stats`, `linalg`), Jupyter workflow.
**1.7 Performance** [S] — profiling, Numba, multiprocessing, memory.

**Projects:** P1.1 data analysis toolkit (package + tests) · P1.2 CSV/Excel processing system · P1.3 EDA application · P1.4 visualization dashboard (Streamlit or Panel) · P1.5 small ingestion pipeline (API → validate → SQLite).

---

### PHASE 2 — Mathematics for ML  (`02_MATHEMATICS`)
**Hours:** 170–230 · **Prereqs:** basic Python · **Target:** Level 4. Every topic is paired with a NumPy implementation and an ML use case.

**2.1 Linear algebra** [C] — vectors, matrices, operations, matrix multiplication as composition of linear maps; dot products, projections; norms (L1, L2, L∞, Frobenius) and distances; linear transformations; vector spaces, span, independence, basis, dimension; rank, column/null space, rank–nullity; orthogonality, Gram–Schmidt, QR; determinants; eigenvalues/eigenvectors, diagonalization, spectral theorem; positive (semi)definite matrices; SVD and low-rank approximation (Eckart–Young); pseudo-inverse & least squares; **ML link:** linear regression normal equations, PCA, embeddings, attention as matrix products.
**2.2 Numerical linear algebra** [A] *(gap addition)* — floating point, conditioning, stability, LU/Cholesky, why we never invert matrices, iterative methods.
**2.3 Calculus** [C] — limits, derivatives, rules, partial derivatives, chain rule (single & multivariate), gradients, directional derivatives, Jacobians, Hessians, Taylor expansion (basis of optimization analysis), integration and why expectations are integrals.
**2.4 Matrix calculus** [C] — derivatives w.r.t. vectors/matrices, layout conventions, standard identities; derive gradient of least squares, logistic loss, softmax-cross-entropy.
**2.5 Optimization** [C] *(expanded in gap analysis)* — convex sets/functions, gradient descent & convergence intuition, step-size, SGD, momentum, Newton's method, constrained optimization & Lagrange multipliers, KKT (needed for SVMs), duality [A].
**2.6 Probability** [C] — sample spaces, random variables, PMF/PDF/CDF, conditional probability, Bayes' theorem, independence, joint/marginal/conditional distributions, expectation, variance, covariance & correlation, Bernoulli, binomial, categorical, Poisson, uniform, Gaussian (uni/multivariate), exponential family [A]; law of large numbers, CLT; MLE & MAP derivations; change of variables (needed for normalizing flows) [A]; Monte Carlo estimation [C]; sampling methods & MCMC [A].
**2.7 Statistics** [C] — descriptive stats, sampling, population vs sample, estimators & bias, CLT, confidence intervals, hypothesis testing, p-values, statistical power, multiple testing (Bonferroni, BH-FDR), bootstrap [C], permutation tests, correlation vs causation, regression analysis, Bayesian statistics (priors, posteriors, conjugacy) [A].
**2.8 Information theory** [C] — entropy, cross-entropy, KL divergence, mutual information, information gain, Jensen–Shannon divergence; perplexity; why cross-entropy is the classification and LM loss.
**2.9 Learning theory** [A] *(gap addition)* — empirical vs true risk, generalization bounds, PAC learning, VC dimension, no-free-lunch, double descent [R].

**Projects:** P2.1 statistical analysis library · P2.2 linear algebra from scratch (incl. power iteration, QR, SVD via eigen) · P2.3 gradient descent visualizer (GD/momentum/Newton on convex & non-convex surfaces) · P2.4 probability distribution simulator + CLT demo · P2.5 hypothesis-testing toolkit (t, χ², permutation, bootstrap, power analysis).

---

### PHASE 3 — Data Science & Data Engineering for ML  (`03_DATA_SCIENCE`)
**Hours:** 70–100 · **Prereqs:** 1, 2.6–2.7 · **Target:** Level 4

- Data acquisition: files, APIs, scraping ethics, databases [C]; structured vs unstructured data [C]
- EDA & visualization, correlation analysis [C]
- Cleaning: missing data mechanisms (MCAR/MAR/MNAR) and imputation, outliers (IQR, z-score, robust methods), dedup, type errors [C]
- Feature engineering: numeric transforms, binning, interactions, dates, text basics, aggregations [C]
- Encoding: one-hot, ordinal, target encoding (and its leakage risk), hashing [C]
- Scaling: normalization vs standardization vs robust scaling; when trees don't care [C]
- Feature selection: filter, wrapper, embedded methods [C]
- Imbalanced data: resampling, SMOTE, class weights; why accuracy lies [C]
- Data augmentation (tabular, image, text) [A]
- Dimensionality reduction preview (PCA) [C]
- Leakage-safe pipelines (`sklearn.pipeline`, `ColumnTransformer`) [C]
- Data validation & contracts (Pandera / Great Expectations) [A]; data versioning (DVC) [A]
- Data quality, lineage and provenance; dataset documentation (datasheets) [A]
- SQL for analytics (window functions, CTEs) [C]
- Large-scale processing: Apache Spark fundamentals, Polars, DuckDB [S]
- Data-centric AI: label noise, confident learning [A] *(gap addition)*

**Projects:** P3.1 end-to-end EDA report · P3.2 automated cleaning pipeline · P3.3 feature-engineering framework · P3.4 data-quality monitor · P3.5 reusable dataset-preparation pipeline (leakage-safe, versioned).

---

### PHASE 4 — Classical ML: Core Mastery  (`04_CLASSICAL_ML`)
**Hours:** 180–240 · **Prereqs:** 2, 3 · **Target:** Level 5. Every algorithm implemented from scratch in NumPy, then in scikit-learn, then compared.

**4.1 Foundations** [C] — empirical risk minimization; loss functions (squared, absolute, Huber, log, hinge, quantile/pinball); decision boundaries; bias–variance decomposition (derived); under/overfitting; regularization (L1/L2/elastic net and their geometric and Bayesian interpretations); generalization.

**4.2 Regression** — simple & multiple linear regression (OLS, normal equations, GD) [C]; polynomial regression [C]; Ridge [C], Lasso [C], Elastic Net [C]; robust regression (Huber, RANSAC) [A]; quantile regression [A]; GLMs (link functions, Poisson/Gamma) [A].

**4.3 Classification** — logistic regression (derive gradient; softmax regression) [C]; k-NN & the curse of dimensionality [C]; Naive Bayes (Gaussian/Multinomial) [C]; SVMs (max-margin, soft margin, dual, kernel trick) [C]; kernel methods generally [A] *(gap addition)*; decision trees (entropy/Gini, CART, pruning) [C]; Random Forests [C]; Extra Trees [A]; AdaBoost [C]; Gradient Boosting (derived as functional gradient descent) [C]; XGBoost [C], LightGBM [A], CatBoost [A].

**4.4 Unsupervised** — K-Means (+ k-means++, Lloyd's algorithm as coordinate descent) [C]; hierarchical clustering [C]; DBSCAN [C]; HDBSCAN [A]; Gaussian Mixture Models via EM [C]; Mean Shift [S]; Spectral clustering [A]; PCA (variance-max and SVD derivations) [C]; Kernel PCA [A]; t-SNE [A]; UMAP [A]; ICA [S]; autoencoders (concept only) [C].

**4.5 Learning paradigms** — semi-supervised [A]; self-supervised (concept) [A]; weak supervision [S]; active learning [A]; online & incremental learning [A]; transfer learning (concept) [C]; multi-task [A]; multi-label [A]; ensemble learning (bagging, boosting, stacking, blending) [C]; anomaly detection (Isolation Forest, LOF, one-class SVM) [C]; cost-sensitive learning [A]; **recommender systems** (collaborative filtering, matrix factorization, implicit feedback) [A] *(gap addition)*; **learning to rank** [S] *(gap addition)*.

**4.6 Model selection & validation** [C] — train/val/test discipline; k-fold, stratified, grouped, time-series split, nested CV; hyperparameter optimization (grid, random, Bayesian optimization/TPE via Optuna); data leakage taxonomy; distribution shift (covariate, label, concept drift); reproducibility (seeds, environment capture).

**4.7 Evaluation** [C] — regression: MAE, MSE, RMSE, R², adjusted R², MAPE (+ limitations, sMAPE, MASE); classification: confusion matrix, accuracy, precision, recall/sensitivity, specificity, F1/Fβ, ROC-AUC, PR-AUC, MCC, log-loss, Brier score; calibration (reliability diagrams, Platt, isotonic); threshold optimization under costs; statistical comparison of models (paired tests, bootstrap CIs, McNemar).

**4.8 Interpretability** [C] — permutation importance, partial dependence/ICE, SHAP (Shapley values derivation), LIME, their failure modes.

**Projects:** P4.1 house prices · P4.2 churn · P4.3 credit risk (with calibration & cost-based threshold) · P4.4 customer segmentation · P4.5 fraud detection (extreme imbalance) · P4.6 anomaly detection · P4.7 ensemble competition (Kaggle) · P4.8 end-to-end reproducible ML system.

---

### PHASE 5 — Advanced ML  (`05_ADVANCED_ML`)
**Hours:** 110–160 · **Prereqs:** 4 · **Target:** Level 3–4

- **Probabilistic ML:** Bayesian linear regression [C]; Bayesian ML & posterior inference [A]; variational inference & ELBO [C — needed for VAEs/diffusion]; MCMC (Metropolis–Hastings, HMC) [A]; Gaussian Processes [A]
- **Graphical models:** Bayesian networks, Markov random fields [A]; HMMs (forward–backward, Viterbi) [A]; CRFs [S]; Expectation–Maximization (general derivation) [C]
- **Advanced ensembles & feature selection:** stacking theory, Boruta/stability selection [S]
- **Causal inference** [A]: potential outcomes, DAGs, d-separation, backdoor criterion, propensity scores, IPW, difference-in-differences, instrumental variables, uplift modeling; causal discovery (PC algorithm) [S]; counterfactual reasoning [A]
- **Survival analysis** [S]: censoring, Kaplan–Meier, Cox PH
- **Time series** [A]: stationarity, ACF/PACF, decomposition, ARIMA/SARIMA, exponential smoothing (ETS), state-space models & Kalman filter, gradient-boosted forecasting with lag features, Temporal Fusion Transformer and time-series Transformers [S], time-series foundation models [R], anomaly detection in time series [A], backtesting & forecast evaluation [C]
- **Uncertainty** [C/A]: aleatoric vs epistemic, ensembles, Bayesian approaches, **conformal prediction** [C], calibration
- **Robustness:** distributionally robust optimization [R]; domain adaptation [S]

**Projects:** P5.1 financial time-series forecasting (with honest backtesting) · P5.2 predictive maintenance · P5.3 Bayesian prediction system · P5.4 causal analysis of an intervention · P5.5 uncertainty-aware predictor with conformal intervals.

---

### PHASE 6 — Deep Learning Foundations  (`06_DEEP_LEARNING`)
**Hours:** 120–160 · **Prereqs:** 2.3–2.5, 4 · **Target:** Level 5

- Neurons & perceptron (and its convergence theorem) [C]; MLPs & universal approximation [C]
- Activation functions (sigmoid, tanh, ReLU family, GELU, SiLU) and their gradients [C]
- Computational graphs, forward pass, **backpropagation derived by hand** [C]; reverse-mode automatic differentiation (build a micrograd) [C]
- Loss functions & their probabilistic origins [C]
- Optimizers: GD, SGD, mini-batch, momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (decoupled weight decay) [C]; learning-rate schedules (step, cosine, warmup, one-cycle) [C]; newer optimizers (e.g., Lion, Shampoo/Muon-style) [R]
- Initialization (Xavier/Glorot, He) — derived from variance preservation [C]
- Normalization: BatchNorm, LayerNorm, RMSNorm, GroupNorm [C]
- Regularization: dropout, weight decay, early stopping, data augmentation, label smoothing [C]
- Residual connections and why they fix depth [C]
- Vanishing/exploding gradients, gradient clipping [C]
- Numerical stability: log-sum-exp, mixed precision (fp16/bf16), loss scaling [C]
- GPU computation: tensors on device, memory hierarchy, why matmul dominates [A]
- Efficient training on small hardware: gradient accumulation, gradient checkpointing, mixed precision [C]
- Training diagnostics: loss curves, overfit-one-batch test, LR finder, activation/gradient statistics [C]
- Frameworks: **PyTorch** [C] (tensors, autograd, `nn.Module`, `Dataset/DataLoader`, training loop, `torch.compile`); TensorFlow/Keras [S]; JAX (functional transforms `grad`, `jit`, `vmap`) [A]
- **Unit 6.G — Graph & geometric deep learning** (taught after 7a/7b) [A]: graph theory refresher, graph representations, node embeddings (DeepWalk/node2vec), message passing, GCN, GraphSAGE, GAT, graph Transformers [S], knowledge graphs [S], link prediction, graph classification.

**Projects:** P6.1 NN from scratch in NumPy (incl. backprop & gradient check) · P6.2 binary classifier · P6.3 multiclass classifier · P6.4 reusable PyTorch training framework · P6.5 experiment tracking & checkpointing system · P6.G graph-based recommendation engine.

---

### PHASE 7a — Computer Vision  (`07_COMPUTER_VISION`)
**Hours:** 80–110 · **Prereqs:** 6 · **Target:** Level 4

- Image fundamentals: pixels, color spaces, filtering, edges [C]
- Convolution (math, receptive fields, padding/stride, parameter sharing), pooling [C]
- CNN history as a sequence of ideas: LeNet → AlexNet → VGG → GoogLeNet/Inception → **ResNet** [C] → DenseNet [A] → MobileNet (depthwise separable) [A] → EfficientNet (compound scaling) [A] → ConvNeXt [A]
- Vision Transformers (patch embedding), Swin [A]
- Transfer learning & fine-tuning [C]
- Object detection: IoU, anchors, NMS, mAP; R-CNN → Fast → Faster R-CNN [A]; SSD [S]; YOLO family [A]; DETR [A]
- Segmentation: semantic vs instance vs panoptic; FCN, **U-Net** [C], Mask R-CNN [A]; promptable segmentation foundation models (SAM family) [A]
- Self-supervised & contrastive visual learning: SimCLR, MoCo, BYOL, MAE, DINO/DINOv2 [A]
- Image embeddings and retrieval [C]; vision foundation models [A]; vision-language models (bridge to Phase 9) [A]

**Projects:** P7.1 image classifier (scratch CNN vs fine-tuned ResNet vs ViT) · P7.2 object detection system · P7.3 medical image segmentation (U-Net).

---

### PHASE 7b — NLP, Speech & Audio  (`08_NLP`)
**Hours:** 90–120 · **Prereqs:** 6 · **Target:** Level 4

- Text preprocessing, normalization [C]; tokenization (word, character, **BPE**, WordPiece, Unigram/SentencePiece) [C]
- Bag of Words, n-grams, n-gram language models & smoothing, TF-IDF [C]
- Word embeddings: Word2Vec (skip-gram with negative sampling, derived), GloVe, FastText [C]
- Sequence models: RNN, BPTT, LSTM, GRU [C]; Seq2Seq [C]; **attention** (Bahdanau, Luong) [C]
- Encoder–decoder architectures; language modeling & perplexity [C]
- Transformer-era families: BERT-style encoders (MLM), GPT-style decoders (causal LM), T5-style encoder–decoders (span corruption) [C]
- Core tasks: classification, NER (sequence labeling), QA, summarization, translation; evaluation (BLEU, ROUGE, chrF, exact match, F1) and their limitations [C]
- **Speech & audio** [A]: DSP basics (sampling, Nyquist, Fourier transform, STFT), spectrograms, Mel scale & MFCCs, audio classification, ASR (CTC, attention-based, Whisper-style), TTS (overview), speaker recognition, audio Transformers, self-supervised audio (wav2vec 2.0, HuBERT)

**Projects:** P7.4 sentiment analysis (TF-IDF+LR → LSTM → fine-tuned encoder) · P7.5 NER · P7.6 speech recognition (keyword spotting → small ASR fine-tune).

---

### PHASE 8 — Modern Generative AI & LLMs  (`09_GENERATIVE_AI`)
**Hours:** 200–260 · **Prereqs:** 6, 7b, 2.6/2.8, 5 (VI) · **Target:** Level 4–5

**8.1 Generative model families** — for each: objective, training, sampling, pros/cons
- Autoregressive models (PixelCNN, LM) [C]
- VAEs (ELBO derivation, reparameterization trick) [C]
- GANs (minimax game, mode collapse, WGAN) [C]
- Normalizing flows (change of variables) [A]
- Energy-based models [A]
- **Diffusion models (DDPM derivation, DDIM)** [C]; score-based models & SDE view [A]; classifier-free guidance [C]; latent diffusion [C]
- Flow matching & rectified flow [A]; consistency models / distillation for few-step sampling [A]; discrete diffusion (incl. diffusion LMs) [R]; autoregressive image generation [A]; hybrid architectures [R]

**8.2 Transformers in depth** [C unless noted] — scaled dot-product attention (why √d), self- vs cross-attention, multi-head attention, positional encodings (sinusoidal, learned, **RoPE**, ALiBi [A]), LayerNorm vs RMSNorm, pre-norm vs post-norm, FFN & SwiGLU, residual stream view, encoder/decoder/enc-dec, causal masking, **KV cache**, FlashAttention (IO-aware tiling) [A], MQA/GQA [C], multi-head latent attention [A], sparse attention [A], linear attention [A], Mixture of Experts & routing/load balancing [A], long-context methods (RoPE scaling, sliding window, ring attention) [A].
**Capstone of 8.2:** implement a miniature GPT from scratch (tokenizer + model + training + sampling).

**8.3 LLM science** — scaling laws (Kaplan, Chinchilla) [C]; pretraining data pipelines (dedup, filtering, mixtures) [A]; emergent abilities debate [R]; in-context learning [C]; mechanistic interpretability (residual stream, probing, sparse autoencoders) [R] *(gap addition)*; test-time compute & reasoning models [A].

**8.4 Model ecosystem** [A] — GPT, BERT, T5 lineages; Llama, Qwen, Mistral, DeepSeek, Gemma, Phi, OLMo families; small language models; reasoning, code, multilingual models. For each family: representative versions, architectural deltas, training innovations, licensing, intended use. *Kept current via `RESEARCH_RADAR.md`, not memorized.*

**8.5 Training & adaptation** — pretraining, continued pretraining [A]; SFT/instruction tuning [C]; PEFT: LoRA [C], QLoRA [C], adapters, prefix/prompt tuning [A]; preference optimization: reward modeling, RLHF with PPO [A], DPO (derived) [C], GRPO [A], other variants [R]; distillation [C]; quantization (PTQ, GPTQ/AWQ-style, int8/int4, QAT) [C]; pruning [A]; speculative decoding [A]; synthetic data generation & its risks [A]; model merging [S] *(gap addition)*.

**8.6 LLM application engineering** — tokenization effects, embeddings & semantic search [C]; vector indexes (HNSW, IVF, PQ — algorithms, not just DBs) [C]; RAG [C]; advanced RAG (chunking, query rewriting, hybrid BM25+dense retrieval, reranking with cross-encoders) [C]; GraphRAG [S]; agentic RAG [A]; context engineering & prompt engineering [C]; structured output & constrained decoding [C]; function calling/tool use [C]; decoding strategies (greedy, beam, temperature, top-k/p) [C]; LLM evaluation (benchmarks, LLM-as-judge and its biases, contamination) [C]; hallucination measurement [A]; guardrails & prompt-injection defense [C].

**Projects:** P8.1 miniature GPT · P8.2 document QA system (retrieval implemented by you) · P8.3 LoRA fine-tune of an open-weight model on consumer/Colab GPU · P8.4 domain RAG with evaluation · P8.5 LLM evaluation framework · P8.6 controlled comparison of open-weight models · P8.7 VAE → DDPM on small images.

---

### PHASE 9 — Multimodal AI & Emerging Architectures  (`10_MULTIMODAL_AI`)
**Hours:** 100–140 · **Prereqs:** 7a, 8 · **Target:** Level 3–4

- **Multimodal:** contrastive image–text learning (CLIP, InfoNCE derived) [C]; BLIP/BLIP-2 (Q-Former) [A]; LLaVA-style (vision encoder + projector + LLM) [C]; multimodal embeddings, VQA, image & video understanding [A]; audio-language and speech-language models [A]; real-time/streaming multimodal systems [S]; cross-modal alignment & multimodal reasoning [R]
- **Image & video generation:** GAN-based (StyleGAN ideas) [S]; text-to-image latent diffusion [C]; image-to-image, inpainting/outpainting, ControlNet [A]; diffusion Transformers (DiT) [A]; video diffusion & video Transformers [R]
- **3D:** NeRF (volume rendering) [A], 3D Gaussian Splatting [A], 3D reconstruction & 3D generative models [S]
- **Emerging architecture families** (each: what limitation of Transformers it targets, mechanism, evidence, open questions): structured state-space models (S4) → Mamba (selective SSM) → Mamba-2 (state-space duality) [A]; RetNet [R]; RWKV [R]; Hyena [R]; Transformer–SSM hybrids [A]; liquid neural networks [R]; JEPA / I-JEPA / V-JEPA and predictive representation learning [R]; world models [R]; energy-based learning revisited [R]; neural operators (FNO) & physics-informed NNs [S]; foundation models for scientific data (proteins, weather, materials) [S]

**Projects:** P9.1 image–text retrieval (train small CLIP) · P9.2 multimodal QA · P9.3 diffusion model implementation · P9.4 video understanding · P9.5 Transformer vs SSM controlled comparison.

---

### PHASE 10 — Reinforcement Learning  (`11_REINFORCEMENT_LEARNING`)
**Hours:** 110–150 · **Prereqs:** 2, 6 · **Target:** Level 4

Bandits (ε-greedy, UCB, Thompson sampling) [C] → MDPs [C] → Bellman equations (derived) [C] → dynamic programming (policy/value iteration) [C] → Monte Carlo [C] → TD learning [C] → SARSA & Q-learning [C] → function approximation & the deadly triad [A] → DQN and improvements (target nets, replay, Double/Dueling) [C] → policy gradients (REINFORCE derived, baselines) [C] → actor-critic, A2C/A3C [C] → TRPO/**PPO** [C] → SAC, TD3 [A] → model-based RL (Dyna, MuZero/Dreamer ideas), planning & MCTS [A] → offline RL (CQL, IQL) [A] → imitation learning (BC, DAgger) [A] → inverse RL [S] → multi-agent RL [S] → reward modeling & RLHF [C] → RL for reasoning models (verifiable rewards, GRPO-style) [A].

**Projects:** P10.1 bandit simulator · P10.2 grid-world (DP + Q-learning) · P10.3 DQN agent · P10.4 PPO control agent · P10.5 offline RL experiment.

---

### PHASE 11 — Agentic AI & Autonomous Systems  (`12_AGENTIC_AI`)
**Hours:** 60–90 · **Prereqs:** 8.6, solid engineering · **Target:** Level 4

- Agent = model + tools + memory + control loop; ReAct, plan-and-execute, reflection [C]
- Reasoning & planning strategies, search over thoughts [A]
- Tool calling, schemas, error recovery [C]
- Memory: short-term (context), long-term (vector/episodic/semantic), summarization [C]
- State management & workflow orchestration (graphs/state machines) [C]
- Multi-agent systems, communication, hierarchical agents [A]
- Computer-use, browser and coding agents [A]
- **Model Context Protocol (MCP)** and agent interoperability protocols [C]
- Human-in-the-loop design [C]
- Agent evaluation (task success, trajectories, cost), observability & tracing [C]
- Reliability, security, sandboxing, permissioning, prompt-injection containment [C]
- Frameworks surveyed (learned *after* building a raw loop yourself): LangGraph, LangChain, LlamaIndex, Hugging Face smolagents, AutoGen, CrewAI, provider-native agent SDKs [S]

**Projects:** P11.1 tool-using assistant (no framework) · P11.2 research agent · P11.3 multi-agent data analyst · P11.4 autonomous coding workflow in a sandbox · P11.5 agent evaluation & monitoring platform.

---

### PHASE 12 — MLOps, Production AI & Infrastructure  (`13_MLOPS`)
**Hours:** 100–140 · **Prereqs:** 4, 6 · **Target:** Level 4

- Serving: REST/gRPC, FastAPI, batching, async [C]; Docker [C]
- Experiment tracking (MLflow, W&B) [C]; model registry & versioning [C]; DVC [A]
- CI/CD for ML, automated testing of data/model/code [C]
- Pipelines & orchestration (Prefect/Airflow concepts) [A]; feature stores [S]
- Monitoring: data & concept drift detection, performance decay, logging, observability [C]
- Hardware & performance: GPU architecture, CUDA fundamentals, writing a simple kernel (Triton or CUDA) [A]; profiling [A]
- Distributed training: data parallel (DDP), model/tensor parallel, pipeline parallel, FSDP/ZeRO, DeepSpeed [A]
- Inference optimization: quantization, ONNX, TensorRT [A], vLLM (PagedAttention, continuous batching) [A], llama.cpp/GGUF [C], TGI [S]
- Cloud vs edge deployment, cost & latency optimization [A]

**Projects:** P12.1 production ML API · P12.2 MLOps pipeline · P12.3 monitoring dashboard · P12.4 locally hosted LLM service · P12.5 optimized inference (measured speed/memory gains) · P12.6 end-to-end deployed AI app.

---

### PHASE 13 — Responsible AI, Security & Governance  (`14_RESPONSIBLE_AI`)
**Hours:** 45–70 · **Prereqs:** 4, 6, 8 · **Target:** Level 4

Explainability (beyond SHAP: counterfactual explanations, concept-based) [C]; fairness definitions & impossibility results [C]; bias sources & mitigation [C]; privacy, differential privacy (DP-SGD) [A]; federated learning [A]; adversarial ML (FGSM, PGD, certified robustness [S]) [C]; robustness to shift [C]; data poisoning & backdoors [A]; model extraction [A]; membership inference [A]; prompt injection & jailbreaks [C]; model supply-chain security (pickle risks, safetensors, provenance) [C]; safety evaluation & red teaming [A]; governance (EU AI Act, NIST AI RMF, model cards, datasheets) [A]; responsible deployment [C].

**Project:** P13.1 AI model audit & evaluation toolkit.

---

### PHASE 14 — Research Scientist Track + Capstones  (`15_RESEARCH_LAB`)
**Hours:** 300–500 · Runs as a *habit* from Phase 4 onward and as a dedicated phase at the end · **Target:** Level 5–6

- Reading papers (three-pass method), building a paper-notes system [C]
- Finding research gaps; formulating falsifiable hypotheses [C]
- Reproducing published results; diagnosing reproduction failures [C]
- Baselines that are actually strong; ablation design [C]
- Statistically sound comparison: multiple seeds, confidence intervals, significance with multiple comparisons [C]
- Interpreting failed experiments; negative results [C]
- Modifying architectures; combining techniques; compute-efficient research on limited GPUs [A]
- Technical writing: reports, papers (LaTeX), figures; reproducible code releases [C]
- Evaluating research claims: benchmark contamination, cherry-picking, hype detection [C]
- Venues & sources: arXiv, OpenReview, Hugging Face Papers, Google Scholar, Semantic Scholar, NeurIPS/ICML/ICLR/CVPR/ACL/EMNLP proceedings

**Capstones (required):** C1 classical ML research · C2 deep learning research · C3 modern generative AI · C4 production-ready AI application · C5 original research with measurable, statistically supported improvement over a strong baseline (written up as a workshop-style paper).

---

## 4. Gap analysis (Task 2)

| Required area | Covered in | Status | Additions made |
|---|---|---|---|
| Classical AI | 0.2 | **Was missing** | Search, A*, minimax/MCTS, CSPs, logic, planning, Bayes nets |
| Classical ML | 4 | Covered | Kernel methods, recommender systems, learning to rank |
| Statistical learning | 2.7, 2.9, 4 | Partly | Learning theory (PAC/VC), bootstrap, model-comparison statistics |
| Optimization | 2.5 | **Thin** | Convexity, Lagrange/KKT, duality, Newton |
| Numerical computing | 2.2 | **Was missing** | Conditioning, stability, decompositions |
| Algorithms/DSA | 1.5 | **Was missing** | Complexity, data structures (links to your DSA notebooks) |
| Deep learning | 6 | Covered | Efficient training on small GPUs, training diagnostics |
| Modern architectures | 7, 8.2, 9 | Covered | Diffusion Transformers, SAM-style promptable models |
| Generative modeling | 8.1 | Covered | Classifier-free guidance, discrete diffusion LMs |
| LLMs | 8.2–8.6 | Covered | Scaling laws, data pipelines, decoding, vector index algorithms, model merging |
| Multimodal | 9 | Covered | — |
| RL | 10 | Covered | Deadly triad, RL with verifiable rewards |
| Agentic AI | 11 | Covered | Raw agent loop before frameworks |
| MLOps | 12 | Covered | Triton/CUDA kernel, profiling |
| AI security | 13 | Covered | Model supply chain (pickle/safetensors), red teaming |
| Research methods | 14 | Covered | Benchmark contamination, negative results |
| Emerging directions | 9, Radar | Covered | Mechanistic interpretability, test-time compute, time-series foundation models |
| Data-centric AI | 3 | **Was missing** | Label noise, confident learning, datasheets |
| Interpretability (mechanistic) | 8.3 | **Was missing** | Probing, sparse autoencoders |
| Continual / meta-learning | 4.5 (online), Radar | Thin | Meta-learning & continual learning tracked as [S]/[R] in radar |

---

## 5. Learning schedules (Task 6)

All schedules keep the same *order*; they differ in depth and pace. Assessments gate progression in every schedule.

### Option A — 6-month intensive (≈40–45 h/week, ≈1,000–1,100 h)
Realistic only if studying full-time. **Covers core ([C]) topics of Phases 0–8 + essentials of 12; treats 5, 9, 10, 11, 13 at awareness level; Phase 14 research is *not* achievable** — you'd finish as a strong junior practitioner, not a researcher.

| Month | Focus |
|---|---|
| 1 | Phase 0 (core), Phase 1 (core + NumPy/Pandas), start Phase 2 linear algebra |
| 2 | Phase 2 (core: LA, calculus, probability, stats, info theory) |
| 3 | Phase 3 + Phase 4 (supervised, validation, evaluation) |
| 4 | Phase 4 (trees/boosting, unsupervised) + Phase 6 |
| 5 | Phase 7a/7b core + Phase 8.2 Transformers + mini-GPT |
| 6 | Phase 8.5–8.6 (LoRA, RAG, eval) + Phase 12 basics + one capstone |

### Option B — 12-month balanced (≈25–30 h/week, ≈1,400 h)
Core + most [A] topics; [S]/[R] selectively; one research-style capstone.

| Months | Focus |
|---|---|
| 1 | Phase 0 + Phase 1 |
| 2–3 | Phase 2 (+ finish Phase 1 scientific Python) |
| 4 | Phase 3 + start Phase 4 |
| 5–6 | Phase 4 complete; Phase 13 fairness/interpretability in parallel |
| 7 | Phase 6 (+ Phase 5 VI/conformal/time-series essentials) |
| 8 | Phase 7a + 7b |
| 9–10 | Phase 8 |
| 11 | Phase 10 essentials + Phase 11 + Phase 9 overview |
| 12 | Phase 12 + 2 capstones |

### Option C — 18–24-month mastery (≈18–25 h/week, ≈1,900–2,700 h) — **recommended**
Every phase to its target mastery, full research track and all five capstones.

| Months | Focus |
|---|---|
| 1–2 | Phase 0 + Phase 1 (with DSA) |
| 3–5 | Phase 2 (full, incl. optimization & learning theory) |
| 6 | Phase 3 |
| 7–9 | Phase 4 (+ paper-reading habit begins; Phase 13 fairness in parallel) |
| 10–11 | Phase 5 |
| 12–13 | Phase 6 (+ Phase 12 basics in parallel: Git, Docker, FastAPI, MLflow) |
| 14–15 | Phase 7a, 7b, Unit 6.G |
| 16–18 | Phase 8 |
| 19 | Phase 10 |
| 20 | Phase 9 + Phase 11 |
| 21 | Phase 12 (advanced) + Phase 13 (security) |
| 22–24 | Phase 14: reproductions, capstones C1–C5, writing |

---

## 6. Assessment gates

A phase is complete when **all** hold:
1. Conceptual test ≥ 80%.
2. Mathematical assessment: derivations reproduced without notes.
3. Coding assessment: from-scratch implementation passes tests; library implementation matches it numerically.
4. At least one project passes the project rubric (`PROJECTS/PROJECT_TEMPLATE.md`).
5. (From Phase 4 on) one paper discussion completed.
6. Core topics recorded at the phase's target level in `PROGRESS.md`.
