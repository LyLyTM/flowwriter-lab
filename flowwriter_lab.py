"""Exact-Fraction census of the FlowWriter abstract (arXiv:2612.45811).

Only numbers printed in the official abstract are used.  Everything here
is arithmetic on those numbers, not a reproduction of the experiments.
"""
from fractions import Fraction as F

# Chinese evaluation: 4,000 lines from 200 held-out writers.
ZH_LINES = 4000
ZH_WRITERS = 200
ZH_WRITER_ID = F(643, 1000)      # 64.3%
ZH_ACCURATE = F(936, 1000)       # 93.6%
ZH_CORRECT = F(940, 1000)        # 94.0%

# English evaluation: 1,087 IAM-OnDB lines from 36 held-out writers,
# produced by a separate English model.
EN_LINES = 1087
EN_WRITERS = 36
EN_CHAR_ACC = F(941, 1000)       # 94.1%
EN_STYLE = F(422, 1000)          # 42.2% style score (not an accuracy)

# Recognition-training comparison (Chinese): generated vs assembled lines.
GEN_LINES = 100_000
ASSEMBLED_LINES = 800_000


def lines_per_writer(lines, writers):
    return F(lines, writers)


def chance_level(writers):
    """Random-guess writer identification among `writers` candidates."""
    return F(1, writers)


def id_over_chance(rate, writers):
    return rate / chance_level(writers)


def count_if_line_level(rate, lines):
    """Count implied IF a rate were measured per line (abstract is silent)."""
    return rate * lines


def frechet_bounds(a, b):
    """Bounds on P(A and B) given only the marginals P(A), P(B)."""
    return max(F(0), a + b - 1), min(a, b)


def min_a_without_b(a, b):
    """Lower bound on P(A and not B) from marginals alone."""
    return max(F(0), a - b)


def data_ratio():
    return F(GEN_LINES, ASSEMBLED_LINES)


def data_saving():
    return 1 - data_ratio()


def binomial_se(p, n):
    """Toy standard error (float) for a proportion; ignores clustering."""
    pf = float(p)
    return (pf * (1 - pf) / n) ** 0.5
