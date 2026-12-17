# From quantum channel capacity to waveguide storage

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018), Chapter 8. The author’s standard-layout manuscript preserves the indicated page numbers. [Chapter 8 PDF](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf) · [Publisher record](https://doi.org/10.1017/9781316848142.009)

## Reading route

- §8.2.1, starting at p. 512, defines unassisted quantum capacity and relates it to entanglement generation. The mathematical task here is the same, with storage and retrieval taking the place of spatial transmission. [Definition 8.42](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf#page=50)
- §8.2.2 states the regularized coherent-information formula. A single input with positive coherent information supplies an achievable rate, while an upper bound must control arbitrary block inputs. [Theorem 8.55, p. 537](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf#page=74)
- §8.3.2 proves zero capacity when the environment can simulate the receiver and gives the 50% erasure example. Exercise 8.3 gives the complementary facts that degradable channels have concave and additive coherent information. [Proposition 8.62, p. 547](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf#page=84) · [Exercise 8.3, p. 556](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf#page=93)

## Translate the channel

| In Watrous | In the waveguide memory |
| --- | --- |
| Input space and input state | The atomic one-excitation sector and any density matrix supported on it. |
| Channel and complement | The same atom–field evolution followed by access to the atoms or access to the field, respectively. |
| Channel use | Load one atomic excitation, hold with the field initially in vacuum, then retrieve from the atoms. Repeated uses are independent. |
| Orthogonal erasure flag | When the excitation is entirely in the field, the atoms occupy the all-ground state. Field vacuum records the other branch in the complementary channel. |
| Coherent information | Receiver entropy minus complementary entropy for a fixed input. The receiver survival powers are mode dependent. |
| Capacity | Recoverable qubits per use at vanishing error with coding across uses. The number of emitters and hold time are physical parameters of a use. |

The textbook starts with a channel. Here the channel itself must be derived. The delayed waveguide dynamics determine an atomic amplitude matrix. A survivor mode of amplitude $`s_j`$ has power transmissivity $`\eta_j=\lvert s_j\rvert^2`$. The mode’s excitation goes to the atoms with that probability and to the field with probability $`1-\eta_j`$. When it goes to the field, the atomic output is still part of the channel and the use still counts. The [delay equation and atomic channel](../science/channel.md) establish this model.

If all selected modes have the same transmissivity $`\eta`$, a maximally mixed input on $`m`$ modes produces two classical block weights in each output, $`\eta`$ and $`1-\eta`$. The binary entropy of those weights cancels between the two outputs. Conditioned on the excitation, the receiver entropy contributes $`\eta\log_2 m`$ and the field entropy contributes $`(1-\eta)\log_2 m`$. Their difference is $`(2\eta-1)\log_2 m`$. This gives the ordinary erasure coding rate when $`\eta>1/2`$. In the actual array the mode probabilities have different transmissivities, so the conditional survivor and field distributions are both biased.

## Three emitters at unit delay

Take $`N=3`$ and $`a=\gamma\tau=1`$ in the ideal commensurate model. The two nonuniform path modes have Laplacian eigenvalues 1 and 3. Their atomic amplitude factors are $`1/2`$ and $`3/4`$, so the survival powers are $`1/4`$ and $`9/16`$. The uniform mode has zero long-time atomic amplitude.

Use a diagonal input on the two nonuniform modes, with weight $`1/1024`$ on the better mode. The table gives the exact probabilities of the two diagonal outputs.

| Output | Weaker mode | Better mode | Flag |
| --- | ---: | ---: | ---: |
| Atoms | $`4092/16384`$ | $`9/16384`$ | $`12283/16384`$ |
| Field | $`12276/16384`$ | $`7/16384`$ | $`4101/16384`$ |

The difference between the two entropies is about $`0.00042245`$ bits, so the capacity is positive. The coefficient of the rare-mode term in coherent information is positive because the better power transmissivity is above $`1/2`$. An equal mixture yields negative coherent information here. The small positive rate uses an unequal distribution of information across the two modes and coding over independent uses.

## From the example to the capacity law

The [capacity proof](../science/capacity.md) extends this calculation to large arrays. For the lower bound, choose many modes near the largest transmissivity, attenuate them coherently to a common power at readout, and code across uses. For the upper bound, lift every transmissivity below $`1/2`$ to $`1/2`$. Receiver attenuation can simulate the original channel from this auxiliary degradable channel. Concavity and phase covariance then reduce the bound to an optimization over mode populations.

The best mode alone has a one-dimensional input space. The size of the neighborhood of nearly optimal modes supplies the growing dimension needed for a useful rate. The uniform-array band edge is quadratic, and the optimal input draws weight from about $`N/\sqrt{\ln N}`$ modes. Taking the logarithm of that width produces the $`-\tfrac12\log_2\ln N`$ term in the rate, multiplied by the limiting survival coefficient.

The late-time theorem takes the hold to infinity at fixed array size, then studies the capacity for large arrays. [Finite-time analysis](../science/finite-time.md) addresses how closely an actual hold can approximate the limiting channel. [Gap geometry](../science/geometry.md) gives the weighted operator that replaces the uniform path when the commensurate gaps vary.

## A metastable hold is a different channel

At weak but known common mismatch, a readout unitary on the atoms removes the first-order modal phase. The limiting survival powers at scaled hold $`s=\phi^2 t/\tau`$ become $`\eta_j e^{-2\kappa_j s}`$. The same flagged entropy reduction applies to those powers. The upper-bound channel again raises weak powers to one half, so all block codes remain covered even when some modes survive better than others.

At $`s_N=\sigma N^{1+\beta}`$, $`0\le\beta\lt2`$, the quadratic top-mode leakage narrows the usable band to order $`N^{1-\beta/2}/\sqrt{\ln N}`$. This changes the leading capacity coefficient as well as the additive constant. The [metastable theorem](../science/metastable-memory.md) first controls convergence of the channel at fixed array size using finite-dimensional diamond-norm capacity continuity, then evaluates the large-array rate. It does not exchange those limits.

Continue with the [milestone map](milestones.md) or the [reproduction guide](../verification/README.md).
