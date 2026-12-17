# Reproduce the atomic memory checks

Run from the repository root. The reference run used Python 3.12.

~~~bash
python -m pip install -r verification/requirements.txt
python verification/check_memory.py
~~~

## What the script checks

1. **Atomic residue.** Build the path incidence matrix and compute the [long-time amplitude](../science/channel.md) by a linear solve. Compare all its eigenvalues with the path spectrum for 48 array sizes and four delays. For three emitters at $`a=1`$, the residue is also compared with its rational matrix and gives survival probabilities $`0,1/4,9/16`$.
2. **Time evolution.** Integrate the causal delay equation a step at a time using the dense interpolant on each previous interval. An exact first-neighbor echo at a nonzero carrier-phase error checks the delay and phase conventions. At exact commensuration, the numerical propagators at $`t=800\tau`$ and $`a=0.7`$ agree with the residue within $`1.6\times10^{-10}`$ in operator norm for $`N=2,3,5,8`$ in the reference run.
3. **Finite-time bound.** Verify the tridiagonal factorization of the delay resolvent at four complex frequencies for three array sizes. For four emitters and $`a=0.7`$, compare the commensurate propagator against one with phase error $`10^{-4}`$ per gap at $`t=24\tau`$. The measured norm difference is $`5.625\times10^{-4}`$, below the analytic bound $`1.008\times10^{-2}`$. [Finite-time proof](../science/finite-time.md)
4. **Capacity bounds.** Evaluate the coherent information of an achievable distribution on good modes directly as an entropy difference. Verify its agreement with the weighted-entropy decomposition. For the converse, clip the transmissivities at $`1/2`$ and majorize the concave remainder by its tangent. A scalar root solve then maximizes the weighted entropy plus the tangent's linear term. [Capacity proof](../science/capacity.md)

## Reference capacity run

The delay is $`a=0.8`$. All rates are in qubits per array use.

| Emitters | Lower bound | Upper bound | Sharp asymptotic expression |
| ---: | ---: | ---: | ---: |
| 100 | 1.76500115 | 1.76500305 | 1.78527670 |
| 1,000 | 2.95886050 | 2.95886115 | 2.96339491 |
| 10,000 | 4.17424156 | 4.17424185 | 4.17455410 |
| 100,000 | 5.40529773 | 5.40529787 | 5.40381790 |

The table gives rounded floating-point evaluations of analytically justified bounds. The asymptotic column can fall outside the finite-array interval because it omits the vanishing remainder. Time stepping is a finite-instance check of the delay equation in the ideal model.

## Random gap spectrum

```bash
python verification/check_random_gaps.py
```

This checks the finite Loewner-order comparison, the Robin-to-Dirichlet run bound, and the disjoint Dirichlet trial counts on 393 binary gap arrays. The [geometry proof](../science/geometry.md) establishes the almost-sure rate expansion.

## Metastable poles and capacity

```bash
python verification/check_metastable_poles.py
python verification/check_metastable_capacity.py
```

The pole check uses 65-digit arithmetic for both the original and tridiagonally transformed nonlinear characteristic matrices. It checks all nonuniform modes at array sizes 2, 3, 5 and 8, three positive delays and two small common mismatches. In the reference run, the largest relative error in the quadratic pole width was below 2e-9 and the largest original characteristic determinant residual below 2e-71. It also checks the first-order coherent frequency and the convergence of each atomic residue.

The capacity check independently optimizes the weighted entropy using the exact limiting survival powers at fixed delay 0.8 and scaled-hold coefficient 0.4, for lifetime exponents 0, 0.4 and 1. All rates are in nats per use. It prints the positive-mode count, optimized weighted entropy, asymptotic expression and difference for sizes from 1,000 through 1,000,000. At the largest size the three differences in the reference run were about 0.003804, -0.002331 and -0.004289 nats. They need not decrease monotonically. The finite tests corroborate, but do not establish, the analytic pole and regularized-capacity theorems in [metastable-memory.md](../science/metastable-memory.md); the rate calculation concerns the ordered limiting channels, not a simultaneous finite mismatch and large array.
