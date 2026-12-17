# Milestone map

The 13 background milestones connect the atom–field model to the operational coding task. The 17 research milestones derive the channel, prove the capacity law, and track how the result depends on array geometry and storage time. Each milestone lists the understanding it builds and where to find the supporting argument.

## Background

### M01 · One excitation

**Question** Which quantum states can the memory accept?

Describe an unknown superposition across excited emitters with one total atomic excitation, including a state entangled with a reference. Identify the all-ground state as an additional output direction. This sets the input dimension and the meaning of atomic retrieval. [Model and channel](../science/channel.md)

### M02 · Vacuum input and atom–field partition

**Question** How can one excitation leave the atoms without disappearing from the full system?

Use M01 and excitation conservation to distinguish an atomic excitation with field vacuum from atomic ground with a field excitation. The two branches will give the receiver and the complementary channel their erasure flags. [Model and channel](../science/channel.md)

### M03 · Phases and delays

**Question** Why does equal optical phase leave a finite propagation effect?

Use M02 to distinguish the phase accumulated at the carrier frequency from the time required for the field to reach the next emitter. Identify the role of commensurate half wavelengths and the dimensionless product of isolated population decay rate and neighboring propagation time. [Delay dynamics](../science/channel.md)

### M04 · Paths and zero-sum states

**Question** How do adjacent differences span the dark space of the resonant coupling matrix?

Use the site amplitudes from M01 to form nearest-neighbor differences. Connect the zero-sum constraint to the path incidence matrix, its Laplacian, and the uniform zero mode. This prepares the basis in which the storage spectrum will be organized. [Path representation](../science/channel.md)

### M05 · Laplace propagator

**Question** What do poles of a delayed linear propagator tell us about a storage hold?

Use M03 to explain the factor $`e^{-s\tau}`$ for a delay, how decaying poles disappear at late time, and why the residue at a zero-frequency pole can give a persistent amplitude. [Delay dynamics](../science/channel.md)

### M06 · From amplitudes to powers

**Question** How does a survivor matrix determine measurement probabilities?

Use M01–M02 to turn a retained amplitude $`s_j`$ into transmissivity $`\lvert s_j\rvert^2`$. Explain how singular vectors specify the input and output mode bases for a general finite-time matrix. [Atomic output](../science/channel.md) · [Finite-time model](../science/finite-time.md)

### M07 · Channel and complement

**Question** What are the two reduced channels of one joint evolution?

Use M02 and M06 to write a mode’s isometry with one excitation shared between two outputs. Tracing out the field gives the atomic channel. Tracing out the atoms gives the complement with reversed transmissivities. [Atomic output](../science/channel.md) · [Notation bridge](watrous-bridge.md#translate-the-channel)

### M08 · Classical flags and coherent survival

**Question** What can a receiver learn without distinguishing successful input modes?

Use M07 to distinguish the ground-versus-excited output sectors. Explain why resolving only the ground-state flag preserves coherence within the excitation sector, whereas measuring the successful mode label can destroy that coherence. [Atomic output](../science/channel.md)

### M09 · Entropy and coherent information

**Question** What does the receiver gain relative to the environment?

Use M07–M08 to compute coherent information as the difference of receiver and field entropies. In the equal-transmissivity case, explain why the binary flag entropies cancel and the two conditional entropy terms carry different survival factors. [Watrous bridge](watrous-bridge.md#translate-the-channel)

### M10 · Unassisted quantum capacity

**Question** What can be recovered reliably when many independent uses are available?

Use M09 to relate an achievable coherent-information rate to the regularized capacity. Describe an array use, independent vacuum preparation, block coding, vanishing error, and how to count uses that produce the flag. [Reading route](watrous-bridge.md#reading-route)

### M11 · Simulation and the half-survival threshold

**Question** When can the field simulate everything the atoms receive?

Use M07 and M10 to describe coherent mode-dependent attenuation. Explain the direction of capacity data processing and how environment-to-receiver simulation implies zero unassisted capacity. [Reading route](watrous-bridge.md#reading-route) · [Capacity proof](../science/capacity.md)

### M12 · Degradability and diagonal inputs

**Question** When can a regularized problem reduce to one diagonal density matrix?

Reverse the simulation direction in M11 when the receiver’s modes are strong enough. Combine degradable-channel additivity and concavity with invariance under independent mode phases to explain why averaging can retain the optimum. [Reading route](watrous-bridge.md#reading-route) · [Capacity proof](../science/capacity.md)

### M13 · What the storage problem asks

**Question** Which physical and operational facts are needed to state the memory’s capacity?

Combine M01–M12 to trace a logical input through atomic preparation, free delayed evolution, restricted retrieval, and decoding across arrays. State the difference between taking the hold long at fixed array size and taking the blocklength large to define a rate. [Scientific account](../science/README.md)

## Research

### M14 · The delay matrix

**Question** Which linear equation governs the surviving atomic amplitudes?

Use M03 and M05 to read the factors $`e^{-s\tau\lvert i-j\rvert}`$ after gauging away commensurate carrier signs. Explain how the spatial path appears through all-pairs propagation times. [Delay dynamics](../science/channel.md)

### M15 · Excluding other persistent frequencies

**Question** Why does the commensurate array have a single frequency with persistent atomic amplitudes?

Use M05 and M14 to connect positivity of the Hermitian part of the delay kernel in the right half-plane to stability. On the imaginary axis, explain how the traveling-wave cancellation conditions rule out nonzero-frequency roots. [Delay dynamics](../science/channel.md)

### M16 · Residue as a path matrix

**Question** How does the dark-space residue retain the propagation time?

Use M04 and M15 to explain the prefix-sum identity for the distance matrix. Relate that identity to a positive correction to the dark-space normalization and hence to the atomic residue. [Path representation](../science/channel.md)

### M17 · A mode-resolved storage spectrum

**Question** What sets the survival of each path mode?

Use M06 and M16 to derive $`\eta_j=[\ell_j/(\ell_j+a)]^2`$. Explain the zero amplitude of the uniform mode, the unit dark-mode powers at zero delay, and the preference for modes near the upper edge at positive delay. [Atomic spectrum](../science/channel.md)

### M18 · Three emitters and two survival rates

**Question** How can a two-dimensional input have positive rate even though one mode survives less than half the time?

Use M09 and M17 to follow the exact atomic and field distributions for a rare input on the stronger of the two nonuniform modes. Explain why coherent information changes when mode populations change. [Worked example](watrous-bridge.md#three-emitters-at-unit-delay)

### M19 · Zero capacity and positive capacity

**Question** Which finite arrays can carry any quantum information?

Use M11, M17, and M18 to connect the half-survival criterion to the largest nonuniform path eigenvalue. Explain why an array with only one surviving direction has zero quantum capacity even when that direction survives well. [Capacity proof](../science/capacity.md)

### M20 · An achievable erasure code

**Question** How can the highest-survival modes carry an encoded block?

Use M08–M11 and M17 to choose a band, attenuate its modes to a common transmissivity, and compute the erasure coding rate. Track the dimensions, the deliberate attenuation, and every array use in the rate. [Capacity proof](../science/capacity.md)

### M21 · A degradable upper bound

**Question** How can a channel with weak and strong modes admit a single-letter converse?

Use M11–M12 to lift all weak powers up to $`1/2`$ in an auxiliary channel. Give the map from the auxiliary output to the real output and explain why the optimization bounds codes across arbitrarily many uses. [Capacity proof](../science/capacity.md)

### M22 · A weighted entropy on modes

**Question** How do mode-dependent survival powers change the entropy optimization?

Use M09 and M21 to evaluate the two flagged entropy expressions on diagonal inputs. Identify the weighted input entropy and the bounded terms involving the survival powers and their average. [Capacity proof](../science/capacity.md)

### M23 · Exact single-letter capacity at large size

**Question** When does lifting the weak powers cease to improve the optimum?

Use M20–M22 to compare the growing multiplier for normalization with the bounded marginal contribution from a zero-weight mode. Explain why the maximizing distribution eventually uses only modes where the lifted and actual channels agree. [Capacity proof](../science/capacity.md)

### M24 · Concentration and the optimal population

**Question** What distribution trades off mode count and survival?

Use M22–M23 to explain why optimal inputs must concentrate in transmissivity at the upper edge. Describe the multiplier equation for the weighted-entropy optimizer and why the bounded corrections vanish when the transmissivities concentrate. [Capacity proof](../science/capacity.md)

### M25 · Quadratic variation at the upper edge

**Question** Why does the top of the spectrum select a band of width $`N/\sqrt{\ln N}`$?

Use M17 and M24 to expand the transmissivity weight near its maximum. Relate the quadratic decrease to the normalization multiplier of order $`\ln N`$ and the resulting Gaussian mode profile. [Capacity proof](../science/capacity.md)

### M26 · The logarithmic correction

**Question** How does the width of the favored band determine the capacity law?

Use M20 and M24–M25 to connect the leading $`c(a)\log_2 N`$ term and the negative log-log correction to the number of useful modes. Identify how the endpoint Gaussian integral fixes the additive constant. [Capacity proof](../science/capacity.md) · [Verification](../verification/README.md)

### M27 · Varying the commensurate gaps

**Question** Which part of the proof persists when propagation times are unequal?

Use M03, M16, and M25 to trace how individual gaps weight the prefix-sum form. Describe which spectral data replace the uniform path eigenvalues and why the edge law must be reconsidered for different geometries. [Gap geometry](../science/geometry.md)

### M28 · A finite hold

**Question** How can a finite-time amplitude be turned into a finite-time rate statement?

Use M06–M07 and M20 to identify the relevant singular values at the readout time. Explain how a bound on the amplitude error constrains power transmissivities and the attainable rates on a chosen band. [Finite-time analysis](../science/finite-time.md)

### M29 · Carrier-phase mismatch and modal leakage

**Question** Why need a small mismatch at finite time and the infinite-time limit be studied separately?

Use M03, M06, M15, and M28 to rescale the delay characteristic equation at small mismatch. Distinguish the first-order rotation, removed by known atomic readout, from the second-order leakage. Explain why the survivor amplitude has a finite limit at $`u=s/\phi^2`$ for each fixed array, and why a fixed nonzero error cannot give an infinite-hold survivor. [Finite-time analysis](../science/finite-time.md) · [Metastable channel](../science/metastable-memory.md)

### M30 · Capacity and lifetime of a mode band

**Question** What determines how much quantum information this memory can actually return?

Combine M20–M29 to explain how endpoint leakage varies quadratically across the high-mode band. Derive the order $`N^{1-\beta/2}/\sqrt{\ln N}`$ useful band at scaled hold $`s_N=\sigma N^{1+\beta}`$. Use the erasure code and degradable bound to explain the recovered rate, and keep the fixed-size weak-mismatch limit before the large-array limit. Distinguish a single long-lived mode, atomic recovery, and positive quantum capacity; compare the commensurate and random-gap mechanisms. [Metastable capacity](../science/metastable-memory.md) · [Scientific account](../science/README.md) · [Verification](../verification/README.md)
