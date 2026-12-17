# Scientific account

A passive array can preserve a single excitation in dressed atom–field bound states. An atomic memory must load and read those states using the atomic subsystem only. The resulting channel depends on how much of each bound state is accessible through those two endpoint projections.

| Question | Read |
| --- | --- |
| How does propagation delay produce the atomic survival spectrum? | [Delay model and atomic channel](channel.md) |
| What rate can an optimal block code attain? | [Capacity, threshold and band-edge law](capacity.md) |
| How accurately must a finite hold approximate the ideal channel? | [Finite hold and phase mismatch](finite-time.md) |
| What quantum rate survives a long hold at a known common mismatch? | [Metastable channel and capacity–lifetime law](metastable-memory.md) |
| How does the result change with the distances between emitters? | [Weighted gap geometry](geometry.md) |
| Which parts are inherited and where can the finite examples be reproduced? | [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md) |

The converse allows joint coding over arbitrarily many independent uses. The array is the entire storage carrier during each hold. The input is restricted to its one-excitation subspace, and the receiver can use its orthogonal ground-state output. The model has a fresh vacuum field for each use, with fixed couplings and no extra field port. The capacity unit is qubits per use. The exact commensurate and metastable channels have different limiting orders. The latter fixes the array and scaled hold while taking the weak known mismatch to zero, then grows the array; the hold-time and large-$`N`$ limits have distinct roles.
