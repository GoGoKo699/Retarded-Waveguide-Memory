"""Check the finite spectral comparisons in the random-gap proof."""

from itertools import product
from math import ceil

import numpy as np
from scipy.linalg import eigvalsh_tridiagonal


def check(weights, short_weight, long_weight):
    size = len(weights) + 1
    incident_weight = np.r_[0.0, weights] + np.r_[weights, 0.0]
    diagonal = 4 * short_weight - incident_weight
    spectrum = eigvalsh_tridiagonal(diagonal, -weights)

    weak_bonds = weights == long_weight
    removed = weights * weak_bonds
    cut_diagonal = diagonal - np.r_[0.0, removed] - np.r_[removed, 0.0]
    cut_off_diagonal = -weights + removed
    cut_spectrum = eigvalsh_tridiagonal(cut_diagonal, cut_off_diagonal)
    assert np.min(spectrum - cut_spectrum) > -1e-11

    extension = ceil(short_weight / (2 * (short_weight - long_weight)))
    boundaries = np.r_[0, np.flatnonzero(weak_bonds) + 1, size]
    for start, end in zip(boundaries[:-1], boundaries[1:]):
        run_size = end - start
        extended_gap = 4 * short_weight * np.sin(
            np.pi / (2 * (run_size + 2 * extension - 1))
        ) ** 2
        assert cut_diagonal[start] > 0
        run_min = eigvalsh_tridiagonal(
            cut_diagonal[start:end], cut_off_diagonal[start:end - 1]
        )[0]
        assert run_min >= extended_gap - 1e-11

    for core_size in range(1, min(size - 1, 40)):
        block_size = core_size + 2
        successes = sum(
            np.all(weights[start:start + block_size - 1] == short_weight)
            for start in range(0, size - block_size + 1, block_size)
        )
        dirichlet_gap = 4 * short_weight * np.sin(
            np.pi / (2 * (core_size + 1))
        ) ** 2
        assert np.count_nonzero(spectrum <= dirichlet_gap + 1e-11) >= successes


def main():
    generator = np.random.default_rng(93129)
    checked = 0
    for long_weight in (0.5, 0.9, 0.99):
        for pattern in product((1.0, long_weight), repeat=7):
            check(np.array(pattern), 1.0, long_weight)
            checked += 1
        for probability in (0.2, 0.5, 0.9):
            weights = np.where(generator.random(511) < probability, 1.0, long_weight)
            check(weights, 1.0, long_weight)
            checked += 1
    print(f"Passed spectral comparisons for {checked} gap arrays.")


if __name__ == "__main__":
    main()
