# Curated Resources — by Phase

> Selection rule: few, high-quality, in learning order. **E** = essential, **S** = supplementary.
> Difficulty: B = beginner, I = intermediate, A = advanced. Cost: all listed are **free** unless marked (paid print editions of free books are ignored).
> Link status: every URL below was checked with an automated HTTP request on **2026-12-01** (see `RESOURCES/link_check_2026-12-01.txt`). Re-run `RESOURCES/check_links.sh` periodically.
> Note: **Papers With Code was shut down by Meta in July 2025**; use Hugging Face Papers (https://huggingface.co/papers) for "papers + code + trending" instead.

---

## Phase 0 — AI Fundamentals & Classical AI
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | *Artificial Intelligence: A Modern Approach* (Russell & Norvig) — book site (book is paid; site has code & slides) | https://aima.cs.berkeley.edu/ | B–I | Agents, search, logic, planning, probability | E (reference) |
| 2 | UC Berkeley CS188 Intro to AI | https://inst.eecs.berkeley.edu/~cs188/ | B–I | Search, CSPs, MDPs, Bayes nets, Pacman projects | E |
| 3 | MIT 6.034 Artificial Intelligence (Winston, OCW) | https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/ | B | Classical AI lectures | S |
| 4 | Google ML Crash Course | https://developers.google.com/machine-learning/crash-course | B | ML vocabulary, framing problems | E |

## Phase 1 — Python & Programming
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | Official Python Tutorial | https://docs.python.org/3/tutorial/ | B | Language core | E |
| 2 | MIT "The Missing Semester of Your CS Education" | https://missing.csail.mit.edu/ | B | Shell, Git, debugging, tooling | E |
| 3 | Pro Git (book) | https://git-scm.com/book/en/v2 | B | Git | S |
| 4 | *Python Data Science Handbook* (VanderPlas) | https://jakevdp.github.io/PythonDataScienceHandbook/ | B–I | NumPy, Pandas, Matplotlib, intro sklearn | E |
| 5 | NumPy documentation (user guide) | https://numpy.org/doc/stable/user/ | B–I | Broadcasting, ndarray internals | E |
| 6 | pandas user guide | https://pandas.pydata.org/docs/user_guide/index.html | B–I | Pandas | E |
| 7 | SQLBolt interactive SQL | https://sqlbolt.com/ | B | SQL | E |
| 8 | Kaggle Learn (Python, Pandas, SQL micro-courses) | https://www.kaggle.com/learn | B | Practice | S |
| 9 | pytest documentation | https://docs.pytest.org/ | B | Testing | S |

## Phase 2 — Mathematics
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | 3Blue1Brown — Essence of Linear Algebra | https://www.3blue1brown.com/topics/linear-algebra | B | Geometric intuition | E (first) |
| 2 | MIT 18.06SC Linear Algebra (Strang) | https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/ | I | Full LA course with problem sets | E |
| 3 | *Mathematics for Machine Learning* (Deisenroth, Faisal, Ong) | https://mml-book.github.io/ | I | LA, calculus, probability, optimization → ML | E (spine) |
| 4 | 3Blue1Brown — Essence of Calculus | https://www.3blue1brown.com/topics/calculus | B | Intuition | E |
| 5 | MIT 18.02SC Multivariable Calculus | https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/ | I | Partial derivatives, gradients | S |
| 6 | "The Matrix Calculus You Need for Deep Learning" (Parr & Howard) | https://arxiv.org/abs/1802.01528 | I | Matrix calculus | E |
| 7 | MIT 18.05 Intro to Probability & Statistics | https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/ | B–I | Probability, Bayesian & frequentist stats | E |
| 8 | Seeing Theory (Brown Univ.) | https://seeing-theory.brown.edu/ | B | Visual probability/stats | S |
| 9 | *OpenIntro Statistics* | https://www.openintro.org/book/os/ | B | Inference, testing | S |
| 10 | *Information Theory, Inference, and Learning Algorithms* (MacKay) | https://www.inference.org.uk/itprnn/book.html | A | Information theory, Bayesian inference | S |
| 11 | *Convex Optimization* (Boyd & Vandenberghe) | https://web.stanford.edu/~boyd/cvxbook/ | A | Convexity, duality, KKT | S |

## Phase 3 — Data Science & Engineering
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | scikit-learn: Pipelines & composite estimators | https://scikit-learn.org/stable/modules/compose.html | I | Leakage-safe preprocessing | E |
| 2 | scikit-learn: Preprocessing data | https://scikit-learn.org/stable/modules/preprocessing.html | B–I | Scaling, encoding | E |
| 3 | Kaggle Learn: Data Cleaning / Feature Engineering | https://www.kaggle.com/learn | B | Practice | E |
| 4 | DVC documentation | https://dvc.org/doc | I | Data versioning | S |
| 5 | Apache Spark docs | https://spark.apache.org/docs/latest/ | I | Large-scale processing | S |
| 6 | Datasheets for Datasets (Gebru et al.) | https://arxiv.org/abs/1803.09010 | B | Data documentation | S |

## Phase 4 — Classical ML
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | *An Introduction to Statistical Learning* (ISL/ISLP, with Python) | https://www.statlearning.com/ | B–I | Regression → trees → SVM → unsupervised | E (spine) |
| 2 | Stanford CS229 Machine Learning | https://cs229.stanford.edu/ | I–A | Derivations, theory | E |
| 3 | *The Elements of Statistical Learning* | https://hastie.su.domains/ElemStatLearn/ | A | Deep theory reference | S |
| 4 | scikit-learn User Guide | https://scikit-learn.org/stable/user_guide.html | I | Algorithms + practical notes | E |
| 5 | *Probabilistic Machine Learning* (Murphy), Books 1 & 2 | https://probml.github.io/pml-book/ | I–A | Probabilistic view of everything | S (reference) |
| 6 | *Interpretable Machine Learning* (Molnar) | https://christophm.github.io/interpretable-ml-book/ | I | PDP, SHAP, LIME | E |
| 7 | XGBoost paper (Chen & Guestrin) | https://arxiv.org/abs/1603.02754 | I | Boosting | E |
| 8 | Optuna docs | https://optuna.readthedocs.io/ | I | Bayesian HPO | S |

## Phase 5 — Advanced ML
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | *Pattern Recognition and Machine Learning* (Bishop) — free PDF from Microsoft Research | https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/ | A | Graphical models, EM, VI, GPs | E |
| 2 | *Gaussian Processes for Machine Learning* (Rasmussen & Williams) | http://gaussianprocess.org/gpml/ | A | GPs | S |
| 3 | Introduction to Causal Inference (Brady Neal) | https://www.bradyneal.com/causal-inference-course | I | DAGs, identification, estimation | E |
| 4 | *Causal Inference: What If* (Hernán & Robins) | https://miguelhernan.org/whatifbook | A | Epidemiological causal inference | S |
| 5 | *Forecasting: Principles and Practice* 3rd ed. (Hyndman & Athanasopoulos) | https://otexts.com/fpp3/ | B–I | ARIMA, ETS, evaluation | E |
| 6 | A Gentle Introduction to Conformal Prediction (Angelopoulos & Bates) | https://arxiv.org/abs/2107.07511 | I | Conformal prediction | E |

## Phase 6 — Deep Learning Foundations
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | 3Blue1Brown — Neural Networks | https://www.3blue1brown.com/topics/neural-networks | B | Intuition for backprop | E (first) |
| 2 | Andrej Karpathy — Neural Networks: Zero to Hero | https://karpathy.ai/zero-to-hero.html | B–I | micrograd → makemore → GPT | E |
| 3 | *Understanding Deep Learning* (Prince) | https://udlbook.github.io/udlbook/ | I | Modern DL textbook with notebooks | E (spine) |
| 4 | *Dive into Deep Learning* (d2l.ai) | https://d2l.ai/ | I | Runnable PyTorch chapters | S |
| 5 | *Deep Learning* (Goodfellow, Bengio, Courville) | https://www.deeplearningbook.org/ | A | Theory reference | S |
| 6 | PyTorch Tutorials | https://pytorch.org/tutorials/ | B–I | Framework | E |
| 7 | JAX documentation | https://docs.jax.dev/en/latest/ | A | grad/jit/vmap | S |
| 8 | Practical Deep Learning for Coders (fast.ai) | https://course.fast.ai/ | B | Top-down practice | S |
| 9 | Stanford CS224W Machine Learning with Graphs | https://web.stanford.edu/class/cs224w/ | I–A | GNNs (Unit 6.G) | E for 6.G |
| 10 | PyTorch Geometric docs | https://pytorch-geometric.readthedocs.io/ | I | GNN implementation | S |

## Phase 7a — Computer Vision
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | Stanford CS231n | https://cs231n.stanford.edu/ | I | CNNs, detection, segmentation | E |
| 2 | Deep Residual Learning (ResNet) | https://arxiv.org/abs/1512.03385 | I | Residual nets | E |
| 3 | An Image is Worth 16x16 Words (ViT) | https://arxiv.org/abs/2010.11929 | I | ViT | E |
| 4 | U-Net | https://arxiv.org/abs/1505.04597 | I | Segmentation | E |
| 5 | torchvision docs | https://pytorch.org/vision/stable/index.html | I | Models, transforms, datasets | S |

## Phase 7b — NLP, Speech & Audio
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | Stanford CS224n | https://web.stanford.edu/class/cs224n/ | I | Word vectors → Transformers | E |
| 2 | *Speech and Language Processing* (Jurafsky & Martin, 3rd ed. draft) | https://web.stanford.edu/~jurafsky/slp3/ | I | NLP + speech textbook | E |
| 3 | The Illustrated Transformer (Alammar) | https://jalammar.github.io/illustrated-transformer/ | B | Visual intuition | E |
| 4 | Hugging Face LLM Course | https://huggingface.co/learn/llm-course | B–I | Transformers library, fine-tuning | E |
| 5 | Hugging Face Audio Course | https://huggingface.co/learn/audio-course | I | ASR, TTS, audio classification | E (audio) |
| 6 | Word2Vec paper | https://arxiv.org/abs/1301.3781 | I | Embeddings | S |

## Phase 8 — Generative AI & LLMs
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | Attention Is All You Need | https://arxiv.org/abs/1706.03762 | I | Transformer | E |
| 2 | The Annotated Transformer (Harvard NLP) | https://nlp.seas.harvard.edu/annotated-transformer/ | I | Line-by-line implementation | E |
| 3 | nanoGPT (Karpathy) | https://github.com/karpathy/nanoGPT | I | Mini-GPT training | E |
| 4 | minbpe (Karpathy) | https://github.com/karpathy/minbpe | I | BPE tokenizer | E |
| 5 | Stanford CS336 Language Modeling from Scratch | https://stanford-cs336.github.io/spring2025/ | A | Full LM stack | E (advanced) |
| 6 | Stanford CS236 Deep Generative Models (course notes) | https://deepgenerativemodels.github.io/ | A | VAEs, GANs, flows, EBMs, diffusion | E |
| 7 | Denoising Diffusion Probabilistic Models (DDPM) | https://arxiv.org/abs/2006.11239 | A | Diffusion | E |
| 8 | Lilian Weng — "What are Diffusion Models?" | https://lilianweng.github.io/posts/2021-07-11-diffusion-models/ | I–A | Diffusion derivations | E |
| 9 | Hugging Face Diffusion Models Class | https://github.com/huggingface/diffusion-models-class | I | Practical diffusion | S |
| 10 | LoRA paper | https://arxiv.org/abs/2106.09685 | I | PEFT | E |
| 11 | QLoRA paper | https://arxiv.org/abs/2305.14314 | I | 4-bit fine-tuning | E |
| 12 | DPO paper | https://arxiv.org/abs/2305.18290 | A | Preference optimization | E |
| 13 | Hugging Face PEFT docs | https://huggingface.co/docs/peft | I | LoRA/adapters | E |
| 14 | Hugging Face TRL docs | https://huggingface.co/docs/trl | I | SFT, DPO, GRPO trainers | E |
| 15 | Hugging Face Transformers docs | https://huggingface.co/docs/transformers | I | Ecosystem | E |
| 16 | Hugging Face Diffusers docs | https://huggingface.co/docs/diffusers | I | Diffusion pipelines | S |
| 17 | Retrieval-Augmented Generation (Lewis et al.) | https://arxiv.org/abs/2005.11401 | I | RAG | E |

## Phase 9 — Multimodal & Emerging
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | CLIP paper | https://arxiv.org/abs/2103.00020 | I | Contrastive image–text | E |
| 2 | LLaVA (Visual Instruction Tuning) | https://arxiv.org/abs/2304.08485 | I | VLM recipe | E |
| 3 | Latent Diffusion (Stable Diffusion) | https://arxiv.org/abs/2112.10752 | A | Text-to-image | E |
| 4 | Mamba | https://arxiv.org/abs/2312.00752 | A | Selective SSMs | E |
| 5 | Mamba-2 (Transformers are SSMs) | https://arxiv.org/abs/2405.21060 | A | State-space duality | S |
| 6 | NeRF | https://arxiv.org/abs/2003.08934 | A | Neural rendering | S |
| 7 | 3D Gaussian Splatting | https://arxiv.org/abs/2308.04079 | A | Real-time radiance fields | S |
| 8 | I-JEPA | https://arxiv.org/abs/2301.08243 | A | Joint-embedding predictive architectures | S |

## Phase 10 — Reinforcement Learning
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | *Reinforcement Learning: An Introduction* (Sutton & Barto, 2nd ed.) | http://incompleteideas.net/book/the-book-2nd.html | I | Foundations (spine) | E |
| 2 | David Silver's RL course | https://www.davidsilver.uk/teaching/ | I | Lectures | E |
| 3 | OpenAI Spinning Up | https://spinningup.openai.com/ | I | Deep RL algorithms, key papers | E |
| 4 | Hugging Face Deep RL Course | https://huggingface.co/learn/deep-rl-course | B–I | Hands-on | S |
| 5 | UC Berkeley CS285 Deep RL | https://rail.eecs.berkeley.edu/deeprlcourse/ | A | Advanced deep RL | S |
| 6 | Gymnasium | https://gymnasium.farama.org/ | B | Environments | E |
| 7 | PPO paper | https://arxiv.org/abs/1707.06347 | A | PPO | E |

## Phase 11 — Agentic AI
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | ReAct paper | https://arxiv.org/abs/2210.03629 | I | Reason + act loop | E |
| 2 | Model Context Protocol docs | https://modelcontextprotocol.io/ | I | MCP | E |
| 3 | Hugging Face Agents Course | https://huggingface.co/learn/agents-course | B–I | Agents, smolagents, frameworks | E |
| 4 | Anthropic — "Building effective agents" | https://www.anthropic.com/engineering/building-effective-agents | I | Agent design patterns | E |
| 5 | LangGraph docs | https://langchain-ai.github.io/langgraph/ | I | Stateful agent graphs | S |
| 6 | LlamaIndex docs | https://docs.llamaindex.ai/ | I | Retrieval/agent framework | S |

## Phase 12 — MLOps & Infrastructure
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | Made With ML (Goku Mohandas) | https://madewithml.com/ | I | End-to-end MLOps | E |
| 2 | DataTalksClub MLOps Zoomcamp | https://github.com/DataTalksClub/mlops-zoomcamp | I | Tracking, orchestration, deployment | E |
| 3 | FastAPI docs | https://fastapi.tiangolo.com/ | B | Serving | E |
| 4 | Docker Get Started | https://docs.docker.com/get-started/ | B | Containers | E |
| 5 | MLflow docs | https://mlflow.org/docs/latest/ | I | Tracking, registry | E |
| 6 | vLLM docs | https://docs.vllm.ai/ | A | LLM serving | S |
| 7 | llama.cpp | https://github.com/ggml-org/llama.cpp | I | Local/CPU inference, GGUF | E |
| 8 | PyTorch distributed overview | https://pytorch.org/tutorials/beginner/dist_overview.html | A | DDP, FSDP | S |
| 9 | Triton language tutorials | https://triton-lang.org/main/getting-started/tutorials/index.html | A | GPU kernels in Python | S |
| 10 | Hugging Face "Ultra-Scale Playbook" | https://huggingface.co/spaces/nanotron/ultrascale-playbook | A | Parallelism strategies | S |

## Phase 13 — Responsible AI & Security
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | *Fairness and Machine Learning* (Barocas, Hardt, Narayanan) | https://fairmlbook.org/ | I | Fairness theory | E |
| 2 | NIST AI Risk Management Framework | https://www.nist.gov/itl/ai-risk-management-framework | B | Governance | E |
| 3 | OWASP Top 10 for LLM Applications | https://genai.owasp.org/llm-top-10/ | B–I | LLM security | E |
| 4 | Explaining and Harnessing Adversarial Examples (FGSM) | https://arxiv.org/abs/1412.6572 | I | Adversarial ML | E |
| 5 | Deep Learning with Differential Privacy (DP-SGD) | https://arxiv.org/abs/1607.00133 | A | Privacy | S |
| 6 | Model Cards for Model Reporting | https://arxiv.org/abs/1810.03993 | B | Documentation | S |

## Phase 14 — Research
| # | Resource | URL | Diff | Topics | E/S |
|---|---|---|---|---|---|
| 1 | "How to Read a Paper" (S. Keshav) | https://web.stanford.edu/class/ee384m/Handouts/HowtoReadPaper.pdf | B | Three-pass method | E |
| 2 | arXiv (cs.LG, cs.CL, cs.CV, stat.ML) | https://arxiv.org/ | — | Preprints | E |
| 3 | OpenReview | https://openreview.net/ | — | Reviews for ICLR/NeurIPS etc. | E |
| 4 | Hugging Face Papers | https://huggingface.co/papers | — | Daily papers + linked models/code | E |
| 5 | Semantic Scholar | https://www.semanticscholar.org/ | — | Citation graphs | S |
| 6 | Google Scholar | https://scholar.google.com/ | — | Search, alerts | S |
| 7 | Distill (archive) | https://distill.pub/ | I | Exemplary explanatory research | S |
| 8 | Lilian Weng's blog | https://lilianweng.github.io/ | I–A | High-quality literature surveys | S |

---

## Dataset sources (used across projects)
| Source | URL |
|---|---|
| UCI Machine Learning Repository | https://archive.ics.uci.edu/ |
| Kaggle Datasets | https://www.kaggle.com/datasets |
| Kaggle Competitions | https://www.kaggle.com/competitions |
| Hugging Face Datasets | https://huggingface.co/datasets |
| OpenML | https://www.openml.org/ |
| Google Dataset Search | https://datasetsearch.research.google.com/ |
| DrivenData | https://www.drivendata.org/ |

Compute: Google Colab (https://colab.research.google.com/) and Kaggle Notebooks (free GPU quotas) — no paid GPU assumed anywhere in this curriculum.
