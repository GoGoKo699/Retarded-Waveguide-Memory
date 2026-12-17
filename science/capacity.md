# Quantum capacity of the atomic memory

Each use starts with exactly one atomic excitation distributed over $`N`$ sites and a fresh waveguide vacuum. After passive storage, the receiver acts on the atoms. The atomic ground state is an erasure flag. Information rates are unassisted and count every use, including all erasures. We take the long-storage-time limit at fixed $`N`$ to obtain the channel, the coding-block limit to define its capacity, and then the large-$`N`$ limit. The rate is per initialized array use.

The atomic survival amplitudes in the normal-mode basis are $`\ell_j/(\ell_j+a)`$, where $`a=\gamma\tau`$, $`\gamma`$ is the single-emitter population decay rate, $`\tau`$ is the adjacent-emitter propagation time, and

```math
\ell_j=2-2\cos(\pi j/N),\qquad 0\le j\le N-1.
```

Write $`\eta_j=[\ell_j/(\ell_j+a)]^2`$ for the corresponding survival probabilities, $`Q_N(a)`$ for capacity in qubits per use, and $`\mathcal Q_N(a)=(\ln 2)Q_N(a)`$ for capacity in nats per use. See the [atomic channel](channel.md) for the delay model and the survival powers. The derivation below takes $`a>0`$.

## Main result

Let $`a_*=4(\sqrt 2-1)`$. For every fixed $`0\lt a\lt a_*`$, put

```math
c=2\left(\frac{4}{4+a}\right)^2-1,\qquad
d=\frac{16\pi^2a}{(4+a)^3}.
```

Then

```math
\boxed{\mathcal Q_N(a)=c\left[
\ln N-\frac12\ln\ln N
+\ln\left(\frac12\sqrt{\frac{\pi c}{d}}\right)
\right]+o(1).}
```

The asymptotically optimal weighted-entropy distribution concentrates on the top $`O(N/\sqrt{\ln N})`$ modes in the following sense. The mode index deficit, divided by $`N/\sqrt{\ln N}`$, converges in distribution to a half-Gaussian. The width of this range accounts for the $`-\tfrac{c}{2}\ln\ln N`$ correction.

For $`N\ge 3`$, the capacity is positive exactly when

```math
a<(\sqrt 2-1)[2+2\cos(\pi/N)].
```

Thus $`Q_N(a)=0`$ at and above $`a_*`$ for every finite $`N`$. With two sites the capacity vanishes for every $`a>0`$.

## The generalized erasure channel

Let $`\lvert e\rangle`$ be the erasure flag, which is orthogonal to the mode states. In suitable output and environment bases the Stinespring isometry is

```math
V\lvert j\rangle=
\sqrt{\eta_j}\lvert j\rangle_B\lvert e\rangle_E
+\sqrt{1-\eta_j}\lvert e\rangle_B\lvert j\rangle_E.
```

A surviving atomic excitation requires the field to be in vacuum. On the erased branch the field states have Gram matrix $`\mathrm{diag}(1-\eta_j)`$ by conservation of inner products. The complementary channel interchanges $`\eta_j`$ and $`1-\eta_j`$. This is the single-survival-Kraus generalized erasure channel studied by Filippov. His results on composition, degradability, and antidegradability apply to this representation. [Filippov, J. Phys. A 54, 255301 (2021)](https://doi.org/10.1088/1751-8121/abfd61)

A receiver filter transmits mode $`j`$ with amplitude $`\sqrt{t_j}`$ and sends its failure to the erasure flag. It preserves coherence within its successful branch and sends a preexisting flag to the same flag. Its composition with the memory changes $`\eta_j`$ to $`t_j\eta_j`$. A memory with all $`\eta_j\ge 1/2`$ is degradable because $`t_j=(1-\eta_j)/\eta_j`$ gives the complement. If all $`\eta_j\le 1/2`$, the complement can be filtered to simulate the receiver and the memory is antidegradable.

The latter argument proves the zero-capacity side of the finite-$`N`$ threshold. For its positive side, take a diagonal mixture with weight $`p`$ on a mode satisfying $`\eta_j>1/2`$ and weight $`1-p`$ on a distinct mode with survival probability in $`(0,1)`$. The second mode is available for $`N\ge3`$ and $`a>0`$. As $`p\downarrow0`$, the receiver and environment acquire new eigenvalues $`p\eta_j`$ and $`p(1-\eta_j)`$. All their other nonzero eigenvalues vary smoothly. The coherent information in nats is

```math
(2\eta_j-1)p\ln(1/p)+O(p)>0
```

for sufficiently small $`p`$, which gives a positive achievable rate. For $`N=2`$, the only surviving mode has rank one, so the receiver's channel is measure and prepare. The ideal zero-delay model has $`N-1`$ perfectly surviving dark modes and one erased bright mode. Dark-subspace encoding gives $`Q_N(0)=\log_2(N-1)`$ for $`N\ge2`$. For the converse the channel is degradable by reading the survival flag, and for any input its coherent information is the probability of dark survival times the conditional entropy in that subspace.

## An upper bound for arbitrary codes

Define $`u_j=\max(\eta_j,1/2)`$ and $`c_j=2u_j-1`$. Call the channel with probabilities $`u_j`$ the lifted channel. Filtering with $`t_j=\eta_j/u_j`$ recovers the physical channel, so its capacity bounds the physical capacity. The lifted channel is degradable. Additivity of its optimized coherent information follows by applying the degrading map to each output of a possibly entangled block input. Total correlation cannot increase under these maps, so the entropy difference between the block receiver and block environment is bounded by the sum of their marginal entropy differences. Coherent information is concave because for any input ensemble the increase from mixing is the receiver Holevo information minus the environment Holevo information, which is nonnegative under degradation. The coherent-information coding theorem then gives the one-use capacity formula for the lifted channel. [Devetak, IEEE Trans. Inf. Theory 51, 44–55 (2005)](https://arxiv.org/abs/quant-ph/0304127)

Diagonal phase covariance and concavity show that a diagonal input attains the lifted optimum. Write $`p_j`$ for the input probabilities and $`q=\sum_jp_ju_j`$. The receiver eigenvalues are $`(p_ju_j)_j`$ and $`1-q`$, and the environment eigenvalues are $`(p_j(1-u_j))_j`$ and $`q`$. The resulting coherent information in nats is

```math
\begin{aligned}
I(p)&=W(p)+R(p),\\
W(p)&=\sum_j c_jp_j\ln(1/p_j),\\
R(p)&=\sum_jp_j\phi(u_j)-\phi(q),
\end{aligned}
```

where $`\phi(x)=(1-x)\ln(1-x)-x\ln x`$, with $`0\ln 0=0`$. The function $`\phi`$ is bounded, continuous, and convex on $`[1/2,1]`$, so $`0\le R(p)\le 2/e`$. The formula also applies to the physical channel on the subspace of modes with $`\eta_j>1/2`$.

## Coding construction

For a direct construction at fixed $`a\lt a_*`$, choose the $`m=\lfloor N/\sqrt{\ln N}\rfloor`$ modes with largest $`\eta_j`$. Prepare and coherently extract this subspace in the path normal-mode basis. Attenuate each successful mode to the weakest survival probability $`\eta_{\min}`$ of those $`m`$ modes. The resulting channel is the standard $`m`$-dimensional quantum erasure channel with erasure probability $`1-\eta_{\min}`$. Its capacity-achieving block codes give an all-use rate $`(2\eta_{\min}-1)\ln m`$ in nats for sufficiently large $`N`$. The quadratic variation of $`\eta_j`$ at the upper edge gives $`2\eta_{\min}-1=c-O(1/\ln N)`$. Therefore this construction attains $`c(\ln N-\tfrac12\ln\ln N)-O(1)`$ per initialized use. [Bennett, DiVincenzo, and Smolin, Phys. Rev. Lett. 78, 3217 (1997)](https://doi.org/10.1103/PhysRevLett.78.3217)

To attain the sharp constant, use the probability distribution maximizing $`W`$, derived below. Its support lies in the subspace with original $`\eta_j>1/2`$. Coherent-information coding with that diagonal input gives the sharpened rate using the original atom-only channel. Each constituent channel use in either code consumes a freshly initialized array with one excitation and a fresh waveguide vacuum. Erasure flags enter the decoder for their original uses.

## Eventual exact single-letter formula

For fixed $`0\lt a\lt a_*`$ and all sufficiently large $`N`$, the physical capacity equals $`\max_p I(p)`$ of the lifted channel. Let $`p`$ maximize the lifted objective and set $`\bar c=\sum_jp_jc_j`$. Derivatives of $`R`$ are uniformly bounded in $`N`$ at such a point. Using the displayed formula as an extension off the simplex gives $`\partial_jR=\phi(u_j)-u_j\phi'(q)`$, which is bounded because $`q\in[1/2,(4/(4+a))^2]`$.

Any coordinate with $`c_j>0`$ has positive probability at the maximizer. Moving a small mass into an empty such coordinate raises $`W`$ by order $`p_j\ln(1/p_j)`$, while the other terms change by $`O(p_j)`$. The derivatives over the positive-probability coordinates must equal one simplex multiplier $`\lambda`$. Averaging them against $`p`$ gives

```math
\lambda=W(p)-\bar c+\sum_jp_j\,\partial_jR(p)
=W(p)+O_a(1).
```

The uniform input on the top $`m`$ modes gives $`W=c\ln N-O_a(\ln\ln N)`$. Since $`R`$ is bounded, the maximizing $`p`$ also has $`W(p)`$ at least this large up to a constant. Hence $`\lambda`$ diverges with $`N`$. A positive-probability coordinate with $`c_j=0`$ would have derivative $`\partial_jR(p)`$, which is bounded. Thus every maximizing input is supported on the modes with original $`\eta_j>1/2`$ for sufficiently large $`N`$. The same input in the physical channel attains the lifted upper bound through coherent-information coding.

## Sharp asymptotics

Let $`W_N=\max_p W(p)`$. For any $`p`$,

```math
W(p)\le\bar c\ln N+\frac{1}{e}.
```

After subtracting $`\bar c\ln N`$, each summand with $`p_j\le 1/N`$ is at most $`1/(eN)`$ and the other summands are nonpositive. The top-band uniform distribution gives $`W_N\ge c\ln N-O_a(\ln\ln N)`$. This forces $`\bar c\to c`$ both at a maximizer of $`W`$ and at a maximizer of $`I`$, since the difference between the two objectives is bounded. The random variable $`u_j`$ with law $`p`$ is bounded above by $`u_*=(4/(4+a))^2`$, and $`\bar c\to c`$ implies its mean tends to $`u_*`$. Continuity of $`\phi`$ then gives $`R(p)\to 0`$ for both maximizing distributions. Thus the physical capacity satisfies $`\mathcal Q_N(a)=W_N+o(1)`$.

For large $`N`$ there is a unique positive $`\theta_N`$ solving

```math
\sum_{j:c_j>0}\exp(-1-\theta_N/c_j)=1.
```

There are a growing number of terms, the sum decreases strictly, and it tends to zero as $`\theta_N\to\infty`$. The $`W`$-maximizing distribution is $`p_j=\exp(-1-\theta_N/c_j)`$ on these modes and zero elsewhere. This follows by maximizing each term of $`W(p)-\theta_N\sum_jp_j`$ separately, with the displayed normalization making its unconstrained coordinatewise optimum feasible. In particular, $`W_N=\theta_N+\bar c`$. The upper bound $`W_N\le c\ln N+1/e`$ and the top-band lower bound give $`\theta_N/\ln N\to c`$.

Write $`r=N-j`$. The upper path edge has

```math
\begin{aligned}
\ell_{N-r}&=4-\pi^2(r/N)^2+O((r/N)^4),\\
c_{N-r}&=c-d(r/N)^2+O((r/N)^4).
\end{aligned}
```

The gap $`c-c_{N-r}`$ is at least a positive $`a`$-dependent constant times $`(r/N)^2`$ over the full band. This follows from the positive quadratic edge coefficient, continuity away from the edge, and strict inequality $`c_j\lt c`$ there. For positive $`c_{N-r}`$ it also gives

```math
\frac{1}{c_{N-r}}-\frac{1}{c}\ge\frac{c-c_{N-r}}{c^2}.
```

At fixed $`x=r\sqrt{\ln N}/N`$, $`\theta_N(1/c_{N-r}-1/c)`$ tends to $`(d/c)x^2`$. The global bound gives an integrable Gaussian envelope for the summands on this mesh. Riemann summation of the normalization equation therefore yields

```math
e=e^{-\theta_N/c}\frac{N}{\sqrt{\ln N}}
\left[\int_0^\infty e^{-(d/c)x^2}\,dx+o(1)\right].
```

Since $`\bar c\to c`$, the constant $`-c`$ arising from the left-hand side cancels against $`\bar c`$ in $`W_N`$. The integral is $`\tfrac12\sqrt{\pi c/d}`$, giving the claimed expansion. The same normalization gives the stated half-Gaussian limit for the optimizing distribution.

For a weak known common carrier mismatch, the [metastable-memory theorem](metastable-memory.md) uses the same receiver-attenuation comparison and weighted entropy calculation with a time-dependent survival spectrum. Its ordered weak-mismatch limit differs from the commensurate stationary limit here.

## Crossover to instantaneous propagation

Suppose $`a=a_N>0`$ with $`a_N\ln N\to\alpha\in[0,\infty)`$. Then the capacity in nats obeys

```math
\mathcal Q_N(a_N)=\ln N+\ln\left[\int_0^1
\exp\left(-\frac{4\alpha}{2-2\cos(\pi x)}\right)\,dx\right]+o(1).
```

The integrand's value at $`x=0`$ does not affect the formula. To verify it, for a bounded real $`t`$ put $`\theta=\ln N+t`$. On any interval $`j/N\in[\delta,1]`$ with $`\delta>0`$, the expression $`\theta(1/c_j-1)`$ differs from $`4\alpha/[2-2\cos(\pi j/N)]`$ by a uniformly vanishing error. For positive $`c_j`$, the terms $`\exp[-\theta(1/c_j-1)]`$ are at most one, and the excluded modes contribute zero. Applying Riemann sums away from zero and bounding the contribution of the remaining short interval gives the integral. Monotonicity of the normalization sum at $`\theta=\ln N+t`$ now locates its root at $`\ln N-1`$ plus the logarithm of the integral, up to $`o(1)`$.

The bound $`W(p)\le\bar c\ln N+1/e`$ forces $`\bar c\to1`$ for both maximizers, since $`W_N\ge\theta_N`$ and $`R`$ is bounded. The corresponding average survival then tends to one, which again gives $`R\to0`$. The $`W`$-maximizing input is supported on modes with original survival strictly greater than $`1/2`$, so its physical coherent information gives the lower bound. The lifted capacity provides the upper bound. This limiting order quantifies the approach to the zero-delay memory and the range where the fixed-positive-delay expansion is nonuniform.
