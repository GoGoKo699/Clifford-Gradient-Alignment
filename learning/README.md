# Learning route and educational bridge

Start with the [project overview](../README.md), then use the [30-milestone map](MILESTONES.md). The milestones first develop the prerequisites (12 targets), then follow the project's research narrative (18 targets). This route is not a substitute for the linked proofs.

## Educational anchor

Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information*, 10th Anniversary Edition, Cambridge University Press. [Publisher's book page](https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE) · [DOI](https://doi.org/10.1017/CBO9780511976667) · [publisher's detailed contents](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf). Print ISBN 9781107002173.

Read the relevant sections rather than the whole book:

| Sections (NC) | What they supply | What the project adds |
|---|---|---|
| §§2.1.3, 2.1.7–2.1.9 | Pauli matrices, tensor products, functions of operators and commutators | A binary signature plus phase for the reference-point gradient |
| §§4.2–4.3 | Single-qubit gates and controlled operations | A fixed dictionary of Pauli rotations and its nearest-neighbor block architecture |
| §§10.5.1–10.5.2 | Stabilizer formalism and conjugation by unitary gates | The subgroup preserving the reference, its linear relabelings and the no-loss rounding theorem |
| §10.4.1 | Binary linear codes | Independence and support addition used to constrain matched graph edges |
| §§3.2.1–3.2.3 | Resource analysis and computational complexity | The particular graph-packing reductions, approximation obstruction and polynomial algorithm |

The publisher's contents identify §4.2 as *Single qubit operations* (p. 174), §4.3 as *Controlled operations* (p. 177), §10.5.1 as *The stabilizer formalism* (p. 454), and §10.5.2 as *Unitary gates and the stabilizer formalism* (p. 459). The anchor explains circuit and Clifford foundations. The graph-specific packing, rounding and approximation theorems, general two-body fermionic realization and Hartree–Fock argument are supplied by the project's scientific pages and their cited research literature. These are not results attributed to the textbook.

## Translate the notation into the project

A known graph defines a commuting Pauli Hamiltonian on the qubits. Each vertex gives a heavy one-qubit X term, each edge a lighter two-qubit XX term. The variational circuit uses a fixed reference and a fixed generator list. A reference-preserving Clifford changes the representation of this explicit Hamiltonian; it cannot change the chosen reference or independently choose each tangent direction.

| Object | Role |
|---|---|
| $`\lvert 0^n\rangle`$ | Computational reference at zero parameters |
| $`X_i,Y_i,Z_i`$ | Pauli operators on qubit i |
| $`Q_t`$, $`\exp(-i\theta_tQ_t/2)`$ | A Pauli generator and half-angle rotation |
| Binary flip signature | Bit-string difference created by the action of a Pauli on a computational basis state |
| Reference-preserving Clifford | Pauli relabeling with constrained linear action on flip signatures, and possibly phases |
| Sum of squared derivatives | Local reference-point reward optimized in this project |

The energy derivative of a single Pauli rotation at the reference is

```math
g_t=\frac{i}{2}\langle 0^n|[Q_t,H_C]|0^n\rangle
=\mathrm{Re}\langle t|H_C|0^n\rangle.
```

The second equality uses the particular generator convention in the [model](../science/model.md). The reference matrix element vanishes between distinct computational bit strings. Hence matching signatures determines which transformed terms can contribute, while the phase of a matched term controls whether its coefficient is attained. The project derives this rule and turns it into an exact combinatorial optimization for the stipulated real transition amplitudes. This is not a bound on an entire optimization trajectory.

## A complete three-qubit example

Take the triangle graph with vertices 1, 2 and 3. For the ferromagnetic sign choice of the hard family, the vertex coefficients are −2 and the edge coefficients −1:

```math
H=-2(X_1+X_2+X_3)-(X_1X_2+X_2X_3+X_1X_3).
```

The computational reference is the all-zero state. The single-path template has five generators:

```math
Q_1=Y_1,\quad Q_2=Y_2,\quad Q_3=Y_3,\quad
Q_4=Y_1X_2,\quad Q_5=Y_2X_3.
```

Choose the identity Clifford. The three singleton gradients each equal −2, and the two pair gradients each equal −1. For instance, the single-site commutator $`[Y_1,-2X_1]=4iZ_1`$ produces derivative −2; the pair commutator $`[Y_1X_2,-X_1X_2]=2iZ_1`$ produces derivative −1. Terms of other signatures make no additional contribution. The sum of squared derivatives is

```math
R=3\cdot 2^2+2\cdot1^2=14.
```

The same answer follows directly from graph packing. The graph cannot have a linear forest containing all three edges, because that would form a cycle; its best forest uses two. The [rounding theorem](../science/rounding.md) shows why no reference-preserving Clifford exceeds 14.

This example uses three qubits, a known six-term Hamiltonian and five independent Pauli rotations: in the stated compilation, each of its two pair rotations requires two CNOTs. The identity Clifford needs no transformation; in the general task, preprocessing of the Pauli list is classical. The original Hamiltonian has a known unique product ground state $`\lvert +\rangle^{\otimes3}`$ of energy −9. The first-order objective is a separate problem from finding that ground state or understanding later variational training.

## Follow the research story

- [Model](../science/model.md): fixed ansatz, admissible Clifford and gradient objective.
- [Rounding theorem](../science/rounding.md): independence of transformed vertex signatures, zero-sum triangles, good-edge forest and no-loss permutation replacement.
- [Complexity consequences](../science/complexity.md): one-, two- and larger-site templates, and the single-path approximation obstruction.
- [Approximation algorithm](../science/algorithm.md): bipartite degree-two relaxation, cycle repair and the 19/20 reward guarantee under its stated conditions.
- [Fermionic realization](../science/fermionic.md): number-conserving double excitations and the certified Slater reference for a general two-body model.
- [Verification](../verification/README.md): reproducible finite checks and their precise relationship to the analytic claims.

Proceed through [M01–M30](MILESTONES.md) to integrate these scientific pages from the prerequisites to the whole contribution.
