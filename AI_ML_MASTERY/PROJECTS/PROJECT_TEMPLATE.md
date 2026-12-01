# Project Template

Copy into `PROJECTS/<ID>_<short_name>/README.md` when a project starts.

```
<ID>_<short_name>/
├── README.md            # this template, filled in
├── REPORT.md            # final report (sections 11–17)
├── data/                # raw/ (immutable), processed/ — large files git-ignored, tracked with DVC
├── notebooks/           # exploration only, numbered 01_, 02_ ...
├── src/<package>/       # importable code: data.py, features.py, models/, train.py, evaluate.py
├── scratch_impl/        # from-scratch implementations of the core algorithm
├── tests/               # pytest: shapes, gradients, leakage checks, metric correctness
├── configs/             # YAML configs; no magic numbers in code
├── results/             # metrics JSON, figures
└── pyproject.toml
```

## 1. Title
## 2. Difficulty — 🟢/🟡/🟠/🔴
## 3. Prerequisite concepts — (link to modules; state mastery level required)
## 4. Real-world problem statement
## 5. Why it matters — (who is affected, cost of errors)
## 6. Dataset & source — (exact URL, license, size, collection process, known biases)
## 7. Mathematical foundations — (objective function, assumptions, key derivations)
## 8. Proposed approach
## 9. Baseline — (simplest reasonable model: majority class / linear / last-value)
## 10. Improved implementation — (from-scratch version + library version; must agree numerically)
## 11. Evaluation — (protocol, splits, metrics with justification, CIs over seeds/folds)
## 12. Error analysis — (where it fails, slices, confusion patterns, examples)
## 13. Optimization — (what was tuned, how, what moved the metric and why)
## 14. Deployment — (where relevant)
## 15. Repository structure
## 16. README quality — (how to reproduce in ≤3 commands)
## 17. Final report — (what worked, what didn't, limitations, next steps)
## 18. Interview / viva questions — (≥8, answered in REPORT.md)

## Grading rubric (scored by mentor, 0–4 each, pass ≥ 28/40 with no 0s)
| Criterion | 0 | 4 |
|---|---|---|
| Problem framing | vague | precise, with success criterion |
| Data understanding | none | documented biases, leakage risks checked |
| Math correctness | errors | derivations correct & explained |
| From-scratch implementation | missing | correct, tested, matches library |
| Baseline | none | strong & fair |
| Evaluation rigor | single split, single number | appropriate CV, CIs, right metric |
| Error analysis | none | actionable insights |
| Code quality | notebook soup | package, tests, configs |
| Reproducibility | can't rerun | one-command rerun, seeded, pinned deps |
| Communication | none | clear report with limitations |
