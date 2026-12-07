#!/usr/bin/env python3
"""Check finite identities used in the ergotropy copy-cost proofs.

Run with Python 3.9 or later. Only the standard library is needed. This checks
finite examples and algebraic identities. The proofs establish the asymptotic laws.
"""

from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def binomial_weights(n, excitation):
    return [
        comb(n, j) * excitation**j * (1 - excitation) ** (n - j)
        for j in range(n + 1)
    ]


def spectrum_with_labels(n, excitation, nonuniform):
    levels, probabilities = [], []
    for j, weight in enumerate(binomial_weights(n, excitation)):
        size = comb(n, j)
        levels.extend([j] * size)
        if nonuniform:
            total = size * (size + 1) // 2
            probabilities.extend(weight * Fraction(k, total) for k in range(1, size + 1))
        else:
            probabilities.extend([weight / size] * size)
    return levels, probabilities


def masked_swap(word, pair, levels, retained):
    a, b = pair
    level = levels[word[a]]
    if level != levels[word[b]] or level not in retained:
        return None
    permuted = list(word)
    permuted[a], permuted[b] = permuted[b], permuted[a]
    return tuple(permuted)


def check_masked_swaps():
    checks = 0
    n = 3
    settings = [
        (Fraction(1, 2), set(range(n + 1)), False),
        (Fraction(1, 2), set(range(n + 1)), True),
        (Fraction(1, 3), {1, 2}, False),
        (Fraction(1, 3), {1, 2}, True),
    ]
    for excitation, retained, nonuniform in settings:
        levels, probabilities = spectrum_with_labels(n, excitation, nonuniform)
        retained_probabilities = [p for p, j in zip(probabilities, levels) if j in retained]
        purity = sum(p**2 for p in retained_probabilities)
        cube = sum(p**3 for p in retained_probabilities)
        retained_weights = binomial_weights(n, excitation)
        same_sector = sum(retained_weights[j] ** 2 for j in retained)
        assert same_sector == sum(
            sum(p for p, level in zip(probabilities, levels) if level == j) ** 2
            for j in retained
        )
        for m in (2, 3, 4):
            pairs = list(combinations(range(m), 2))
            pair_count = len(pairs)
            first, second, collision_first, collision_second = map(Fraction, (0, 0, 0, 0))
            for word in product(range(len(probabilities)), repeat=m):
                probability = prod(probabilities[index] for index in word)
                images = [masked_swap(word, pair, levels, retained) for pair in pairs]
                hits = sum(image == word for image in images)
                returns = sum(
                    masked_swap(image, pair, levels, retained) == word
                    for image in images
                    if image is not None
                    for pair in pairs
                )
                first += probability * hits
                second += probability * returns
                collision_first += probability * hits
                collision_second += probability * hits**2
            assert first / pair_count == collision_first / pair_count == purity
            overlaps = 6 * comb(m, 3) * (cube - purity**2)
            actual_variance = second / pair_count**2 - purity**2
            expected_variance = (pair_count * (same_sector - purity**2) + overlaps) / pair_count**2
            assert actual_variance == expected_variance
            actual_collision = collision_second / pair_count**2 - purity**2
            expected_collision = (pair_count * (purity - purity**2) + overlaps) / pair_count**2
            assert actual_collision == expected_collision
            checks += 1
    weights = binomial_weights(n, Fraction(1, 2))
    assert sum(p**2 for p in weights) == Fraction(comb(2 * n, n), 4**n)
    return checks


def partitions(total, upper=None):
    if total == 0:
        yield ()
        return
    limit = total if upper is None else min(upper, total)
    for first in range(limit, 0, -1):
        for rest in partitions(total - first, first):
            yield (first,) + rest


def shape_data(shape):
    size = sum(shape)
    hooks, contents = [], []
    for row, width in enumerate(shape):
        for column in range(width):
            below = sum(other_width > column for other_width in shape[row + 1 :])
            hooks.append(width - column + below)
            contents.append(column - row)
    hook_product = prod(hooks)
    assert factorial(size) % hook_product == 0
    return hook_product, tuple(contents)


def cycle_count(permutation):
    reached = set()
    cycles = 0
    for start in range(len(permutation)):
        if start in reached:
            continue
        cycles += 1
        target = start
        while target not in reached:
            reached.add(target)
            target = permutation[target]
    return cycles


def check_schur():
    identities = 0
    for copies in range(10):
        size_factorial = factorial(copies)
        data = [shape_data(shape) for shape in partitions(copies)]
        cycle_histogram = None
        if copies <= 7:
            cycle_histogram = [0] * (copies + 1)
            for permutation in permutations(range(copies)):
                cycle_histogram[cycle_count(permutation)] += 1
        for rank in range(1, 10):
            schur_mass, plancherel_mass, second_moment = map(Fraction, (0, 0, 0))
            for hooks, contents in data:
                tableaux = size_factorial // hooks
                plancherel = Fraction(tableaux**2, size_factorial)
                schur = Fraction(tableaux * prod(rank + content for content in contents), hooks * rank**copies)
                likelihood = prod(Fraction(rank + content, rank) for content in contents)
                assert schur == plancherel * likelihood >= 0
                schur_mass += schur
                plancherel_mass += plancherel
                second_moment += schur**2 / plancherel
            rising_factorial = prod(Fraction(rank**2 + j, rank**2) for j in range(copies))
            assert schur_mass == plancherel_mass == 1
            assert second_moment == rising_factorial
            if cycle_histogram is not None:
                cycle_moment = sum(
                    count * Fraction(1, rank ** (2 * (copies - cycles)))
                    for cycles, count in enumerate(cycle_histogram)
                )
                assert rising_factorial == cycle_moment
            identities += 1
    return identities


def falling(value, length):
    return prod(range(value - length + 1, value + 1)) if length <= value else 0


def check_classical_transcripts():
    checks = 0
    for dimension in range(2, 6):
        for rank in range(1, dimension + 1):
            supports = [set(support) for support in combinations(range(dimension), rank)]
            for copies in range(1, 5):
                total_variation = Fraction(0)
                for transcript in product(range(dimension), repeat=copies):
                    labels = set(transcript)
                    support_probability = Fraction(sum(labels <= s for s in supports), len(supports))
                    assert support_probability == Fraction(
                        falling(rank, len(labels)), falling(dimension, len(labels))
                    )
                    alternative = support_probability / rank**copies
                    null = Fraction(1, dimension**copies)
                    total_variation += abs(alternative - null) / 2
                    if len(labels) == copies and copies <= rank:
                        alt_injective = Fraction(falling(rank, copies), rank**copies)
                        null_injective = Fraction(falling(dimension, copies), dimension**copies)
                        assert alternative / alt_injective == null / null_injective
                assert total_variation <= comb(copies, 2) * (Fraction(1, rank) + Fraction(1, dimension))
                checks += 1
    return checks


def decimal_value(value):
    return Decimal(value.numerator) / Decimal(value.denominator)


def allocate_quantum_ranks(weights, dimensions, volume, precision):
    with localcontext() as ctx:
        ctx.prec = precision
        powers = [decimal_value(weight) ** (Decimal(2) / Decimal(3)) for weight in weights]
        normalizer = sum(powers)
        ideals = [Decimal(volume) * power / (2 * normalizer) for power in powers]
        ranks = [min(dimension, max(1, int(ideal))) for dimension, ideal in zip(dimensions, ideals)]
        for dimension, ideal, rank in zip(dimensions, ideals, ranks):
            if rank < dimension:
                assert rank >= ideal / 2
        return ranks


def passive_energy(spectrum, dimensions):
    """Pair descending eigenvalues with ascending energies using multiplicities."""
    total = Fraction(0)
    energy = 0
    remaining = dimensions[0]
    for eigenvalue, multiplicity in sorted(spectrum, reverse=True):
        while multiplicity:
            used = min(multiplicity, remaining)
            total += eigenvalue * energy * used
            multiplicity -= used
            remaining -= used
            if remaining == 0:
                energy += 1
                if energy < len(dimensions):
                    remaining = dimensions[energy]
    return total


def check_rank_allocation():
    checks = 0
    for n in (24, 40, 64):
        dimensions = [comb(n, j) for j in range(n + 1)]
        for excitation in (Fraction(1, 2), Fraction(1, 3)):
            weights = binomial_weights(n, excitation)
            assert sum(weights) == 1
            for passive_density in (Fraction(1, 5), Fraction(1, 4)):
                cutoff = n * passive_density
                last = int(cutoff)
                volume = sum(dimensions[: last + 1])
                quantum_ranks = allocate_quantum_ranks(weights, dimensions, volume, 60)
                assert quantum_ranks == allocate_quantum_ranks(weights, dimensions, volume, 100)
                classical_ranks = [
                    min(dimension, max(1, int(volume * weight / 2)))
                    for dimension, weight in zip(dimensions, weights)
                ]
                active = sum(
                    weight**2 / rank
                    for weight, rank, dimension in zip(weights, classical_ranks, dimensions)
                    if rank < dimension
                )
                assert active <= Fraction(4, volume)
                for ranks in (quantum_ranks, classical_ranks):
                    assert all(1 <= rank <= dimension for rank, dimension in zip(ranks, dimensions))
                    assert sum(ranks) <= Fraction(volume, 2) + n + 1 <= volume
                    spectrum = [(weight / rank, rank) for weight, rank in zip(weights, ranks)]
                    energy = passive_energy(spectrum, dimensions)
                    purity = sum(value**2 * count for value, count in spectrum)
                    clip = last + 2
                    squared_clips = sum(count * (clip - level) ** 2 for level, count in enumerate(dimensions[:clip]))
                    assert energy <= last <= cutoff
                    assert purity * squared_clips >= (clip - energy) ** 2
                checks += 1
    return checks


def main():
    print(f"Masked swaps and collision moments: {check_masked_swaps()} cases")
    print(f"Schur likelihood and Plancherel second moment: {check_schur()} cases")
    print(f"Known-basis random support transcripts: {check_classical_transcripts()} cases")
    print(f"Rank allocation and passive-energy clipping: {check_rank_allocation()} cases")


if __name__ == "__main__":
    main()
