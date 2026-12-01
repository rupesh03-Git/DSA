# Phase 0 — THEORY

Lessons are appended here as they are taught. Each lesson ends with **Revision notes**.

---

## Lesson 0.1 — What is AI? Intelligence, agents, and the AI / ML / DL / GenAI map

### 1. The problem: what are we even trying to build?
"Artificial Intelligence" has no single agreed definition. Russell & Norvig organize the historical definitions along two axes:

|  | **Human-like** | **Rational (ideal)** |
|---|---|---|
| **Thinking** | Cognitive modelling — build systems that think the way humans do | "Laws of thought" — systems that reason correctly (logic) |
| **Acting** | Turing test — systems that *behave* indistinguishably from humans | **Rational agent** — systems that act to achieve the best expected outcome |

Modern AI mostly adopts the bottom-right cell: **AI is the study and construction of rational agents.**
Why that one? "Human-like" is hard to specify and humans are not always correct; "correct reasoning" alone doesn't cover acting under uncertainty. "Do the best thing given what you know" is precise enough to be engineered and measured.

### 2. The agent abstraction
An **agent** perceives its environment through *sensors* and acts on it through *actuators*.

```
          percepts
  ┌──────────────────────────┐
  │                          ▼
Environment              ┌────────┐
  ▲                      │ Agent  │  agent function f : percept history → action
  │                      └────────┘
  └──────────────────────────┘
          actions
```

- **Agent function** (mathematical): f : P* → A, mapping the whole history of percepts P* to an action in A.
- **Agent program** (engineering): the code that implements f on a real machine with limited memory and time.
- **Performance measure**: the score that defines "good behavior" — set by the designer, about *outcomes in the environment*, not about how the agent feels it did.
- **Rationality**: for each percept sequence, choose the action that **maximizes expected performance**, given the percepts so far and built-in knowledge.

Formally, a rational choice is:

  a* = argmax over a ∈ A of  E[ performance | percept history, a ]

Three things are worth noticing already, because they recur through the whole curriculum:
1. **"Expected"** → we need *probability* (Phase 2) because the world is uncertain.
2. **"argmax"** → we need *optimization* (Phase 2, 4, 6).
3. **Where does the knowledge that makes the expectation accurate come from?** Either a human writes it in (**symbolic / rule-based AI**) or the agent extracts it from data (**machine learning**).

PEAS — the standard way to specify an agent's task:

| | Self-driving car | Spam filter |
|---|---|---|
| **P**erformance | safety, travel time, legality, comfort | spam blocked, legitimate mail delivered |
| **E**nvironment | roads, traffic, pedestrians, weather | stream of emails, adversarial spammers |
| **A**ctuators | steering, throttle, brake | move to inbox / spam |
| **S**ensors | cameras, lidar, GPS, IMU | email text, headers, sender metadata |

### 3. The nested map: AI ⊃ ML ⊃ DL, and where GenAI fits
```
┌────────────────────────── Artificial Intelligence ─────────────────────────┐
│  search & planning · logic · rule-based/expert systems · ...               │
│  ┌──────────────────────── Machine Learning ─────────────────────────────┐ │
│  │  linear models · trees & boosting · SVMs · clustering · ...           │ │
│  │  ┌──────────────────── Deep Learning ──────────────────────────────┐  │ │
│  │  │  CNNs · RNNs · Transformers · diffusion networks ...            │  │ │
│  │  └─────────────────────────────────────────────────────────────────┘  │ │
│  └───────────────────────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────────────────────┘
   Generative AI = a *capability* (produce new data samples: text, images, audio)
   that cuts across the circles; today it is mostly built with deep learning.
```

- **AI**: any technique that makes an agent act rationally — including hand-written rules and search, with no learning at all (a chess engine using minimax + a hand-tuned evaluation is AI, not ML).
- **ML**: the agent's behavior (its function f, or part of it) is **inferred from data** rather than written by hand. Mitchell's definition (Lesson 0.2): a program *learns* from experience E w.r.t. task T and performance measure P if its performance on T, measured by P, improves with E.
- **Deep learning**: ML where the learned function is a composition of many parameterized layers (a neural network) trained by gradient-based optimization; it learns its own *features* from raw data.
- **Generative AI**: models that learn a distribution p(x) (or p(x | prompt)) and **sample** new x from it. Generative *modelling* existed long before deep learning (Naive Bayes and Gaussian mixtures are generative models); GenAI as a term refers to modern large-scale generators.

### 4. Two ways to put knowledge into an agent
| | Symbolic / rule-based | Data-driven / ML |
|---|---|---|
| Knowledge source | Human expert writes rules | Algorithm estimates parameters from examples |
| Example | `if "free money" in text: spam` | Logistic regression trained on 5,000 labelled emails |
| Strengths | Transparent, needs no data, exact when the domain is crisp | Captures patterns humans can't articulate, improves with data, adapts by retraining |
| Weaknesses | Brittle, doesn't scale with complexity, rules conflict, costly to maintain | Needs (good) data, can learn spurious correlations, harder to explain |
| Fails when | The domain is fuzzy (what does a "cat" look like, in rules?) | Data is scarce, biased, or the future differs from the past |

Neither is "better" in general: rules still dominate where correctness must be guaranteed (tax law, safety interlocks); learning dominates in perception and language. Many real systems are hybrids.

### 5. Python demonstration
See `implementations/lesson_0_1_rules_vs_learning.py`: the same task (deciding whether to switch on a heater) solved by (a) a hand-written rule and (b) a threshold *learned* from labelled data — the smallest possible example of the symbolic vs data-driven distinction.

### 6. Limitations of this framing
- "Rationality" assumes the performance measure is correctly specified. Mis-specified objectives (optimizing clicks instead of user well-being) produce agents that are rational *and* harmful — this is the seed of AI alignment (Phase 13).
- Perfect rationality is usually computationally impossible; real agents are *boundedly* rational (approximate inference, heuristics).

### Revision notes — Lesson 0.1
- AI = building **rational agents**: act to maximize **expected performance** given percepts + knowledge.
- Agent function f: percept history → action; agent program = its implementation. Specify tasks with **PEAS**.
- AI ⊃ ML ⊃ DL. ML = behavior **inferred from data**. DL = ML with deep, layered, learned representations.
- GenAI = learning p(x) and **sampling** new data; a capability, mostly built with DL today.
- Knowledge can be **hand-written (symbolic)** or **learned (ML)**; each fails in characteristic ways.
- Recurring tools foreshadowed: probability (expectation), optimization (argmax), data (learning).
