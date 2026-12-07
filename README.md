# Retarded Waveguide Memory

**How much quantum information can an emitter array recover when the receiver can access only the atoms?** In a bidirectional waveguide with finite propagation delay, a bound state can retain the excitation while leaving part of it in the field. Atomic loading and readout turn that photonic weight into mode-dependent erasure.

For $`N`$ equally spaced emitters at integer half-wavelength spacing, define $`a=\gamma\tau`$, where $`\gamma`$ is the isolated population decay rate and $`\tau`$ is the neighboring propagation time. At positive delay, the long-hold atomic survival probability of mode $`j`$ is

```math
\eta_j=\left(\frac{\ell_j}{\ell_j+a}\right)^2,\qquad
\ell_j=2-2\cos(j\pi/N),\qquad 0\le j\le N-1.
```

For fixed $`0<a<4(\sqrt2-1)`$, the unassisted quantum capacity per array use is

```math
Q_N=c(a)\left[\log_2 N-\tfrac12\log_2\ln N\right]+O(1),\qquad
c(a)=2\left(\frac{4}{4+a}\right)^2-1.
```

The [capacity proof](science/capacity.md) gives the sharp additive constant and the eventual single-letter formula. Capacity vanishes at and above $`a=4(\sqrt2-1)`$ for every array size. The zero-delay model gives $`\log_2(N-1)`$ qubits per use.

**[Read the science](science/README.md)** · **[Study the argument](learning/README.md)** · **[Reproduce the checks](verification/README.md)**

## Store and retrieve

1. **Load one excitation.** Encode an unknown logical state across independent arrays. In each array use, prepare one atomic excitation in a superposition of the highest-transmissivity path modes, with the waveguide initially empty.
2. **Hold.** Let the fixed atom–field interaction act freely. There is no control, field measurement or external quantum memory during the hold.
3. **Read the atoms.** Read the survivor modes and retain the all-ground output as an erasure flag. A receiver can equalize the selected modes down to the weakest one and decode with an ordinary erasure code across all uses. Choosing order $`N/\sqrt{\ln N}`$ modes attains both displayed scaling terms.

The proof first takes the long-hold limit at each fixed $`N`$ and then takes the large-array limit. It uses flat coupling and linearized dispersion, with one excitation per input and a fresh vacuum field per use. Rates count the erased uses and measure qubits per use. The [finite-time bounds](science/finite-time.md) give a sufficient hold and common phase tolerance that preserve both capacity terms. With known random short and long commensurate gaps, the [weighted path](science/geometry.md) instead gives a correction of order $`(\ln N)^{1/3}`$ with an explicit coefficient.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
