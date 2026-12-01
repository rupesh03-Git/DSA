# Progressive Project Portfolio

> Every project follows `PROJECT_TEMPLATE.md` (18 sections + viva questions).
> Levels: 🟢 Beginner · 🟡 Intermediate · 🟠 Advanced · 🔴 Research.
> Rule: **no API-wrapper projects**. Each project has a from-scratch component that exposes the internals.
> Datasets listed are real and public; exact dataset pages are linked in each project's own README when the project starts (and checked then).

## Portfolio map

| ID | Project | Level | Phase | From-scratch component | Data (source) |
|---|---|---|---|---|---|
| P0 | Rule-based vs learned classifier | 🟢 | 0 | Hand-written rules engine + tiny logistic regression | SMS Spam Collection (UCI) |
| P0b | A* path-finder + MCTS tic-tac-toe | 🟢 | 0 | Both algorithms | Generated grids/games |
| P1.1 | Python data-analysis toolkit (installable package + tests) | 🟢 | 1 | Stats functions without Pandas | Any CSV (e.g., UCI Wine Quality) |
| P1.2 | CSV/Excel processing system | 🟢 | 1 | Schema inference & validation | Public government open-data CSVs |
| P1.3 | EDA application | 🟢 | 1 | Auto-profiling report | UCI Adult |
| P1.4 | Visualization dashboard | 🟢 | 1 | — (focus on design) | Your own P1.3 output |
| P1.5 | Data ingestion pipeline (API → validate → SQLite) | 🟢 | 1 | Retry/backoff, idempotent loads | A free public JSON API |
| P2.1 | Statistical analysis library | 🟢 | 2 | Everything (mean → regression) | Simulated + UCI |
| P2.2 | Linear algebra from scratch | 🟡 | 2 | Gaussian elimination, QR, power iteration, SVD | Synthetic matrices |
| P2.3 | Optimizer visualizer | 🟡 | 2 | GD, momentum, Newton, Adam | Analytic test functions (Rosenbrock…) |
| P2.4 | Distribution simulator + CLT | 🟢 | 2 | Inverse-CDF & rejection sampling | Simulated |
| P2.5 | Hypothesis-testing toolkit | 🟡 | 2 | t/χ²/permutation/bootstrap, power | Simulated + real A/B-style data |
| P3.1 | End-to-end EDA | 🟢 | 3 | — | Kaggle: House Prices |
| P3.2 | Automated cleaning pipeline | 🟡 | 3 | Custom sklearn transformers | UCI Adult (has missing values) |
| P3.3 | Feature-engineering framework | 🟡 | 3 | Target encoder with CV-safe fitting | Kaggle: Home Credit Default Risk |
| P3.4 | Data-quality monitor | 🟡 | 3 | Drift stats (PSI, KS) | Time-split of any tabular set |
| P3.5 | Reusable dataset-prep pipeline | 🟡 | 3 | Versioned with DVC | Any of the above |
| P4.1 | House price prediction | 🟡 | 4 | OLS/Ridge/Lasso from scratch | Kaggle: House Prices |
| P4.2 | Customer churn | 🟡 | 4 | Logistic regression + trees from scratch | Kaggle: Telco Customer Churn |
| P4.3 | Credit risk with calibration & cost-based threshold | 🟡 | 4 | Calibration curves, threshold search | UCI Statlog (German Credit) |
| P4.4 | Customer segmentation | 🟡 | 4 | K-Means, GMM-EM, PCA from scratch | UCI Online Retail (RFM features) |
| P4.5 | Fraud detection (0.17% positives) | 🟠 | 4 | PR-AUC analysis, cost-sensitive boosting | Kaggle: Credit Card Fraud (ULB) |
| P4.6 | Anomaly detection | 🟡 | 4 | Isolation Forest from scratch | Same + synthetic |
| P4.7 | Ensemble competition | 🟠 | 4 | Stacking with OOF predictions | A live or recent Kaggle tabular competition |
| P4.8 | End-to-end reproducible ML system | 🟠 | 4 | Nested CV, seeded, tracked | Your choice |
| P5.1 | Financial time-series forecasting (honest backtest) | 🟠 | 5 | ARIMA via statsmodels + walk-forward CV by hand | Public daily price data |
| P5.2 | Predictive maintenance (RUL) | 🟠 | 5 | Survival + regression framing | NASA C-MAPSS turbofan |
| P5.3 | Bayesian prediction system | 🟠 | 5 | Bayesian LR + MCMC from scratch | Small medical/tabular set |
| P5.4 | Causal analysis | 🟠 | 5 | IPW, matching, DiD | LaLonde job-training data |
| P5.5 | Uncertainty-aware predictor | 🟠 | 5 | Split & conformalized quantile regression | Any regression set |
| P6.1 | NN from scratch (NumPy) + autograd engine | 🟡 | 6 | Everything incl. gradient check | MNIST |
| P6.2–6.3 | Binary & multiclass nets | 🟡 | 6 | Custom training loop | Fashion-MNIST, CIFAR-10 |
| P6.4 | Reusable PyTorch training framework | 🟠 | 6 | Callbacks, AMP, grad accumulation | — |
| P6.5 | Experiment tracking & checkpoint system | 🟠 | 6 | Resume-exact training | — |
| P6.G | Graph-based recommendation engine | 🟠 | 6.G | GCN/GraphSAGE layer from scratch | MovieLens |
| P7.1 | Image classifier (CNN vs ResNet vs ViT) | 🟡 | 7a | ResNet block, patch embedding | Oxford-IIIT Pets |
| P7.2 | Object detection | 🟠 | 7a | IoU, NMS, mAP from scratch | Pascal VOC / small COCO subset |
| P7.3 | Medical image segmentation | 🟠 | 7a | U-Net + Dice loss | Kvasir-SEG / Medical Segmentation Decathlon task |
| P7.4 | Sentiment analysis (TF-IDF → LSTM → encoder) | 🟡 | 7b | TF-IDF & LSTM cell | IMDB reviews |
| P7.5 | Named entity recognition | 🟠 | 7b | BiLSTM-CRF or token classifier + span F1 | CoNLL-2003 |
| P7.6 | Speech recognition | 🟠 | 7b | Mel-spectrogram pipeline, CTC decoding | Speech Commands → LibriSpeech subset |
| P8.1 | Train a miniature GPT | 🟠 | 8 | BPE tokenizer + Transformer + KV-cache sampling | Tiny Shakespeare → TinyStories |
| P8.2 | Document QA (your own retriever) | 🟠 | 8 | BM25 + dense retrieval + HNSW-style index | Your PDFs / Wikipedia subset |
| P8.3 | LoRA / QLoRA fine-tune | 🟠 | 8 | LoRA layer from scratch, then PEFT | An instruction dataset from HF Hub |
| P8.4 | Domain RAG with evaluation | 🟠 | 8 | Reranker, eval harness | Domain corpus (e.g., bioinformatics papers) |
| P8.5 | LLM evaluation framework | 🟠 | 8 | Metrics, judge calibration, contamination checks | Public benchmarks |
| P8.6 | Controlled open-weight model comparison | 🔴 | 8 | Statistical comparison protocol | Same |
| P8.7 | VAE → DDPM on small images | 🟠 | 8 | Both, from scratch | MNIST / CIFAR-10 |
| P9.1 | Image–text retrieval (mini-CLIP) | 🟠 | 9 | InfoNCE training | Flickr8k / COCO captions |
| P9.2 | Multimodal QA | 🔴 | 9 | LLaVA-style projector training | Small VQA subset |
| P9.3 | Diffusion model + classifier-free guidance | 🔴 | 9 | U-Net denoiser, DDIM sampler | CIFAR-10 / CelebA subset |
| P9.4 | Video understanding | 🟠 | 9 | Frame sampling + temporal pooling/attention | UCF101 subset |
| P9.5 | Transformer vs SSM comparison | 🔴 | 9 | Minimal selective SSM | Synthetic long-range tasks + small LM |
| P10.1–10.5 | Bandits → grid-world → DQN → PPO → offline RL | 🟡→🔴 | 10 | All algorithms | Gymnasium, Minari datasets |
| P11.1 | Tool-using assistant (no framework) | 🟠 | 11 | Agent loop, tool schemas | — |
| P11.2 | Research agent | 🟠 | 11 | Planner + citation verification | arXiv API |
| P11.3 | Multi-agent data analyst | 🟠 | 11 | Sandboxed code execution | Your Phase 4 datasets |
| P11.4 | Autonomous coding workflow | 🔴 | 11 | Test-driven agent loop in container | Small repos |
| P11.5 | Agent evaluation & monitoring platform | 🔴 | 11 | Trajectory metrics, tracing | Your agents |
| P12.1–12.6 | API → pipeline → monitoring → local LLM → optimized inference → deployed app | 🟡→🔴 | 12 | Drift detector, quantization benchmark | Earlier projects' models |
| P13.1 | AI audit & evaluation toolkit | 🔴 | 13 | Fairness metrics, FGSM/PGD, membership inference | Adult, CIFAR-10, your LLM app |
| C1–C5 | Capstones | 🔴 | 14 | See below | — |

## Capstones (Phase 14)

| ID | Capstone | Requirement |
|---|---|---|
| C1 | Classical ML research | Rigorous benchmark study (e.g., when does boosting beat tabular DL?) with ≥5 seeds, CIs, significance |
| C2 | Deep learning research | Reproduce a paper's key table, then ablate one design choice |
| C3 | Generative AI | Train/fine-tune a generative model with a novel training or sampling modification |
| C4 | Production AI application | Deployed, monitored, tested, documented, cost/latency measured |
| C5 | Original research | Hypothesis-driven improvement over a strong baseline, written up as a workshop-style paper with code release |

## Personal angle
Where a project leaves the data open, prefer datasets from a domain you know (biology, finance, healthcare, etc.). Domain knowledge is the most common source of original research ideas for C5.
