"""Fisher exact tests (two-sided), Wilson 95% intervals and the Holm-Bonferroni adjustment. Contract C4.
Every count is derived from the output of `analysis`; none is typed in."""
from __future__ import annotations

from math import comb, sqrt

SHORT = {"GPT f2": "GPT-4.1-mini (freeze-2)", "GPT f3": "GPT-4.1-mini (freeze-3)", "GPT f4": "GPT-4.1-mini (freeze-4)",
         "Sonnet": "Claude Sonnet 4.5", "Sonnet f4": "Claude Sonnet 4.5 (freeze-4)",
         "Haiku f2": "Claude Haiku 4.5 (freeze-2)", "Haiku f4": "Claude Haiku 4.5 (freeze-4)"}
BASE = {"GPT": "GPT-4.1-mini", "Sonnet": "Claude Sonnet 4.5", "Haiku": "Claude Haiku 4.5"}

# The family of reported comparisons: 14 tests, then 4 for the Sonnet freeze-4 series under the rule
# "the same comparisons as for Haiku, the other model with a freeze-2 and a freeze-4 series".
FAMILY_14 = [
    ("GPT f2 functional", "GPT f3 functional"), ("GPT f2 functional", "GPT f4 functional"),
    ("GPT f3 functional", "GPT f4 functional"), ("Haiku f2 functional", "Haiku f4 functional"),
    ("GPT f2 uninvoked", "GPT f3 uninvoked"), ("GPT f2 uninvoked", "GPT f4 uninvoked"),
    ("Haiku f2 uninvoked", "Haiku f4 uninvoked"),
    ("Haiku f2 exit0", "Haiku f4 exit0"), ("GPT f3 exit0", "GPT f4 exit0"),
    ("GPT f4 functional", "Baseline GPT"), ("GPT f2 functional", "Baseline GPT"),
    ("Sonnet functional", "Baseline Sonnet"), ("Haiku f4 functional", "Baseline Haiku"),
    ("Haiku f2 functional", "Baseline Haiku"),
]
FAMILY_18 = FAMILY_14 + [
    ("Sonnet functional", "Sonnet f4 functional"), ("Sonnet uninvoked", "Sonnet f4 uninvoked"),
    ("Sonnet exit0", "Sonnet f4 exit0"), ("Sonnet f4 functional", "Baseline Sonnet"),
]


def fisher(a: int, n1: int, b: int, n2: int) -> float:
    """Two-sided p for a/n1 against b/n2: total probability of the tables with the same margins that are
    not more probable than the observed one (relative tolerance 1e-9 for ties)."""
    successes, total = a + b, comb(n1 + n2, a + b)
    probability = {x: comb(n1, x) * comb(n2, successes - x) / total
                   for x in range(max(0, successes - n2), min(successes, n1) + 1)}
    limit = probability[a] * (1 + 1e-9)
    return min(1.0, sum(p for p in probability.values() if p <= limit))


def wilson(x: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval in percent."""
    if not n:
        return 0.0, 0.0
    share, z2 = x / n, z * z
    centre = share + z2 / (2 * n)
    half = z * sqrt(share * (1 - share) / n + z2 / (4 * n * n))
    return tuple(100 * bound / (1 + z2 / n) for bound in (centre - half, centre + half))


def counts(results: dict) -> dict[str, tuple[int, int]]:
    out = {}
    for short, name in SHORT.items():
        s = results["series"][name]
        out[f"{short} functional"] = (s["functional_pass"], s["functional_checked"])
        out[f"{short} uninvoked"] = (s["uninvoked_entry"]["count"], s["uninvoked_entry"]["of"])
        out[f"{short} exit0"] = (s["pipeline_exit0"], s["runs"])
    for short, model in BASE.items():
        b = results["baselines"][model]
        out[f"Baseline {short}"] = (b["functional_pass"], b["functional_checked"])
    return out


def holm(pairs: list[tuple[str, str]], values: dict) -> list[tuple[str, str, float, float]]:
    """(a, b, p, adjusted p) in ascending order of p."""
    tests = sorted(((a, b, fisher(*values[a], *values[b])) for a, b in pairs), key=lambda t: t[2])
    out, highest = [], 0.0
    for rank, (a, b, p) in enumerate(tests):
        highest = max(highest, min(1.0, (len(tests) - rank) * p))
        out.append((a, b, p, highest))
    return out


def holm_lines(pairs, values) -> list[str]:
    return [f"{a:22s} vs {b:22s} p = {p:.4f}  Holm p = {q:.4f}{' *' if q < 0.05 else ''}" for a, b, p, q in holm(pairs, values)]


def wilson_lines(values) -> list[str]:
    lines = []
    for name, (x, n) in values.items():
        lo, hi = wilson(x, n)
        lines.append(f"{name:22s} {x}/{n} = {100 * x / n:5.1f}%  95% CI [{lo:4.1f}, {hi:4.1f}]")
    return lines
