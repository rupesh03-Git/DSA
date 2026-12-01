# Module 00 — Projects

## Project 0 — Rules vs Learning: SMS spam detection (🟢)
Follows `../PROJECTS/PROJECT_TEMPLATE.md`. Work lives in `../PROJECTS/P0_rules_vs_learning/`.

- **Problem:** classify SMS messages as spam/ham.
- **Data:** SMS Spam Collection (UCI) — https://archive.ics.uci.edu/dataset/228/sms+spam+collection (5,574 messages, ~13% spam).
- **Part 1 (Lesson 0.6) — rule-based system:** write ≤ 25 hand-crafted rules (keywords, patterns, numbers, URLs) with a scoring scheme. Develop rules looking **only** at the training split.
- **Part 2 (Lesson 0.12) — data-driven system:** bag-of-words + a logistic regression you implement with NumPy gradient descent (guided; full theory arrives in Phase 4), then compare with scikit-learn's version.
- **Comparison (the real deliverable):**
  - precision, recall, F1 on a held-out test split (why not accuracy alone with 13% spam?)
  - how many test errors each system makes, and *which kinds*
  - effort to build, effort to adapt to a new spam campaign, explainability of a single decision
  - a hybrid: does adding your rules as features help the learned model?
- **Viva questions:** Why must rules be written without looking at test data? What is the base-rate accuracy here? When would you deploy the rule-based system anyway?

## Mini-project 0b — Search & games (🟢)
- A* on a grid maze with walls and weighted terrain; compare BFS, UCS, greedy best-first and A* (nodes expanded, path cost) and show A* with an inadmissible heuristic going wrong.
- Tic-tac-toe: minimax (+ alpha-beta, count pruned nodes) vs MCTS (win rate vs number of rollouts).
