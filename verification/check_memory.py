"""Verify the retarded atomic residue and bracket capacities numerically."""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import xlogy


def path_eigenvalues(size):
    return 4 * np.sin(np.pi * np.arange(size) / (2 * size)) ** 2


def atomic_residue(size, delay):
    incidence = -np.diff(np.eye(size), axis=1)
    gram = incidence.T @ incidence + delay * np.eye(size - 1)
    return incidence @ np.linalg.solve(gram, incidence.T)


def check_residue():
    expected = np.array([[3, -2, -1], [-2, 4, -2], [-1, -2, 3]]) / 8
    np.testing.assert_allclose(atomic_residue(3, 1), expected, atol=2e-15, rtol=0)
    for size in range(2, 50):
        ell = path_eigenvalues(size)
        for delay in (0.2, 0.8, 1.0, 2.0):
            residue = atomic_residue(size, delay)
            np.testing.assert_allclose(
                np.linalg.eigvalsh(residue), ell / (ell + delay), atol=2e-14, rtol=0
            )
    powers = np.linalg.eigvalsh(expected) ** 2
    np.testing.assert_allclose(powers, [0, 1 / 4, 9 / 16], atol=2e-14, rtol=0)


def delay_propagator(size, delay, time, phase=0.0):
    """Integrate the matrix equation by steps of one propagation delay."""
    dtype = complex if phase else float
    state = np.eye(size, dtype=dtype).ravel()
    offsets = np.abs(np.arange(size)[:, None] - np.arange(size))
    shells = [(offsets == offset).astype(dtype) for offset in range(1, size)]
    if phase:
        shells = [
            np.exp(1j * phase * offset) * shell
            for offset, shell in enumerate(shells, start=1)
        ]
    history = []
    for step in range(int(np.ceil(time))):
        stop = min(1.0, time - step)
        terms = [
            (shell, history[step - offset])
            for offset, shell in enumerate(shells, start=1)
            if offset <= step
        ]

        def derivative(local_time, current):
            total = current.reshape(size, size).copy()
            for shell, past in terms:
                total += shell @ past(local_time).reshape(size, size)
            return (-delay / 2 * total).ravel()

        solution = solve_ivp(
            derivative, (0, stop), state, dense_output=True, rtol=1e-9, atol=1e-11
        )
        if not solution.success:
            raise RuntimeError(solution.message)
        state = solution.y[:, -1]
        history.append(solution.sol)
    return state.reshape(size, size)


def check_dynamics():
    delay, phase, time = 0.7, 0.29, 1.65
    offsets = np.abs(np.arange(4)[:, None] - np.arange(4))
    first_echo = (
        np.exp(-delay * time / 2) * np.eye(4)
        - delay / 2
        * (time - 1)
        * np.exp(1j * phase - delay * (time - 1) / 2)
        * (offsets == 1)
    )
    np.testing.assert_allclose(
        delay_propagator(4, delay, time, phase), first_echo, atol=2e-10, rtol=0
    )

    for size in (2, 3, 5, 8):
        propagator = delay_propagator(size, delay, 800)
        error = np.linalg.norm(propagator - atomic_residue(size, delay), ord=2)
        assert error < 1e-8, (size, error)
        print(f"Method of steps, N={size}, a=0.7, t=800 tau: error {error:.3e}")

    size, time, phase = 4, 24, 1e-4
    delayed = delay_propagator(size, delay, time, phase)
    commensurate = delay_propagator(size, delay, time)
    error = np.linalg.norm(delayed - commensurate, ord=2)
    phase_bound = delay * size * (size - 1) * abs(phase) * time / 2
    assert error <= phase_bound, (error, phase_bound)
    print(f"Phase perturbation, N=4, t=24 tau: {error:.3e} <= {phase_bound:.3e}")


def check_resolvent_factor():
    for size in (2, 3, 8):
        identity = np.eye(size)
        incidence = -np.diff(identity, axis=1)
        laplacian = incidence @ incidence.T
        endpoints = np.diag([1] + [0] * (size - 2) + [1])
        offsets = np.abs(np.arange(size)[:, None] - np.arange(size))
        for frequency in (1e-4j, -0.03 + 0.47j, 1.7j, 0.9 + 0.1j):
            g = 0.35
            q = np.exp(-frequency)
            delay_matrix = q ** offsets
            scaled_factor = (
                2 * np.cosh(frequency) * identity - (offsets == 1)
                - q * endpoints
            )
            characteristic = frequency * identity + g * delay_matrix
            path_form = (
                laplacian + 2 * (np.cosh(frequency) - 1) * identity
                + 2 * g * np.sinh(frequency) / frequency * identity
                + (1 - q) * endpoints
            )
            np.testing.assert_allclose(
                scaled_factor @ characteristic / frequency,
                path_form,
                atol=5e-12,
                rtol=0,
            )
    print("Tridiagonal resolvent factor checked at complex frequencies.")


def entropy(probability):
    return -xlogy(probability, probability).sum()


def capacity_bracket(size, delay):
    """Bracket the capacity for the table's fixed interior-delay examples."""
    ell = path_eigenvalues(size)
    clipped = np.maximum(0.5, (ell / (ell + delay)) ** 2)
    active = clipped > 0.5
    assert active.sum() >= 3
    eta = clipped[active]
    weights = 2 * eta - 1

    def exponential_weights(multiplier, linear):
        return np.exp(-1 + (linear - multiplier) / weights)

    multiplier = brentq(
        lambda value: exponential_weights(value, 0).sum() - 1, 0, np.log(size)
    )
    probability = exponential_weights(multiplier, 0)
    probability /= probability.sum()
    q = eta @ probability
    lower = entropy(np.r_[eta * probability, 1 - q]) - entropy(
        np.r_[(1 - eta) * probability, q]
    )

    # A tangent to the concave remainder gives a global upper objective.
    mode_term = xlogy(1 - clipped, 1 - clipped) - xlogy(clipped, clipped)
    flag_term = xlogy(q, q) - xlogy(1 - q, 1 - q)
    remainder = mode_term[active] @ probability + flag_term
    np.testing.assert_allclose(
        lower, remainder - weights @ xlogy(probability, probability),
        atol=2e-13, rtol=0,
    )
    gradient = mode_term + clipped * (2 + np.log(q * (1 - q)))
    neutral_multiplier = np.max(gradient[~active])
    multiplier = brentq(
        lambda value: exponential_weights(value, gradient[active]).sum() - 1,
        neutral_multiplier,
        np.log(size) + 1,
    )
    upper = (
        remainder - gradient[active] @ probability + multiplier
        + weights @ exponential_weights(multiplier, gradient[active])
    )

    edge = 2 * (4 / (4 + delay)) ** 2 - 1
    curvature = 16 * np.pi ** 2 * delay / (4 + delay) ** 3
    expansion = edge * (
        np.log(size) - 0.5 * np.log(np.log(size))
        + np.log(0.5 * np.sqrt(np.pi * edge / curvature))
    )
    return np.array([lower, upper, expansion]) / np.log(2)


def main():
    check_residue()
    print("Path residue checked for N=2..49 at four delays.")
    check_dynamics()
    check_resolvent_factor()
    print("N          lower         upper         asymptotic  (qubits/use)")
    for size in (100, 1_000, 10_000, 100_000):
        lower, upper, expansion = capacity_bracket(size, delay=0.8)
        assert 0 <= upper - lower < 0.0005
        print(f"{size:>6}     {lower:.8f}    {upper:.8f}    {expansion:.8f}")


if __name__ == "__main__":
    main()
