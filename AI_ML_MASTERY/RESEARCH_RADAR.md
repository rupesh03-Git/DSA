# RESEARCH RADAR

> A living tracker of models, methods and research directions, **connected back to the curriculum** rather than added to it.
> Rule: new developments enter the core curriculum only when they become *established* AND rest on concepts already taught.

## Maturity labels
| Label | Meaning | Curriculum action |
|---|---|---|
| 🟩 **Established** | Widely reproduced, in textbooks/standard libraries | Taught in its phase |
| 🟦 **Production-ready** | Shipped in major open-source stacks; evidence strong but still evolving | Taught as [A] in its phase |
| 🟨 **Emerging research** | Strong papers, active follow-ups, not yet settled | Discussed as [R]; optional deep dive |
| 🟥 **Experimental / speculative** | Single papers, unreplicated claims, or hype | Track only |

**When to learn:** `NOW` (current phase) · `PHASE n` (when you reach it) · `LATER` (after core mastery) · `WATCH` (track only).

## Source policy
Primary sources only: papers (arXiv/OpenReview/proceedings), official model cards and technical reports, official GitHub repositories, official engineering blogs. Benchmark claims from vendors are recorded as *claims* until independently reproduced. Papers With Code was discontinued in July 2025 — use Hugging Face Papers and the original repositories.

## Update procedure (each review)
1. Sweep: Hugging Face Papers (daily), arXiv cs.LG/cs.CL/cs.CV listings, OpenReview for current conference cycle, official blogs/model cards of major labs.
2. Admit an entry only if it answers *what problem does it solve and how is it different*.
3. Fill the entry card, assign maturity + when-to-learn, link to curriculum section.
4. Add a dated line to the **Research Log** at the bottom.
5. Re-label older entries whose maturity has changed.

---

## Entry card template
```
### <Name> — <release date> — <organization>
- Category: model family | architecture | training | optimization | inference | fine-tuning | multimodal | reasoning | agents | benchmark | implementation
- Maturity: 🟩/🟦/🟨/🟥 · Learn: NOW/PHASE n/LATER/WATCH · Curriculum link: §x.y
- Architecture:
- Core innovation:
- Problem solved:
- Difference from predecessors:
- Technical contribution:
- Limitations / open questions:
- Hardware requirements:
- Practical applications:
- Primary sources:
```

---

## A. Architectures

### Transformer (Vaswani et al.) — 2017 — Google
- Maturity 🟩 · Learn PHASE 8 · §8.2
- Core innovation: replaces recurrence with attention, enabling parallel training over sequences.
- Limitation: O(n²) attention cost in sequence length; KV-cache memory grows linearly with context.
- Source: https://arxiv.org/abs/1706.03762

### Grouped-Query Attention (GQA) — 2023 — Google Research
- Maturity 🟩 · Learn PHASE 8 · §8.2
- Innovation: groups of query heads share one key/value head, interpolating between multi-head and multi-query attention.
- Problem solved: KV-cache memory and bandwidth at inference, with less quality loss than MQA.
- Source: https://arxiv.org/abs/2305.13245

### Multi-head Latent Attention (MLA) — 2024 — DeepSeek-AI (introduced in DeepSeek-V2)
- Maturity 🟦 · Learn PHASE 8 · §8.2
- Innovation: compresses keys/values into a low-rank latent vector that is cached instead of full K/V.
- Problem solved: much smaller KV cache than MHA/GQA while keeping quality.
- Limitation: more complex interaction with RoPE (uses a decoupled RoPE component).
- Source: https://arxiv.org/abs/2405.04434

### Mixture of Experts (sparse MoE) — 2017→2021+ — Google (Shazeer et al.; Switch Transformer), Mistral (Mixtral), DeepSeek
- Maturity 🟦 · Learn PHASE 8 · §8.2
- Innovation: router activates a small subset of expert FFNs per token → total parameters ≫ active parameters.
- Problem solved: more capacity per FLOP.
- Limitations: load balancing, routing instability, high memory (all experts must be stored), harder fine-tuning.
- Sources: https://arxiv.org/abs/2101.03961 · https://arxiv.org/abs/2401.04088

### FlashAttention 1/2/3 — 2022/2023/2024 — Dao et al.
- Maturity 🟩 · Learn PHASE 8 (concept), PHASE 12 (kernels)
- Innovation: exact attention computed in tiles held in on-chip SRAM, avoiding materializing the n×n matrix in HBM (IO-awareness).
- Problem solved: attention memory O(n²)→O(n) and large wall-clock speedups; not an approximation.
- Sources: https://arxiv.org/abs/2205.14135 · https://arxiv.org/abs/2307.08691 · https://arxiv.org/abs/2407.08608

### Structured State-Space Models: S4 → Mamba → Mamba-2 — 2021/2023/2024 — Gu, Dao et al.
- Maturity 🟨 (hybrids trending 🟦) · Learn PHASE 9 · §9
- Innovation: linear-time sequence models; Mamba makes SSM parameters input-dependent ("selective"); Mamba-2 shows a duality between SSMs and a form of linear attention.
- Problem solved: quadratic attention cost; constant-size recurrent state at inference.
- Limitations: weaker at precise in-context recall/copying than attention; hence Transformer–SSM hybrids.
- Sources: https://arxiv.org/abs/2111.00396 · https://arxiv.org/abs/2312.00752 · https://arxiv.org/abs/2405.21060

### RWKV / RetNet / Hyena — 2023 — various
- Maturity 🟨 · Learn PHASE 9 · §9
- Common theme: recover RNN-like O(1)-per-token inference while training in parallel.
- Sources: https://arxiv.org/abs/2305.13048 · https://arxiv.org/abs/2307.08621 · https://arxiv.org/abs/2302.10866

### JEPA family (I-JEPA, V-JEPA) — 2023/2024 — Meta AI
- Maturity 🟨 · Learn PHASE 9 · §9
- Innovation: predict *representations* of masked regions, not pixels — avoids spending capacity on unpredictable detail.
- Relation: alternative to generative (pixel/token) self-supervision; part of the "world model" research program.
- Sources: https://arxiv.org/abs/2301.08243 · https://arxiv.org/abs/2404.08471

## B. Generative modeling

### DDPM → Latent Diffusion → Diffusion Transformers — 2020/2021/2022
- Maturity 🟩 · Learn PHASE 8–9
- Sources: https://arxiv.org/abs/2006.11239 · https://arxiv.org/abs/2112.10752 · https://arxiv.org/abs/2212.09748

### Flow Matching & Rectified Flow — 2022
- Maturity 🟦 · Learn PHASE 8 · §8.1
- Innovation: regress a velocity field that transports noise to data along simple (often straight) paths; simulation-free training.
- Problem solved: simpler objective than score-based SDE training; fewer sampling steps.
- Sources: https://arxiv.org/abs/2210.02747 · https://arxiv.org/abs/2209.03003

### Consistency Models — 2023 — OpenAI
- Maturity 🟦 · Learn PHASE 8
- Innovation: learn a map from any point on the diffusion trajectory directly to its origin → 1–few step generation.
- Source: https://arxiv.org/abs/2303.01469

### Discrete diffusion for language — 2023→ — various
- Maturity 🟨 · Learn LATER · Problem: parallel, non-left-to-right text generation. Track replication of quality vs autoregressive LMs.

## C. Training, alignment & reasoning

### Scaling laws (Kaplan 2020; Chinchilla 2022)
- Maturity 🟩 · Learn PHASE 8 · §8.3
- Sources: https://arxiv.org/abs/2001.08361 · https://arxiv.org/abs/2203.15556

### LoRA / QLoRA — 2021/2023
- Maturity 🟩 · Learn PHASE 8 · §8.5 — the default for adapting LLMs on consumer GPUs.
- Sources: https://arxiv.org/abs/2106.09685 · https://arxiv.org/abs/2305.14314

### RLHF (InstructGPT) → DPO — 2022/2023
- Maturity 🟩 · Learn PHASE 8 + 10
- DPO's key insight: the RLHF objective's optimal policy can be written in closed form, turning preference learning into a classification-like loss without an explicit reward model or RL loop.
- Sources: https://arxiv.org/abs/2203.02155 · https://arxiv.org/abs/2305.18290

### GRPO — 2024 — DeepSeek-AI (DeepSeekMath)
- Maturity 🟦 · Learn PHASE 10 · §8.5, §10
- Innovation: PPO variant without a value network; advantage = reward normalized within a group of samples for the same prompt.
- Problem solved: memory/complexity of critic in LLM RL; widely used for RL with verifiable rewards (math, code).
- Source: https://arxiv.org/abs/2402.03300

### Reasoning models via large-scale RL — DeepSeek-R1 (Jan 2025) and similar
- Maturity 🟦 · Learn PHASE 10 · §8.3, §10
- Innovation (R1): reasoning behaviors (long chains of thought, self-verification) elicited largely through RL with rule-based rewards; distilled into smaller dense models.
- Limitations: long outputs = inference cost; readability; overthinking; evaluation contamination concerns.
- Source: https://arxiv.org/abs/2501.12948

### Test-time compute scaling — 2024
- Maturity 🟨 · Learn PHASE 8 · Trade more inference compute (sampling, search, verification) for accuracy.
- Source: https://arxiv.org/abs/2408.03314

## D. Inference & systems

### PagedAttention / vLLM — 2023
- Maturity 🟩 · Learn PHASE 12 · KV cache managed in pages like OS virtual memory → high-throughput continuous batching.
- Source: https://arxiv.org/abs/2309.06180

### Speculative decoding — 2022/2023
- Maturity 🟩 · Learn PHASE 8 · Draft model proposes tokens, target model verifies in parallel; output distribution provably unchanged.
- Source: https://arxiv.org/abs/2211.17192

## E. Model families (open-weight) — snapshot
*Facts recorded only from official reports; details change quickly — verify before relying on them.*

| Family | Org | Representative report | Notable technical choices | Maturity |
|---|---|---|---|---|
| Llama 3 | Meta | https://arxiv.org/abs/2407.21783 | Dense decoder, GQA, 128K vocab, large-scale data curation | 🟩 |
| DeepSeek-V3 | DeepSeek-AI | https://arxiv.org/abs/2412.19437 | MoE + MLA, auxiliary-loss-free load balancing, multi-token prediction, FP8 training | 🟦 |
| Qwen2.5 | Alibaba Qwen | https://arxiv.org/abs/2412.15115 | Dense + MoE variants, strong multilingual/code/math | 🟦 |
| Gemma | Google DeepMind | https://arxiv.org/abs/2403.08295 | Small open models derived from Gemini research | 🟦 |
| Phi-3 | Microsoft | https://arxiv.org/abs/2404.14219 | Small models trained on heavily curated/synthetic data | 🟦 |
| OLMo | Allen Institute for AI | https://arxiv.org/abs/2402.00838 | Fully open: data, code, checkpoints, logs — best family for research reproduction | 🟦 |
| Mixtral | Mistral AI | https://arxiv.org/abs/2401.04088 | Sparse MoE (8 experts, top-2) | 🟦 |

Newer generations of these families (released through 2025–2026) are to be recorded in the next live sweep with their official reports.

## F. Agents & protocols
| Item | Org / date | Maturity | Note | Source |
|---|---|---|---|---|
| ReAct | 2022 | 🟩 | Interleaved reasoning and tool actions | https://arxiv.org/abs/2210.03629 |
| Model Context Protocol (MCP) | Anthropic, Nov 2024 (open standard) | 🟦 | Standard interface between AI apps and tools/data | https://modelcontextprotocol.io/ |
| Computer-use / browser agents | 2024→ | 🟨 | Reliability and security (prompt injection) are the open problems | — |

## G. Benchmarks to know (and their caveats)
MMLU (saturated/contaminated), GSM8K (saturated), MATH, HumanEval (small, saturated) → SWE-bench (repo-level coding), GPQA (expert QA), ARC-AGI (abstraction). Always ask: contamination risk? saturation? does it measure the capability claimed?

---

## Research Log
| Date | Entry |
|---|---|
| 2026-12-01 | Radar created. Baseline populated with established and production-ready items whose primary sources are listed above. **Known gap:** developments from roughly mid-2026 to today have *not* yet been swept from primary sources. The first live sweep (search + read official reports) is the first maintenance task. |
