# Delay dynamics and the atomic channel

## Access and physical model

The carrier consists of $`N\ge2`$ identical two-level emitters with resonant frequency $`\omega_0`$ at ordered positions along an infinite bidirectional line. The field starts in vacuum on every use. Prepare exactly one atomic excitation with arbitrary coherent amplitudes across the sites, possibly entangled with an external reference. Hold with fixed couplings in the rotating-wave, linear-dispersion, flat-coupling delay model. Read the atoms at the end and trace out the field. All-ground atomic output is a valid erasure flag. The reference is inaccessible to the storage operations.

Let $`d`$ be the uniform spacing, $`v`$ the group velocity, $`\tau=d/v`$ and $`k_0=\omega_0/v`$. Let $`\gamma`$ be the total isolated population linewidth into both travel directions. The carrier phase is $`k_0d=m\pi`$ for an integer $`m`$. Multiplying the amplitude on site $`j`$ by $`(-1)^{mj}`$ removes those signs. In this gauge the atomic amplitudes satisfy

```math
\dot u_i(t)=-\frac{\gamma}{2}
\sum_{j=1}^N u_j(t-\tau |i-j|)\,\Theta(t-\tau|i-j|).
```

The self term is present from the start, and the delayed terms use zero history before loading. In the ideal waveguide, integrating the two freely propagating field components produces a retarded kernel supported on their arrival times. The self term is the familiar amplitude decay $`\gamma/2`$. For unequal distances the times are $`|x_i-x_j|/v`$ and each term carries its carrier phase before the gauge transform. The delay model retains propagation time while holding the group velocity and coupling constant about the carrier.

## Long-time residue

The Laplace transform of the atomic propagator is the inverse of

```math
M(s)=sI+\frac{\gamma}{2}[e^{-s\tau |i-j|}]_{i,j=1}^N.
```

If $`\operatorname{Re}s>0`$, the Hermitian part of the exponential-distance matrix is positive semidefinite. It is the Schur product of the real exponential-distance covariance matrix with the cosine Gram matrix. Hence $`\operatorname{Re}M(s)`$ is positive definite.

At $`s=i\omega`$, the Hermitian part of the delay matrix is the Gram matrix of the sine and cosine vectors. A null vector of $`M(i\omega)`$ must make both traveling-wave sums vanish. Take its leftmost nonzero coordinate. From that row to the right, every term of the exponential matrix has the same direction of phase and the sum is zero by one of the traveling-wave identities. The equation on this row then requires $`i\omega`$ times the nonzero coordinate to vanish. This excludes every nonzero imaginary pole.

At zero, write $`P`$ for the projector on $`\mathbf 1^\perp`$ and $`B`$ for the matrix with columns $`e_j-e_{j+1}`$. If $`u=Bw`$, then $`w_j=\sum_{i\le j}u_i`$. The zero-sum identity

```math
-\tfrac12 u^\dagger[|i-j|]u
=\sum_{j=1}^{N-1}|w_j|^2
```

follows by writing each distance as a sum of cuts and evaluating each cut using $`\sum_i u_i=0`$. The form $`u^\dagger M'(0)u`$ on the dark subspace is therefore $`w^\dagger(B^\top B+aI)w`$, with $`a=\gamma\tau`$. It is positive definite. Eliminating the bright block of $`M(s)`$ gives $`sPM'(0)P+O(s^2)`$ on the dark subspace. The zero pole is simple as an inverse-matrix pole, with residue

```math
A=B(B^\top B+aI)^{-1}B^\top .
```

For fixed $`N`$, any characteristic root in a fixed right strip has bounded imaginary part because the right-hand side of the delay characteristic equation is bounded there. Analyticity then permits a contour shift to a line strictly left of zero with no other poles crossed. Subtracting an auxiliary multiple of $`I/(s+b)`$, with $`b>0`$ outside the contour, makes the integrand decay as $`1/|s|^2`$ at large imaginary frequency. This yields convergence of the atomic propagator to $`A`$. The [finite-time proof](finite-time.md) supplies a quantitative version.

## Channel and modes

Let $`U(t)`$ be the atomic propagator and $`|g\rangle`$ the all-ground state. Single-excitation conservation gives the channel at time $`t`$

```math
\mathcal N_t(\rho)=U(t)\rho U(t)^\dagger+
|g\rangle\!\langle g|\,\operatorname{tr}[(I-U(t)^\dagger U(t))\rho].
```

The survivor amplitude carries the field vacuum. The ground-state component carries a field excitation and therefore has no coherence with the atomic survivor after tracing out the field. Singular-value bases of $`U(t)`$ give a generalized erasure channel with one orthogonal flag and mode-dependent powers. Its complement has the reciprocal mode powers $`1-\eta_j`$. At long hold $`U(t)\to A`$, and $`A`$ is the path Laplacian filtered by the resolvent $`L(L+aI)^{-1}`$ with $`L=BB^\top`$. The path cosine basis diagonalizes both matrices. The eigenvalues of $`L`$ are $`\ell_j=2-2\cos(j\pi/N)`$ for $`0\le j<N`$, so the powers are

```math
\eta_j=\left(\frac{\ell_j}{\ell_j+a}\right)^2 .
```

For two emitters the nonzero amplitude is $`1/(1+a/2)`$ and the power is its square. For three emitters at $`a=1`$ the three powers are $`0,\tfrac14,\tfrac9{16}`$. Although the largest exceeds one half, the consequence for capacity uses the full available input space. See the [finite positivity argument](capacity.md).

The atomic form $`A`$ can also be read as the atomic block of the dressed bound-space projector. Loading and reading each project onto the atomic component. Its eigenvalues are amplitudes and must be squared to obtain the channel powers.
