# Finite hold time and common phase error

Use dimensionless hold time $`u=t/\tau`$, set $`g=\gamma\tau/2>0`$, and absorb the signs of the nominal commensurate phase into the atomic basis. Let $`\phi`$ be the residual carrier phase of one lattice spacing, with the same phase on every gap. For $`N\ge2`$ the atomic propagator $`U_\phi(u)`$ has Laplace transform
```math
M_\phi(z)^{-1},\qquad
M_\phi(z)=zI+gT(e^{-z+i\phi}),\qquad T(q)_{jk}=q^{|j-k|}.
```
The initial excitation is atomic, the waveguide starts in vacuum, and no controls act during the hold. The comparison to $`\phi=0`$ keeps $`\tau`$ and $`\gamma`$ fixed. Let $`A`$ be the limiting commensurate atomic propagator.

**Finite-hold bound.** Define
```math
\begin{aligned}
r&=\min\{1/2,g/(4+2g)\},\\
D&=2N^{3/2}(1+\sqrt{2g})+4N^2,\\
m_*&=\min\{1,(r/(2D))^2\},\qquad b=1+egN^2,\\
\delta&=\min\{r/2,1/N,m_* /(2b)\},\\
Y&=2egN+2,\qquad V=\max\{8/(g\delta),2/m_*\}+2,\\
C&=1+(YV+(2egN+1)/Y)/\pi.
\end{aligned}
```
For every $`u\ge0`$,
```math
\|U_\phi(u)-A\|_2\le C e^{-\delta u}+gN(N-1)|\phi|u .
```
Here $`\|\cdot\|_2`$ is the operator norm. At fixed $`g>0`$, $`\delta^{-1}=O_g(N^6)`$ and $`C=O_g(N^7)`$. For $`0<\epsilon\le1`$, one sufficient choice is
```math
u=\delta^{-1}\log(2C/\epsilon),\qquad
|\phi|\le \frac{\epsilon}{2gN(N-1)u}.
```
This is a sufficient tolerance at the specified hold, with no claimed optimal exponent. It uses $`u=O_g(N^6\log(N/\epsilon))`$ and allows a phase error of order $`\epsilon/[N^8\log(N/\epsilon)]`$ at fixed $`g`$.

## Uniform resolvent estimates

Write $`M=M_0`$. Let $`L`$ be the path Laplacian and $`P_{\rm end}`$ project onto the two endpoint coordinate vectors. For complex $`q`$, let $`K(q)`$ be tridiagonal with endpoint diagonal entries $`1`$, interior diagonal entries $`1+q^2`$, and adjacent off-diagonal entries $`-q`$. Direct multiplication gives $`K(q)T(q)=(1-q^2)I`$. With $`q=e^{-z}`$,
```math
F(z):=\frac{K(q)M(z)}{zq}
=L+2(\cosh z-1)I+2g\frac{\sinh z}{z}I+(1-e^{-z})P_{\rm end}.
```
The right side is entire and $`F(0)=L+2gI\succeq2gI`$. For $`|z|\le r`$, the series for the three scalar differences show
$`\|F(z)-F(0)\|_2\le(4+2g)|z|\le g`$.
In this disk $`\|F(z)^{-1}\|_2\le1/g`$, and $`\|K(q)/q\|_2\le8`$ by the row and column sum bounds. Consequently $`M(z)^{-1}=F(z)^{-1}K(q)/(zq)`$ for $`0<|z|\le r`$, and
```math
\|M(z)^{-1}\|_2\le\frac8{g|z|},\qquad
\mathrm{Res}_{z=0} M(z)^{-1}=(L+2g I)^{-1}L=A .
```

For real $`y\ne0`$, take $`\|v\|_2=1`$, $`w=M(iy)v`$, and $`\rho=\|w\|_2`$. Since the Hermitian part of $`T(e^{-iy})`$ is the cosine Gram matrix of the two traveling waves,
```math
\left|\sum_j e^{iyj}v_j\right|,\qquad
\left|\sum_j e^{-iyj}v_j\right|
\le\sqrt{2\rho/g}.
```
The first and last rows of $`M(iy)v=w`$ therefore give $`\max(|v_1|,|v_N|)\le(\rho+\sqrt{2g\rho})/|y|`$. The tridiagonal identity yields $`F(iy)v=f`$, where $`\|f\|_2\le4\rho/|y|`$. The interior diagonal of $`F(iy)`$ is the real number $`h=2\cos y+2g\sin(y)/y`$, the off-diagonals are $`-1`$, and its endpoint diagonal is $`h-q`$.

If $`|h|\le2`$, set $`v_0=qv_1`$ and run the recurrence $`v_{j+1}=h v_j-v_{j-1}-f_j`$. The homogeneous polynomials are the Chebyshev polynomials of the second kind, with modulus at most $`k+1`$ at $`h/2\in[-1,1]`$. Each coordinate satisfies $`|v_j|\le 2N|v_1|+N^{3/2}\|f\|_2`$. Hence $`\|v\|_2\le2N^{3/2}|v_1|+N^2\|f\|_2`$.

If $`|h|\ge2`$, use the interior Dirichlet problem with endpoints $`v_1,v_N`$. For $`h\le-2`$, multiply coordinates by alternating signs and multiply the recurrence by $`-1`$, which reduces it to the positive case without changing the norms. For $`h\ge2`$, the homogeneous solution is bounded pointwise in modulus by the larger endpoint modulus, by the discrete maximum principle. The zero-endpoint source response has norm at most $`(N-1)^2\|f\|_2/4`$, by the least eigenvalue of the Dirichlet path Laplacian. For $`N=2`$, only the endpoint bound is needed. Both cases imply
```math
1\le 2N^{3/2}\max(|v_1|,|v_N|)+N^2\|f\|_2 .
```
If $`\rho\le1`$, the preceding estimates yield $`1\le D\sqrt\rho/|y|`$. Thus for $`|y|\ge r/2`$, $`s_{\min}(M(iy))\ge m_*`$.

For $`-1/N\le \Re z\le0`$, $`\|M'(z)\|_2\le b`$ by row and column sums. For $`-\delta\le x\le0`$ and $`|y|\ge r/2`$, this gives $`s_{\min}(M(x+iy))\ge m_* /2`$. For smaller $`|y|`$, the disk resolvent bound applies. For $`\Re z>0`$, the Hermitian part of $`T(e^{-z})`$ is a positive definite average of two diagonal unitary conjugates of $`[e^{-\Re z|j-k|}]`$, a positive definite Toeplitz covariance matrix. Consequently $`M^{-1}`$ has no other poles on or to the right of $`\Re z=-\delta`$.

Subtract $`I/(z+1)`$ from $`M(z)^{-1}`$ and shift the inverse Laplace contour to $`\Re z=-\delta`$. Its pole at zero has residue $`A`$. On the shifted line the norm of the subtracted integrand is bounded by $`V`$ for $`|\Im z|\le Y`$. Further out, $`\|gT(e^{-z})\|_2\le egN`$, so the Neumann series about $`zI`$ bounds $`\|M(z)^{-1}-I/z\|_2\le2egN/|z|^2`$. Also $`\|I/z-I/(z+1)\|_2\le1/|\Im z|^2`$. The subtracted resolvent decays as $`O(|\Im z|^{-2})`$ uniformly throughout the contour deformation. The resulting vertical integral and the added $`Ie^{-u}`$ prove the commensurate finite-hold bound.

## Common phase error and coding rate

Let $`J_d`$ have ones at distance $`d`$ off the main diagonal, with $`\|J_d\|_2\le2`$. The delayed coupling at delay $`d`$ changes by $`-g(e^{id\phi}-1)J_d`$. The resolvent identity gives the causal convolution
```math
U_\phi(u)-U_0(u)=-g\sum_{d=1}^{N-1}(e^{id\phi}-1)\int_d^u U_0(u-s)J_dU_\phi(s-d)\,ds,
```
where a term is zero if $`u\lt d`$. Both propagators are contractions because they are compressions of the single-excitation unitary evolution onto the atomic input/output sector. Integrating over the hold then gives
```math
\|U_\phi(u)-U_0(u)\|_2
\le2g u\sum_{d=1}^{N-1}d|\phi|
=gN(N-1)|\phi|u .
```
No expansion in the phase error is used.

Order the eigenvalues of $`A`$ in decreasing order, $`\alpha_1\ge\cdots\ge\alpha_N`$, and set $`\epsilon_u=Ce^{-\delta u}+gN(N-1)|\phi|u`$ using the constant displayed at the outset. For any $`2\le k\le N`$, the $`k`$-th singular value of $`U_\phi(u)`$ is at least $`(\alpha_k-\epsilon_u)_+`$. Encode into its leading $`k`$ right singular modes. On surviving atomic excitations, rotate the output singular basis and use a diagonal contraction to equalize survival to the weakest of those $`k`$ modes. Flag contraction failure together with physical loss, and charge every use. The resulting uniform erasure channel gives
```math
Q_{N,\phi}(u)\ge\big[2(\alpha_k-\epsilon_u)_+^2-1\big]_+\log_2 k
```
qubits per use, each use consuming one initial atomic excitation and a fresh vacuum field. This coding statement assumes the encoder and decoder know the channel $`(u,\phi)`$, even when the phase is close to zero. With fixed $`0<\gamma\tau<4(\sqrt2-1)`$, taking $`k\asymp N/\sqrt{\log N}`$ and $`\epsilon_u=O(1/\log N)`$ preserves the commensurate achievable log-log rate through its bounded remainder. The result measures capacity per use of the memory. The waiting time is $`t=\tau u`$ in physical units.

A matching upper estimate follows by increasing the ordered finite-hold transmissivities to
```math
\eta_j^+=\max\{1/2,\min(1,(\alpha_j+\epsilon_u)^2)\}.
```
The increased channel reproduces the finite-hold channel by output attenuation in its singular basis, so it bounds the original regularized capacity. It is degradable since its complementary success block can be obtained from the receiver's success block by an attenuation with mode transmissivities $`(1-\eta_j^+)/\eta_j^+`$. Phase covariance and concavity of coherent information permit diagonal inputs $`p`$. The receiver and environment distributions are $`\{\eta_j^+p_j,1-\sum_j\eta_j^+p_j\}`$ and $`\{(1-\eta_j^+)p_j,\sum_j\eta_j^+p_j\}`$, respectively. Their entropy difference is
```math
\sum_j p_j(2\eta_j^+-1)\log_2(1/p_j)+O(1)
```
with a uniform dimension-independent remainder, because $`x\log_2 x`$ is bounded on $`[0,1]`$ and the per-mode remainders are weighted by $`p_j`$. Each coefficient $`2\eta_j^+-1`$ exceeds its commensurate clipped counterpart $`(2\alpha_j^2-1)_+`$ by at most $`4\epsilon_u`$. Thus the weighted-entropy upper bound for the commensurate case also bounds the finite-hold capacity, with an added $`4\epsilon_u\log_2N+O(1)`$. Along the stated finite-hold and phase-error choices with $`\epsilon_u=O(1/\log N)`$, both capacity terms therefore agree with the commensurate expansion through a bounded remainder.

## Infinite hold at fixed phase mismatch

If the common residual phase is away from an integer multiple of π, the zero-frequency delay matrix is invertible. For the matrix $`T(q)`$, subtracting $`q`$ times each row from the row below it, starting at the bottom, gives $`\det T(q)=(1-q^2)^{N-1}`$. At zero frequency $`q=e^{i\phi}`$. The two traveling-wave argument in the [channel proof](channel.md#long-time-residue) also excludes nonzero imaginary poles with this shifted phase. Each fixed mismatched array therefore loses its atomic survivor at infinite hold. The finite-time estimate quantifies a window in which useful storage remains. For a distinct limit with a known common mismatch and a scaled hold of order $`1/\phi^2`$, the [metastable channel theorem](metastable-memory.md) computes the modal leakage after removing the acquired phase at atomic readout. Its fixed-array perturbation estimate does not replace the uniform finite-size norm bound above.
