# Weighted gap geometry

Consider a bidirectional waveguide in the exact linear-dispersion, flat-coupling delay model. All emitters have the same isolated population decay rate $`\gamma>0`$. The $`N-1`$ adjacent propagation times are an initial segment of an independent two-point sequence. A short gap $`\tau_s`$ has probability $`p\in(0,1)`$, and a long gap $`\tau_l>\tau_s`$ occurs otherwise. Both lengths are integer half wavelengths at the emitter resonance. Assume the realized geometry is fixed and known at encoding and decoding. Each use begins with one atomic excitation and a fresh vacuum waveguide. Take the long-storage limit at fixed $`N`$, then the unassisted quantum capacity of that channel, then the large-$`N`$ limit. We write the capacity in nats per use as $`\mathcal Q_N`$.

Write $`w_s=1/\tau_s`$, $`w_l=1/\tau_l`$, and define

```math
f(\ell)=2\left(\frac{\ell}{\ell+\gamma}\right)^2-1,\qquad
c=f(4w_s),\qquad g=f'(4w_s),\qquad
D=\pi\sqrt{w_s}\,\ln(1/p).
```

For fixed $`w_l,w_s,p,\gamma`$ with $`c>0`$, the capacity almost surely satisfies

```math
\mathcal Q_N=c\ln N-
\frac{3}{2^{2/3}}(g c^2 D^2)^{1/3}(\ln N)^{1/3}
+o((\ln N)^{1/3}).
```

The same expansion holds for the one-use optimized coherent information. Rates in qubits per use are obtained by dividing the displayed rate by $`\ln 2`$. If $`c\le0`$, the channel is antidegradable at every $`N`$. Thus the shortest available gap sets the capacity threshold and the leading coefficient. The probability of short gaps sets the first correction, even for arbitrarily small fixed positive gap contrast.

## Storage channel

Gauge away the carrier signs and let $`B`$ be the oriented path incidence matrix with columns $`e_j-e_{j+1}`$. In the single-excitation delay equation, the Laplace matrix is $`M(s)=sI+(\gamma/2)[e^{-s|x_i-x_j|/v}]_{ij}`$. The zero-pole residue is the long-time atomic amplitude $`A`$. The dark subspace is $`1^\perp`$, and the derivative restricted to that subspace satisfies

```math
(Bu)^\dagger M'(0)(Bu)
=\|Bu\|^2+\gamma\sum_j\tau_j|u_j|^2.
```

This follows by expanding each distance in the derivative as a sum of adjacent gaps and using $`\sum_i (Bu)_i=0`$. For completeness, the Hermitian part of the delay kernel on the imaginary axis is the positive semidefinite cosine Gram matrix. A nonzero imaginary pole would therefore force both traveling-wave amplitude sums to vanish. The equation at the leftmost emitter with nonzero amplitude then gives $`i\omega a_j=0`$, excluding that pole. In the open right half-plane, the Hermitian part of the kernel is positive semidefinite by the Schur product of the cosine Gram matrix and the positive semidefinite exponential distance kernel. The retarded finite-delay characteristic matrix has only finitely many poles in a fixed strip adjoining the imaginary axis, since its delay term is bounded there and $`sI`$ dominates at large $`|s|`$. Thus the zero residue determines the long-time limit.

For $`T=\operatorname{diag}(\tau_j)`$ and $`L=BT^{-1}B^\dagger`$, the residue is

```math
A=B(B^\dagger B+\gamma T)^{-1}B^\dagger
=L(L+\gamma I)^{-1}.
```

In an eigenbasis of $`L`$, the atomic channel is a generalized erasure channel with transmissivities $`\eta_j=[\ell_j/(\ell_j+\gamma)]^2`$. Its success operator is $`A`$, and the atomic ground state is the erasure flag.

## Counting the modes near the upper edge

Let $`L'`$ be $`L`$ conjugated by alternating signs and set $`K=4w_sI-L'`$. Its quadratic form is

```math
u^\dagger K u
=\sum_{j=1}^{N-1}w_j|u_j-u_{j+1}|^2
+2\sum_{j=1}^{N}(2w_s-w_{j-1}-w_j)|u_j|^2,\qquad w_0=w_N=0.
```

Here $`w_j=1/\tau_j`$. In particular $`K\succeq0`$. Let $`F_N(x)`$ count the eigenvalues of $`K`$ at most $`x`$.

For an upper bound, drop the nonnegative gradient terms on long-gap bonds. The operator then splits into runs of short-gap bonds, with endpoint penalties of at least $`\nu=2(w_s-w_l)>0`$ on both ends of every run. In a run of $`r`$ vertices, extend the two endpoint values linearly to zero over $`m`$ auxiliary edges at each end, with $`m\ge w_s/\nu`$ fixed. The cost of each extension is $`w_s/m`$ times its endpoint modulus squared. The original run energy therefore dominates the energy on the extended Dirichlet interval, and the extended norm dominates the original norm. The run's lowest eigenvalue is at least

```math
4w_s\sin^2\left(\frac{\pi}{2(r+2m-1)}\right).
```

An eigenvalue at most $`x`$ can occur only in a run with $`r\ge \pi\sqrt{w_s/x}-O(1)`$. For any vertex to belong to a run with at least $`r`$ vertices, an all-short interval of $`r-1`$ bonds containing it must occur, and there are at most $`r`$ possible starting positions. Counting all vertices in such runs bounds the eigenvalue count, so for sufficiently small $`x>0`$ there is a fixed $`C_0`$ with

```math
\mathbb E F_N(x)\le C_0 N x^{-1/2}e^{-D/\sqrt{x}}.
```

For a lower bound, partition into disjoint blocks of $`r+2`$ vertices, with two zero-valued collar sites around $`r`$ core sites. On each block whose $`r+1`$ bonds are all short, the lowest Dirichlet vector on the core has Rayleigh quotient $`4w_s\sin^2(\pi/[2(r+1)])`$. Distinct successful blocks give orthogonal trial vectors with zero mutual $`K`$-matrix elements. Take $`r=\lceil\pi\sqrt{w_s/x}\rceil`$. Their number $`X_N(x)`$ has a binomial distribution with $`\lfloor N/(r+2)\rfloor`$ trials and success probability $`p^{r+1}`$, and $`F_N(x)\ge X_N(x)`$ by the min-max principle.

In particular, for $`x=t/(\ln N)^{2/3}`$ with $`t>0`$ fixed, the binomial lower bound gives, with failure probability at most $`e^{-\mathbb E X_N(x)/8}`$,

```math
\ln F_N(x)\ge \ln N-\frac{D}{\sqrt t}(\ln N)^{1/3}-O(\ln\ln N).
```

Indeed, $`\mathbb E X_N(x)`$ grows as $`N^{1-o(1)}`$, and $`X_N(x)\ge \mathbb E X_N(x)/2`$ on this event. The longest runs are unnecessary for the code. The bound counts many runs of the relevant length.

## Achievable rate

Encode in the modes with $`\ell_j\ge4w_s-x`$. Attenuate the output amplitudes mode by mode to the smallest guaranteed transmissivity on that subspace, sending every rejected event to the erasure flag. The resulting channel is an ordinary erasure channel on $`F_N(x)`$ modes, so its capacity is $`f(4w_s-x)\ln F_N(x)`$ for small enough $`x`$. This is also a lower bound on the one-use coherent information of the original channel, by data processing applied to the uniform input on the selected subspace. With $`n=\ln N`$ and $`x=t n^{-2/3}`$ the rate is at least

```math
cn-\left(gt+\frac{cD}{\sqrt t}\right)n^{1/3}-o(n^{1/3}).
```

The minimizing $`t`$ is $`t_*=(cD/(2g))^{2/3}`$, for which the coefficient is $`3(g c^2 D^2)^{1/3}/2^{2/3}`$.

## Converse for arbitrary block codes

Enhance the atomic channel by increasing every transmissivity below $`1/2`$ to $`1/2`$. Per-mode attenuation on the receiver recovers the original channel. The enhanced channel is degradable because its complementary channel is obtained by per-mode attenuation with transmissivity $`(1-\tilde\eta_j)/\tilde\eta_j`$, where $`\tilde\eta_j=\max(\eta_j,1/2)`$. Keep the flag on erasure. Degradability makes coherent information additive and concave. Phase covariance of the channel and complement allows input dephasing in the mode basis when maximizing it.

For diagonal input probabilities $`q_j`$, put $`c_j=2\tilde\eta_j-1=\max(0,f(\ell_j))`$. The receiver's probability vector consists of $`\tilde\eta_jq_j`$ and the erasure probability $`1-\sum_j\tilde\eta_jq_j`$. The complement swaps $`\tilde\eta_j`$ with $`1-\tilde\eta_j`$. Expanding the entropy difference gives $`\sum_j c_j q_j\ln(1/q_j)+O(1)`$, with the remainder bounded independently of $`q`$ and $`N`$, since its terms are weighted averages of bounded functions of the transmissivities and the flag probability. For $`\theta>0`$, maximizing the scalar function $`c_j q\ln(1/q)-\theta q`$ gives the bound

```math
\mathcal Q_N \le \theta+O(1)+\sum_{j:c_j>0}c_j e^{-1-\theta/c_j}.
```

Set $`\theta=cn-k n^{1/3}`$, where $`k<3(g c^2 D^2)^{1/3}/2^{2/3}`$. With $`x_j=4w_s-\ell_j`$, any fixed $`b<g/c`$ satisfies

```math
\theta(1/c_j-1/c)\ge b n x_j
```

for sufficiently small $`x_j\le x_0`$ and sufficiently large $`N`$. This uses $`f(4w_s-x)=c-gx+O(x^2)`$. For $`x_j>x_0`$ with $`c_j>0`$ the left side is at least a positive constant times $`n`$. The expected sum of $`e^{-b n x_j}`$ over $`x_j\le x_0`$ is bounded by

```math
N e^{-bnx_0}+\int_0^{x_0}bn e^{-bnx}\mathbb E F_N(x)\,dx.
```

For any $`D'<D`$, absorb $`x^{-1/2}`$ into a constant times $`e^{(D-D')/\sqrt x}`$. The integral is then at most a constant times $`Nn e^{-J(b,D')n^{1/3}}`$, where

```math
J(b,D')=\inf_{t>0}\left(bt+\frac{D'}{\sqrt t}\right).
```

Since $`c J(g/c,D)=3(g c^2 D^2)^{1/3}/2^{2/3}`$, choose $`b,D'`$ sufficiently close to $`g/c,D`$ that $`cJ(b,D')>k`$. Restoring the factor $`e^{-\theta/c}`$ shows that the expected sum in the capacity bound decays as $`e^{-\Omega(n^{1/3})}`$. Markov's inequality gives $`\mathcal Q_N\le cn-k n^{1/3}+O(1)`$ with a summable failure probability along $`N=2^m`$. This proves the matching upper coefficient on that subsequence. The lower bound above also has summable failure probability there.

The subsequence extends to all $`N`$ almost surely. With the same infinite gap sequence, $`L_{N+1}=L_N\oplus 0+w_N(e_N-e_{N+1})(e_N-e_{N+1})^\dagger`$. Its $`N`$ largest eigenvalues dominate the eigenvalues of $`L_N`$ in descending order. Encode in those $`N`$ modes and attenuate at the receiver to simulate the $`N`$-emitter channel. Both its quantum capacity and its one-use optimized coherent information are therefore nondecreasing with $`N`$, and bracketing by neighboring powers of two changes the expansion by $`O(1)`$. Apply the converse for a countable sequence of $`k`$ approaching its limiting value. If $`c\le0`$, all transmissivities are at most $`1/2`$, and the environment can simulate the atomic channel by attenuation.

## Scope and prior work

The rare-run count is a one-dimensional spectral-edge argument related to Lifshitz tails in random operators. The proof above applies directly to this weighted path with correlated diagonal and off-diagonal disorder. The capacity consequence follows by combining the spectral count with an explicit coding subspace and a degradable comparison for this memory channel.

- Sergey N. Filippov, *Capacity of trace decreasing quantum operations and superadditivity of coherent information for a generalized erasure channel*, J. Phys. A 54, 255301 (2021). The generalized erasure formulation and degradability criteria are inherited. [Paper](https://doi.org/10.1088/1751-8121/abfd61)
- Marek Biskup and Wolfgang König, *Long-time tails in the parabolic Anderson model with bounded potential*, Ann. Probab. 29, 636–682 (2001). They establish Lifshitz tails for a lattice Schrödinger model with independent onsite potential. [Paper](https://arxiv.org/abs/math-ph/0004014)
- Michael Bishop, Vita Borovyk, and Jan Wehr, *Lifschitz Tails for Random Schrödinger Operator in Bernoulli Distributed Potentials*, J. Stat. Phys. 160, 151–162 (2015). Their elementary proof counts Dirichlet-like low modes on favorable stretches of an onsite Bernoulli model. [Paper](https://doi.org/10.1007/s10955-015-1242-9)

[Reproduce the finite spectral count checks](../verification/README.md#random-gap-spectrum).
