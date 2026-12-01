# AI_ML_MASTERY

A research-oriented, from-first-principles path from absolute beginner to independent AI/ML practitioner and researcher.

## Start here
| File | Purpose |
|---|---|
| [MASTER_ROADMAP.md](MASTER_ROADMAP.md) | Full curriculum: phases, subtopics with tiers, hours, dependencies, gap analysis, schedules |
| [CURRICULUM_INDEX.md](CURRICULUM_INDEX.md) | Phase → folder map, lesson index, status of each module's files |
| [PROGRESS.md](PROGRESS.md) | Mastery levels, assessments, projects, next milestones (the source of truth across sessions) |
| [LEARNING_LOG.md](LEARNING_LOG.md) | Dated session-by-session log |
| [RESEARCH_RADAR.md](RESEARCH_RADAR.md) | Living tracker of new models/methods, tied back to the curriculum |
| [RESOURCES/RESOURCES.md](RESOURCES/RESOURCES.md) | Curated, link-checked resources per phase |
| [PROJECTS/PROJECT_PORTFOLIO.md](PROJECTS/PROJECT_PORTFOLIO.md) | Progressive project list (🟢→🔴) |
| [PROJECTS/PROJECT_TEMPLATE.md](PROJECTS/PROJECT_TEMPLATE.md) | 18-section project template + grading rubric |

## Learning loop (every lesson)
1. Lesson taught interactively (concept → intuition → math → derivation → code).
2. You answer the exercises and questions **in your own words**.
3. Your answers are assessed; misconceptions are corrected, re-explained differently if needed.
4. Coding challenge in `<module>/implementations/` or `notebooks/`.
5. Revision notes added to the module's `THEORY.md`; `PROGRESS.md` and `LEARNING_LOG.md` updated.
6. Next lesson starts only after you've shown understanding.

## Module layout
Each module folder receives, **when it becomes active** (not as empty placeholders):
`README.md · THEORY.md · RESOURCES.md · EXERCISES.md · PROJECTS.md · ASSESSMENT.md · notebooks/ · implementations/ · datasets/`

Module 00 is fully populated now. Later modules currently hold a scoped `README.md` and are filled in progressively.

## Environment
- Python ≥ 3.11 in a virtual environment (the parent repo already has `.venv`).
- Local CPU is enough through Phase 5; Phases 6+ use Google Colab / Kaggle free GPUs where needed. No paid GPU is assumed.
- Large datasets live outside git (`DATASETS/` is git-ignored except its README).
