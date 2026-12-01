"""Lesson 0.1 demo: symbolic (hand-written rule) vs data-driven (learned rule).

Task: decide whether to switch a heater ON given the room temperature.
Ground truth (unknown to the learner): people want heat when temp < 19.3 C,
but their labels are noisy (people disagree a little).

Run:  python lesson_0_1_rules_vs_learning.py
"""
import random

random.seed(0)

TRUE_THRESHOLD = 19.3  # the hidden "truth" about user preferences


def make_data(n: int) -> list[tuple[float, int]]:
    """Generate (temperature, label) pairs; label 1 = user wanted heater ON."""
    data = []
    for _ in range(n):
        t = random.uniform(10, 30)
        noisy_t = t + random.gauss(0, 1.0)          # human preferences are noisy
        data.append((t, int(noisy_t < TRUE_THRESHOLD)))
    return data


# --- (a) Symbolic AI: an expert writes the rule --------------------------------
def rule_based_agent(temp: float) -> int:
    return int(temp < 18.0)  # the expert's guess: "heat below 18 C"


# --- (b) Machine learning: estimate the threshold from data --------------------
def learn_threshold(data: list[tuple[float, int]]) -> float:
    """Try every candidate threshold; keep the one with the fewest training errors.
    This is 'empirical risk minimization' with 0-1 loss — you'll meet it formally in Phase 4.
    """
    candidates = sorted(t for t, _ in data)
    best_thr, best_err = candidates[0], float("inf")
    for thr in candidates:
        err = sum(int(t < thr) != y for t, y in data)
        if err < best_err:
            best_thr, best_err = thr, err
    return best_thr


def accuracy(predict, data) -> float:
    return sum(predict(t) == y for t, y in data) / len(data)


if __name__ == "__main__":
    train, test = make_data(1000), make_data(2000)   # learn on one set, evaluate on fresh data
    thr = learn_threshold(train)

    def learned_agent(t: float) -> int:
        return int(t < thr)

    print(f"Learned threshold: {thr:.2f} C   (hidden truth: {TRUE_THRESHOLD} C)")
    print(f"Rule-based agent test accuracy: {accuracy(rule_based_agent, test):.3f}")
    print(f"Learned agent    test accuracy: {accuracy(learned_agent, test):.3f}")
