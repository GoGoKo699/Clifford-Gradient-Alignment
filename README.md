# Clifford Gradient Alignment

**When is it computationally efficient to choose a Clifford transformation that maximizes the initial energy gradient of a fixed variational circuit?**

The Hamiltonian is a known sum of Pauli strings, the reference is a computational-basis product state, and the angles of the shallow ansatz initially vanish. A reference-preserving Clifford conjugates the Hamiltonian before the variational optimization begins. Each trial Clifford is classically evaluable; choosing the best one is a different task.

For a simple graph $`G=(V,E)`$ on $`n`$ vertices of maximum degree at most three, a hard family is the commuting two-local Hamiltonian

```math
H_G=-2\sum_{i\in V}X_i-\sum_{\{i,j\}\in E}X_iX_j.
```

Its ground state is the known product state with every qubit in the $`+1`$ eigenspace of $`X`$. The preconditioning problem is nevertheless hard. The fixed ansatz contains single-qubit $`Y_i`$ rotations and two-qubit $`Y_iX_{i+1}`$ rotations on prescribed path edges, with independent angles. Its objective is the sum of squared initial energy derivatives, using rotations $`\exp(-i\theta Q/2)`$.

## Main results

For a full path, let $`L(G)`$ be the maximum number of edges of a spanning linear forest (a disjoint union of paths, including isolated vertices). The optimum over **all** reference-preserving Cliffords is

```math
R_{\mathrm{opt}}=4n+L(G).
```

Every such Clifford rounds to a qubit permutation without reducing its reward. The proof extends to weighted fields and edges when each squared field strength dominates the sum of incident squared edge strengths. For disjoint path blocks the exact remaining objective is linear-forest packing into those blocks.

| Fixed tangent architecture | Exact gradient-alignment task |
|---|---|
| Singleton blocks | All field reward, polynomial time |
| Two-site path blocks | Maximum matching, polynomial time |
| Three-site and larger fixed path blocks | NP-complete decision problem; no PTAS unless P = NP, even on bipartite subcubic graphs |
| One full path | NP-hard; no polynomial-time approximation scheme unless P = NP |

For a full path on a bipartite subcubic graph, a polynomial-time capacity-two matching followed by one deletion per cycle returns a permutation with

```math
R_{\mathrm{alg}}\ge\frac{19}{20}R_{\mathrm{opt}}.
```

This is a guarantee for the stated squared-gradient objective, including its field reward. It is not a guarantee for final variational energy or for convergence time.

The ansatz uses order $`n`$ gates with two-qubit depth bounded independently of $`n`$ on the prescribed path. The optimizing Clifford is applied to the supplied Hamiltonian list classically, not as an additional quantum circuit. A number-preserving general two-body fermionic realization has a true Hartree–Fock reference; it is not asserted to arise from physical Coulomb molecular integrals.

## Read the science

| Question | Account |
|---|---|
| What is the exact access model and phase-sensitive gradient reward? | [Model](science/model.md) |
| Why do permutations attain the unrestricted Clifford optimum? | [Rounding theorem](science/rounding.md) |
| Why is there a block-size complexity transition? | [Complexity and hardness](science/complexity.md) |
| What can be computed efficiently, with what approximation guarantee? | [Algorithm](science/algorithm.md) |
| Can the signatures be realized in a fermionic Hamiltonian? | [Fermionic realization](science/fermionic.md) |
| How do the results fit together? | [Scientific account](science/README.md) |
| What is inherited from earlier work? | [Related work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) |

## Learn the project

The educational anchor is **Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information*, 10th anniversary edition (2010)**. Follow the [educational bridge](learning/README.md) and the [30-milestone map](learning/MILESTONES.md). The [LLM reading guide](llms.txt) locates the authoritative model, proofs, and reproduction route.

## Reproduce the finite checks

From the repository root, run:

    python3 verification/verify_alignment.py

See the [verification instructions](verification/README.md) for exact expected outputs and scope. The finite computations test the binary signature reduction and small-instance optimization and illustrate the proofs; they are not a substitute for the asymptotic complexity reductions.

## Scope

The problem is classical preprocessing of a known Hamiltonian for a fixed ansatz at a fixed reference point. No black-box objective, state-loading oracle, or gradient measurement is assumed free. The guarantees do not characterize joint optimization over all ansatz designs, the cost of estimating gradients on a device, the full variational landscape, or chemical accuracy. The complexity results concern exact or approximate maximization of this particular initial-gradient reward.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
