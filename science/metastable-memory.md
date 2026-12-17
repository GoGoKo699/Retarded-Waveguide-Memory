# Capacity during a metastable hold

At exact commensuration, the atomic survivor has a nonzero infinite-time limit. A fixed nonzero mismatch eventually removes this survivor. Between these limits there is a regime with a long, but useful, hold: a known common mismatch produces a coherent phase at first order and physical leakage only at second order.

Use the [same delay model](finite-time.md), with dimensionless time $`u=t/\tau`$, positive delay $`a=\gamma\tau`$, and a residual carrier phase $`\phi`$ per gap. The encoder and receiver know the channel parameters; the field is inaccessible throughout. A fresh vacuum field and one initial atomic excitation are charged per use, and every erasure counts. The comparison varies the common carrier phase while holding the propagation times and linewidth fixed in the stated ideal model. No control acts during the hold.

## The metastable channel

Let $`L`$ be the path Laplacian, $`v_j`$ its normalized real cosine modes and $`P_j=v_jv_j^{\mathsf T}`$ for $`0\le j\lt N`$. Put

```math
\ell_j=2-2\cos(\pi j/N),\qquad
\alpha_j=\frac{\ell_j}{\ell_j+a}.
```

```math
p_j=\frac4N\cos^2\!\left(\frac{\pi j}{2N}\right),\quad
\kappa_j=\frac{a\ell_jp_j}{(\ell_j+a)^3}\quad(1\le j\lt N).
```

Fix the array size and a positive scaled hold $`s=\phi^2u`$. As $`\phi\to0`$ with $`u=s/\phi^2`$, an atomic output unitary determined by the known phase removes a reversible mode-dependent rotation. The survivor then converges to

```math
A_s=\sum_{j=1}^{N-1}\alpha_j e^{-\kappa_j s}P_j,
\qquad
\eta_j(s)=\alpha_j^2e^{-2\kappa_j s}.
```

The uniform mode has zero survivor. The resulting channel is the generalized erasure channel with survival powers $`\eta_j(s)`$ and the all-ground flag. The capacity converges to its capacity at each fixed array size. The right-continuous extension at $`s=0`$ is the commensurate late-time channel, not the physical propagator at hold time zero.

The leading high-mode width is

```math
\kappa_{N-r}=\frac{4a\pi^2}{(4+a)^3}
\frac{r^2}{N^3}\left[1+O((r/N)^2)\right],\qquad r/N\to0.
```

Thus there is a range of different metastable lifetimes even at the same mismatch. A long-lived mode alone, however, does not provide a large quantum memory.

## Capacity as the hold increases

Let $`\eta_*=(4/(4+a))^2`$ and assume $`0\lt a\lt4(\sqrt2-1)`$. Define $`c=2\eta_*-1\gt0`$, $`\sigma\gt0`$, and choose scaled holds $`s_N=\sigma N^{1+\beta}`$. First take the weak-mismatch limit for each fixed array and its prescribed $`s_N`$; only then take the large-array limit. For $`0\le\beta\lt2`$, set $`\nu=1-\beta/2`$. The unassisted capacity of these limiting channels, in nats per initialized array use, is

```math
\mathcal Q_N^{\mathrm{meta}}(s_N)=
c\left[\nu\ln N-\tfrac12\ln\ln N
+\ln\!\left(\tfrac12\sqrt{\frac{\pi c}{\nu d_\beta}}\right)\right]+o(1).
```

The edge constants are

```math
d=\frac{16\pi^2a}{(4+a)^3},\qquad K=\frac{4a\pi^2}{(4+a)^3}.
```

The coefficient $`d_\beta`$ is given by

```math
d_0=d+4\eta_* K\sigma,\qquad
d_\beta=4\eta_* K\sigma\quad(0\lt\beta\lt2).
```

Divide this rate by $`\ln 2`$ for qubits per use. At $`s_N=\sigma N`$ the two commensurate scaling terms survive, with a different additive constant. At longer polynomial holds the leading coefficient decreases, because only a band of order $`N^\nu/\sqrt{\ln N}`$ modes contributes. At $`\beta=2`$ capacity is bounded independently of size; for $`\beta\gt2`$ the limiting channels are eventually antidegradable. When $`a\ge4(\sqrt2-1)`$, every metastable channel is antidegradable at every size because the commensurate survival powers already lie below one half.

These are capacity per use statements, not rates per unit wall-clock time. They do not give a tolerance at a simultaneous large array and nonzero phase error. The older [finite-hold estimate](finite-time.md) provides an independent finite-size sufficient tolerance without using the metastable phase compensation.

## Proof of the modal decay

The Laplace transform of the survivor is $`M_\phi(z)^{-1}`$ with $`M_\phi(z)=zI+(a/2)T(q)`$, $`T(q)_{ik}=q^{|i-k|}`$ and $`q=e^{-z+i\phi}`$. Use the tridiagonal kernel $`K(q)`$ from the [finite-hold proof](finite-time.md#uniform-resolvent-estimates); in this section the matrix $`K(q)`$ is distinct from the scalar edge coefficient above. It obeys $`K(q)T(q)=(1-q^2)I`$. Write $`P_{\rm end}`$ for the projector onto the two endpoint coordinates and define $`G(z,\phi)=K(q)M_\phi(z)/q`$. Writing $`y=z-i\phi`$ for the argument shift, direct multiplication gives

```math
G(z,\phi)=z\left[L+2(\cosh y-1)I+(1-e^{-y})P_{\rm end}\right]+a\sinh y\,I.
```

Rescale $`z=\phi w`$. For each fixed array the matrix $`G(\phi w,\phi)/\phi`$ extends analytically to zero mismatch, and its expansion is

```math
w(L+aI)-iaI+\phi w(w-i)P_{\rm end}+O_N(\phi^2).
```

The determinant of the leading matrix has distinct simple roots $`w_j=ia/(\ell_j+a)`$. The root $`j=0`$ is artificial: at $`z=i\phi`$ the kernel is $`K(1)=L`$, while $`M_\phi(i\phi)`$ is invertible at small nonzero real mismatch. The other roots satisfy $`q\ne\pm1`$ for sufficiently small nonzero mismatch, making $`K(q)`$ invertible. They are simple poles of the original inverse. Analytic implicit differentiation at a simple root, taking the matrix element in its normalized mode, gives

```math
z_j(\phi)=\frac{ia}{\ell_j+a}\phi-\kappa_j\phi^2+O_N(\phi^3).
```

Indeed the derivative of the rescaled matrix with respect to $`w`$ is initially $`L+aI`$. The coefficient of $`\phi`$ is $`w_j(w_j-i)P_{\rm end}`$, and its expectation in mode $`v_j`$ is $`a\ell_jp_j/(\ell_j+a)^2`$. Dividing by $`\ell_j+a`$ and negating yields the stated decay coefficient. The endpoint weight is $`p_j=v_j^{\mathsf T}P_{\rm end}v_j`$; substituting the normalized cosine vectors gives its displayed formula.

Denote the residue of the original inverse at this pole by $`R_j(\phi)`$. The derivative of $`G(z,\phi)`$ with respect to $`z`$ tends to $`L+aI`$ at the pole. The left and right null vectors of the symmetric matrix tend to $`v_j`$, and $`K(q)/q\to L`$. The residue identity for a simple matrix root applied to $`M_\phi^{-1}=G^{-1}K(q)/q`$ therefore gives

```math
R_j(\phi)\longrightarrow\frac{P_jL}{\ell_j+a}=\alpha_jP_j.
```

The bright-block elimination in the [commensurate residue proof](channel.md#long-time-residue) shows that the determinant of the original matrix at zero mismatch has a zero of order exactly $`N-1`$: the dark block begins with $`z`$ times an invertible matrix, and the bright block is invertible. Continuity and the argument principle on a small circle about zero then give exactly $`N-1`$ roots inside it at small mismatch. These are the roots already found above.

### Control the remaining poles and the channel limit

For fixed array choose a positive $`\delta\lt1`$ as in the finite-hold contour proof, or smaller. Outside a small circle around zero there are no commensurate poles in the strip with real part between $`-\delta`$ and zero. On the bounded imaginary portion of the strip the inverse remains bounded for sufficiently small real mismatch, by uniform convergence of $`M_\phi\to M_0`$ away from the circle. At large imaginary frequency the diagonal term dominates uniformly because $`|q|`$ depends only on the real part of $`z`$. The right half-plane positivity argument also holds at shifted carrier phase: only the traveling-wave phase in its cosine Gram matrix changes. Consequently all other poles stay to the left of the fixed contour.

The inverse Laplace integral, subtracting $`I/(z+1)`$ as in the finite-hold proof, has uniformly integrable remainder on this contour. Its finite-frequency norm is bounded, and the subtracted integrand decays quadratically at large imaginary frequency by the same Neumann estimate. Taking residues and shifting therefore yields

```math
U_\phi(u)=\sum_{j=1}^{N-1}e^{z_j(\phi)u}R_j(\phi)+O_N(e^{-\delta u}).
```

At $`u=s/\phi^2`$, the known atomic output unitary

```math
V_\phi(u)=\exp\left(-iu\phi\sum_{j=1}^{N-1}
\frac{a}{\ell_j+a}P_j\right)
```

removes the first-order phase. The higher-order pole shift has accumulated exponent of order $`O_N(s|\phi|)`$, which vanishes for fixed array and fixed scaled hold. The residues converge in matrix norm and the other poles give a vanishing remainder. It follows that $`V_\phi(u)U_\phi(u)\to A_s`$ in operator norm.

Extend this unitary to fix the ground-state erasure flag. Both survivor matrices are contractions, and the channel has the form in [Channel and modes](channel.md#channel-and-modes). If the survivor amplitude changes by operator norm $`\epsilon`$, the change of the success map has diamond norm at most $`2\epsilon`$ and the change of the flagged failure map has diamond norm at most $`2\epsilon`$. The resulting channel therefore converges in diamond norm. Continuity of unassisted quantum capacity at fixed finite output dimension [Leung and Smith](../references/RELATED_WORK.md#metastable-widths-and-capacity) proves the capacity convergence stated above. No dimension-uniform continuity assumption is required.

## Matching rate proof

The [capacity proof](capacity.md) cannot be replaced by an unrestricted degradability assumption for the mixed-transmissivity channel. Instead enhance each original power to $`u_j=\max(1/2,\eta_j(s_N))`$. Receiver attenuation recovers the physical channel from this auxiliary one, which is degradable. Its diagonal coherent information in nats is

```math
I(p)=W(p)+R(p),\qquad W(p)=\sum_j c_jp_j\ln(1/p_j),\quad
c_j=2u_j-1.
```

Here $`R(p)`$ is the bounded continuous remainder established in the [original converse](capacity.md#an-upper-bound-for-arbitrary-codes), with $`0\le R(p)\le2/e`$. This bounds arbitrary regularized codes, not just independent mode encodings.

For $`r=N-j`$ near the upper edge, the pole formula and cosine expansion give

```math
\kappa_{N-r}=K\frac{r^2}{N^3}[1+O((r/N)^2)],\qquad
2\alpha_{N-r}^2-1=c-d(r/N)^2+O((r/N)^4).
```

At $`0\le\beta\lt2`$ the modes with $`r\le\lfloor N^\nu/\sqrt{\ln N}\rfloor`$ all have survival powers above one half for sufficiently large arrays, with weights $`c_j=c-O(1/\ln N)`$ uniformly. Encode in these modes, attenuate to their weakest power, and use an ordinary erasure code across independent uses. This is a constructive lower bound of $`c(\nu\ln N-\tfrac12\ln\ln N)-O(1)`$, with attenuation failures included in the flag.

For the converse, a positive weight requires $`\ell_j\gt a/(\sqrt2-1)`$, bounding $`a\ell_j/(\ell_j+a)^3`$ below by a positive constant independent of array size. Since $`\sin(\pi r/(2N))\ge r/N`$, the endpoint weight obeys $`p_j\ge4r^2/N^3`$. Therefore $`\kappa_j s_N\ge b(r/N^\nu)^2`$ for a fixed positive number $`b`$. Positivity of the weight also gives $`\kappa_j s_N\le\tfrac12\ln(2\eta_*)`$. The number $`m_{\rm good}`$ of positive weights is thus of order at most $`N^\nu`$. Furthermore, using a linear lower bound on $`1-e^{-x}`$ over this bounded positive interval gives

```math
c-c_j\ge b'(r/N^\nu)^2\qquad(c_j\gt0)
```

with fixed positive $`b'`$. This furnishes a global edge envelope, including modes far from the quadratic expansion.

The weighted entropy maximum has the same normalization equation as before: for large arrays its positive multiplier $`\theta_N`$ satisfies

```math
\sum_{j:c_j\gt0}\exp(-1-\theta_N/c_j)=1,
\qquad W_N=\theta_N+\bar c,\qquad\bar c=\sum_jp_jc_j,
```

at the maximizing distribution. This follows by maximizing each scalar summand with its normalization penalty. For any input distribution,

```math
W(p)\le\bar c\ln m_{\rm good}+1/e.
```

To verify this inequality, subtract $`\bar c\ln m_{\rm good}`$ and bound each positive-weight term with $`p_j\le1/m_{\rm good}`$ by $`1/(e m_{\rm good})`$; all other terms are nonpositive. The constructive lower bound and the number bound imply $`\theta_N/\ln N\to c\nu`$ and force $`\bar c\to c`$ at both the weighted-entropy and the enhanced coherent-information maximizers. The enhanced average survival approaches $`\eta_*`$, so its bounded continuous remainder tends to zero. The weighted-entropy optimizer uses only physical modes with powers above one half and its coherent information is achievable on the original channel. This sandwiches the physical capacity at $`W_N+o(1)`$.

Set $`x=r\sqrt{\ln N}/N^\nu`$. At fixed positive $`x`$, expansion of the exponential survival gives

```math
(c-c_{N-r})\ln N\longrightarrow d_\beta x^2 .
```

The global edge envelope and the multiplier estimate bound the normalized summands by an integrable Gaussian. Terms whose weight is zero are omitted. Riemann summation in the normalization equation yields

```math
e=e^{-\theta_N/c}\frac{N^\nu}{\sqrt{\ln N}}
\left[\int_0^\infty e^{-(\nu d_\beta/c)x^2}\,dx+o(1)\right].
```

Together with $`\bar c\to c`$ and the Gaussian integral, this proves the sharp additive constant. When $`\beta=2`$, there are at most a constant number of positive weights, so the same enhanced bound is bounded (if there are none, capacity is zero). For $`\beta\gt2`$, even the lower bound on the decay exponent for $`r=1`$ diverges for any candidate positive-weight mode. There are eventually none and the channel is antidegradable.

## Physical and mathematical scope

The linewidth at the high edge is a population decay rate of $`2\kappa_{N-r}\phi^2/\tau`$ to leading order in mismatch, rather than an atomic survival power at time zero. In the small-delay limit its coefficient recovers the known Markov waveguide Bragg-edge law. The [prior-work comparison](../references/RELATED_WORK.md#metastable-widths-and-capacity) credits this linewidth scaling and the earlier two-atom quasi-bound-state behavior. The addition is its full positive-delay atomic residue, the metastable channel, and the matched quantum capacity of a growing band of usable modes.

The proof retains the original one-excitation ideal delay model, a static known common phase, and ideal atomic endpoint operations. It never assumes that unknown phase, nonuniform phase mismatch, additional losses, or arbitrary dispersion are corrected. It uses the ordered weak-mismatch and large-array limits; a uniform jointly scaling mismatch and array theorem requires further pole-separation and error control.

[Finite verification](../verification/README.md#metastable-poles-and-capacity).
