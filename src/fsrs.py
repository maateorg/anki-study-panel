"""The FSRS-6 memory model, enough to simulate reviews. Grades: 1 = again, 3 = good.

A card's memory is (stability, difficulty): the days until recall falls to 90 %, and 1 to 10.
"""
from math import exp

# FSRS-6 defaults, used by decks whose parameters have not been optimised.
DEFAULT = (0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194, 0.001, 1.8722, 0.1666, 0.796,
           1.4835, 0.0614, 0.2629, 1.6483, 0.6014, 1.8729, 0.5425, 0.0912, 0.0658, 0.1542)


def _factor(decay):
    return 0.9 ** (-1 / decay) - 1  # makes recall 90 % after `stability` days


def retrievability(stability, decay, days):
    """Probability of recalling a card `days` after its last review."""
    return (1 + _factor(decay) * max(0, days) / stability) ** -decay


def interval(stability, decay, retention):
    """Days until recall falls to `retention`: the forgetting curve solved for time."""
    return max(1, round(stability / _factor(decay) * (retention ** (-1 / decay) - 1)))


def _initial_difficulty(w, grade):
    return w[4] - exp(w[5] * (grade - 1)) + 1


def first_review(w, grade):
    return w[grade - 1], min(10, max(1, _initial_difficulty(w, grade)))


def review(w, stability, difficulty, recall, grade):
    """Memory after answering a card whose recall probability was `recall`."""
    if grade == 1:
        forgot = (w[11] * difficulty ** -w[12] * ((stability + 1) ** w[13] - 1) * exp(w[14] * (1 - recall)))
        new = min(forgot, stability / exp(w[17] * w[18]))
    else:
        new = stability * (1 + exp(w[8]) * (11 - difficulty) * stability ** -w[9] * (exp(w[10] * (1 - recall)) - 1))
    delta = -w[6] * (grade - 3)
    moved = difficulty + delta * (10 - difficulty) / 9
    reverted = w[7] * _initial_difficulty(w, 4) + (1 - w[7]) * moved  # slowly back towards easy
    return max(0.001, new), min(10, max(1, reverted))
