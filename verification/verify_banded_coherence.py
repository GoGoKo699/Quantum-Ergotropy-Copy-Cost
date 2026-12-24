#!/usr/bin/env python3
"""Exact finite checks of the energy-band receiver and shared-reference converse."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import ceil, comb, factorial, prod


def coverage():
    """Every pair in the band survives at least one pinching."""
    cases = 0
    for n in range(1, 33):
        for width in range(1, n + 2):
            for j in range(n + 1):
                for k in range(max(0, j - width + 1), min(n + 1, j + width)):
                    assert any(
                        (j - offset) // (2 * width) == (k - offset) // (2 * width)
                        for offset in (0, width)
                    )
                    cases += 1
    return cases


def calibration():
    """Check clipping slack under tail contamination for cubic spin counts."""
    cases = 0
    for side in (6, 8):
        n = side**3
        for t in (F(1, 3), F(1, 2)):
            q = t / 2
            p = [comb(n, j) * t**j * (1 - t)**(n - j) for j in range(n + 1)]
            mode = max(range(n + 1), key=p.__getitem__)
            for budget in (F(0), F(1, 2), F(1), F(2)):
                # Move the full allowed probability mass into the upper tail.
                h = p.copy()
                h[mode] -= budget / n
                h[-1] += budget / n
                assert min(h) >= 0 and sum(h) == 1
                assert sum(abs(x - y) for x, y in zip(h, p)) == 2 * budget / n
                mean = sum(j * weight for j, weight in enumerate(h))
                assert abs(mean - t * n) <= budget
                lost = sum(weight for j, weight in enumerate(h) if abs(j - n*t) > side**2)
                level = int(q*n) + ceil(3*budget) + 3
                assert level * (1 - lost) - q*n - budget >= 1
                cases += 1
    return cases


def cycles(permutation):
    seen = set()
    for start in permutation:
        if start in seen:
            continue
        i, length = start, 0
        while i not in seen:
            seen.add(i)
            i = permutation[i]
            length += 1
        yield length


def rising(dimension, count):
    return prod(range(dimension, dimension + count))


def direct_entry(x, y, dim, weight, shell, rank):
    """Trace reference strings using phases and Dirichlet coordinate moments."""
    counts = Counter(shell[i] for i in x)
    scale = prod(weight[j]**m / rising(rank * dim[j], m) for j, m in counts.items())
    total = 0
    for reference in product(range(rank), repeat=len(x)):
        ket = Counter(zip(x, reference))
        bra = Counter(zip(y, reference))
        if ket == bra:
            total += prod(factorial(m) for m in ket.values())
    return scale * total


def permutation_entry(x, y, dim, weight, shell, rank):
    """Evaluate C times the Gibbs product times the central permutation sum."""
    counts = Counter(shell[i] for i in x)
    correction = prod(
        F((rank * dim[j])**m, rising(rank * dim[j], m)) for j, m in counts.items()
    )
    gibbs = prod(weight[shell[i]] / dim[shell[i]] for i in x)
    kernel = sum(
        F(rank)**(len(tuple(cycles(pi))) - len(x))
        for pi in permutations(range(len(x)))
        if tuple(x[i] for i in pi) == y
    )
    return correction * gibbs * kernel


def reference_moments():
    # Conditional Gibbs weights of the first two shells at n=2, t=1/5.
    # This checks the moment identity, which requires no eigenvalue cap.
    inputs = ((1, 2), (F(2, 3), F(1, 3)), (0, 1, 1), 2)
    assert direct_entry((0, 1, 2), (1, 2, 0), *inputs) == F(1, 270)
    cases = 0
    for s in (2, 3, 4):
        words = list(product(range(3), repeat=s))
        trace = F(0)
        for x, y in product(words, repeat=2):
            entry = direct_entry(x, y, *inputs)
            assert entry == permutation_entry(x, y, *inputs)
            if x == y:
                trace += entry
            cases += 1
        assert trace == 1
    return cases


def shape(word):
    """Row insertion, with weakly increasing rows."""
    rows = []
    for letter in word:
        for row in rows:
            i = bisect_right(row, letter)
            if i == len(row):
                row.append(letter)
                break
            row[i], letter = letter, row[i]
        else:
            rows.append([letter])
    return tuple(map(len, rows))


def likelihood_moments():
    """Compute the Schur law from weighted words and Plancherel from permutations."""
    cases = 0
    rank = 2
    spectra = [
        (F(1, 2), F(1, 2)),
        (F(1, 2), F(1, 4), F(1, 4)),
        (F(1, 3), F(1, 3), F(1, 6), F(1, 6)),
    ]
    for s in range(1, 6):
        group = list(permutations(range(s)))
        counts = Counter(shape(pi) for pi in group)
        for spectrum in spectra:
            assert sum(spectrum) == 1 and max(spectrum) <= F(1, rank)
            schur = Counter()
            for word in product(range(len(spectrum)), repeat=s):
                schur[shape(word)] += prod(spectrum[i] for i in word)
            assert sum(schur.values()) == 1
            moment = sum(mass**2 * F(factorial(s), counts[k]) for k, mass in schur.items())
            powers = {i: sum(x**i for x in spectrum) for i in range(1, s + 1)}
            cycle_sum = sum(prod(powers[i] for i in cycles(pi))**2 for pi in group)
            cap = prod(1 + F(i, rank**2) for i in range(s))
            assert moment == cycle_sum <= cap
            if len(spectrum) == rank:
                assert moment == cap
            cases += 1
    return cases


def main():
    print("Ordered shell pairs covered by offset windows:", coverage())
    print("Clipping checks under calibration error:", calibration())
    print("Shared-reference matrix entries:", reference_moments())
    print("Schur likelihood moments from word insertion:", likelihood_moments())


if __name__ == "__main__":
    main()
