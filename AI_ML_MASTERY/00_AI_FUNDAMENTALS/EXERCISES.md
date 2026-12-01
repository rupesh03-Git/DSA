# Module 00 — Exercises

Answer in your own words. Write answers in `NOTES/phase0_answers.md` or reply in session.

## Lesson 0.1 — What is AI?
**Conceptual**
1. A calculator computes 382 × 47 instantly and correctly. Is it an AI agent under the rational-agent definition? Argue both sides, then decide.
2. Write the PEAS description for (a) a Netflix-style recommender, (b) a chess engine, (c) an email autocomplete model.
3. Classify each as Symbolic AI / Classical ML / Deep Learning / Generative AI (more than one may apply — justify): (a) a minimax chess engine with a hand-tuned evaluation function, (b) a spam filter using Naive Bayes, (c) a model that writes product descriptions from bullet points, (d) a tax-calculation program, (e) a face-unlock system on a phone.
4. Why does the definition of rationality say "*expected* performance"? Give a situation where an action is rational but turns out badly.
5. Give one real task where a rule-based system is preferable to ML, and one where ML is clearly preferable. Explain what property of the task decides it.

**Coding challenge**
6. Run `implementations/lesson_0_1_rules_vs_learning.py`. Then:
   (a) change the training set size from 200 to 10, 50, 1000 and record the learned agent's test accuracy each time. What pattern do you see and why?
   (b) change the noise `random.gauss(0, 1.0)` to `0.0` and to `3.0`. What happens to *both* agents' accuracy, and why can neither reach 100% when noise > 0?
   (c) Why is accuracy measured on `test` and not on `train`?

**Stretch**
7. The learned agent minimizes the *number of training errors*. Suppose a wrongly-OFF heater (cold user) is 5× worse than a wrongly-ON heater (wasted energy). How would you change `learn_threshold` to reflect that? (Preview of cost-sensitive learning, Phase 4.)

## Lessons 0.2–0.12
Added as each lesson is taught.
