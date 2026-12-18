# Scientific account

A classical Clifford transformation can make more of a known Hamiltonian's transitions visible to the independent tangents of a shallow quantum circuit at its reference state. This project studies the exact mathematical optimization problem and the boundaries of what can be computed efficiently.

## Main theorem chain

1. [Reference, phases and exact gradient reward](model.md) defines the fixed-angle, reference-preserving preconditioning problem. A Clifford acting on computational-basis signatures has an invertible binary action with phases. For real transition amplitudes, a real Clifford attains the phase-independent matching bound.
2. [Weighted lossless rounding](rounding.md) identifies the zero-sum triples of path signatures. Keeping edges whose endpoints are matched gives a packable linear forest. Recovering the omitted fields pays for every discarded incident edge under the coefficient condition. The result is an exact classical ordering characterization, not a restriction imposed on the Clifford search.
3. [Architecture-dependent complexity](complexity.md) transfers established path partition and traveling-salesman hardness to the gradient-reward problem. Singleton blocks and pairs are polynomial; every fixed block length of at least three can be NP-complete, even when the source graph is bipartite and subcubic. A full path also has an explicit approximation barrier.
4. [Constructive approximation](algorithm.md) solves a degree-two relaxation by integral flow, cuts each cycle, and returns an actual ordering. On the promised bipartite subcubic family the edge reward is at least three quarters of optimum and total reward at least 19/20.
5. [Fermionic realization](fermionic.md) builds independent double-excitation signatures, with a global Hartree–Fock determinant certified by a projector inequality. The same signature optimization works for general two-body integrals; actual molecular Coulomb representability is not established.

## Interpretation

The hard family is commuting, with an explicitly known product ground state and a constant-depth native ansatz. This separates the classical cost of choosing the initial-gradient preconditioner from evaluation of a proposed Clifford, quantum depth and the ground-state problem. It does not show that full variational optimization is hard on these easy-ground-state examples.

The constructive result gives an input-to-output algorithm for the alignment task: supply the bipartite graph and explicit Hamiltonian, compute a capacity-two flow, cut cycles, place paths and relabel the Pauli list. Numerical values in the verifier are finite corroboration, not proofs of the general claims. See the [related-work account](../references/RELATED_WORK.md), [verification](../verification/README.md), and [educational route](../learning/README.md).
