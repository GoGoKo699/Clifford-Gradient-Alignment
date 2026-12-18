# Related work and attribution

The present problem is **fixed-reference, fixed-ansatz Clifford Hamiltonian engineering**: precondition the Hamiltonian by a Clifford fixing the reference, maximizing the sum of squared first energy derivatives at that reference. The circuit family and its parameter generators do not change during optimization.

## CHEM and related quantum preconditioning

**[CHEM]** J. Sun, L. Cheng, and W. Li, *Towards chemical accuracy with shallow quantum circuits: A Clifford-based Hamiltonian engineering approach*, [J. Chem. Theory Comput. (2024), DOI 10.1021/acs.jctc.3c00886](https://doi.org/10.1021/acs.jctc.3c00886), [arXiv:2306.12053v3](https://arxiv.org/pdf/2306.12053).

This is the immediate antecedent. Section II.2, equations (7), (10), (11), (14), constructs the family of reference-preserving Hamiltonian transformations, defines the gradient reward with a redundancy correction, and gives its Pauli evaluation. Section II.3, particularly equations (17)–(19), formulates the binary weighted-signature matching task and gives a greedy algorithm based on selecting independent columns. These ingredients, including the classical processing of the Hamiltonian under Clifford conjugation, are inherited here. Their optimizations also vary local Clifford choices and the ordering used for basis selection.

Our question concerns the **global optimum for the fixed set of tangent signatures**, not the runtime of their actual heuristic. In our family the tangent states have distinct nonzero computational-basis signatures, so their redundancy flags are all one. The exact reduction does not assume that an arbitrary reference-preserving Clifford maps every pure-X Pauli into a pure-X Pauli: a single-qubit phase Clifford fixing the reference is a counterexample to that assumption. Rather, it induces an invertible linear action on bit-flip signatures, and any resulting phases can only suppress individual matched derivative contributions. A CNOT-only transformation realizes all the matches without suppression. The new result is the weighted rounding identity for path-block tangents and field-dominated source Hamiltonians, which identifies a polynomial matching regime and a sharply adjacent NP-hard regime, as well as approximation barriers.

The synthetic commuting Pauli examples are an explicit special class within the algebraic gradient-engineering task; the separate [fermionic realization](../science/fermionic.md) does establish the result for general two-body integrals with an exact Hartree–Fock reference, but not for Coulomb-realizable molecular Hamiltonians. Nor does it imply that maximizing the initial gradient is necessary for reaching a useful final energy.

**[CC]** M. H. Cheng, K. E. Khosla, C. N. Self, M. Lin, B. X. Li, A. C. Medina, and M. S. Kim, *Clifford circuit initialization for variational quantum algorithms*, [Phys. Rev. A 111, 062413 (2025)](https://doi.org/10.1103/PhysRevA.111.062413), [arXiv:2207.01539](https://arxiv.org/abs/2207.01539).

Clifford parameter points can be evaluated classically and explored by simulated annealing to locate a candidate low-energy starting state. The paper analyzes the limitations of that initialization strategy. The variables and objective differ here: the reference state is fixed, the Hamiltonian is conjugated, and the first-gradient reward is globally optimized. The complexity result in this repository therefore does not merely restate a limitation of searching over initial energies.

**[CAFQA]** G. S. Ravi et al., *CAFQA: A Classical Simulation Bootstrap for Variational Quantum Algorithms*, ASPLOS (2023), [arXiv:2202.12924](https://arxiv.org/abs/2202.12924).

CAFQA uses classical search over Clifford parameters, optimizing the initial energy for a subsequent variational calculation. The method motivates attention to the classical optimization cost as well as simulation cost. Like [CC], it changes the prepared initial state rather than fixing the state and engineering the gradient reward.

**[BR]** B. Bhattacharyya and G. S. Ravi, *Optimal Clifford Initial States for Ising Hamiltonians*, IEEE ICRC (2023), [arXiv:2312.01036v2](https://arxiv.org/abs/2312.01036v2).

The authors connect optimal CAFQA initial-energy optimization for their transverse-field Ising class to submodular minimization, giving a polynomial-time solution. Their tractability result concerns the best initial Clifford state and its energy, not a reference-preserving Hamiltonian transformation maximizing the collection of first derivatives of a fixed circuit. The polynomial regime in the present work instead comes from a graph-matching characterization of two-site tangent blocks.

**[QC]** K. Mitarai, Y. Suzuki, W. Mizukami, Y. O. Nakagawa, and K. Fujii, *Quadratic Clifford expansion for efficient benchmarking and initialization of variational quantum algorithms*, [Phys. Rev. Research 4, 033012 (2022)](https://doi.org/10.1103/PhysRevResearch.4.033012), [arXiv:2011.09927](https://arxiv.org/abs/2011.09927).

Their method evaluates the local Taylor expansion of the variational energy around a Clifford circuit, enabling classical benchmarking and approximate initialization. This supports the principle that derivatives at a Clifford point can be obtained efficiently. The present question instead asks which Hamiltonian conjugation maximizes the first-derivative reward. Efficient local evaluation of a proposed point and globally optimal classical preprocessing are different computational tasks.

## Complexity of variational optimization

**[BK]** L. Bittel and M. Kliesch, *Training variational quantum algorithms is NP-hard*, [Phys. Rev. Lett. 127, 120502 (2021)](https://doi.org/10.1103/PhysRevLett.127.120502), [arXiv:2101.07267v2](https://arxiv.org/abs/2101.07267v2).

Their NP-hardness and approximation results address the continuous variational training task, even when the underlying quantum system is classically tractable. This prior work is important: efficient circuit evaluation has already been distinguished from efficient continuous training. The operational distinction in our result is that the computational obstacle occurs **before** continuous optimization begins. It concerns a discrete Clifford preconditioning objective at a fixed reference, on a fixed shallow circuit, with an exact combinatorial reduction identifying both a tractable and an intractable architectural class.

## Graph-theoretic ingredients

**[MT]** J. Monnot and S. Toulouse, *The path partition problem and related problems in bipartite graphs*, [Operations Research Letters 35, 677–684 (2007)](https://doi.org/10.1016/j.orl.2006.12.004).

Theorem 3.1 establishes NP-completeness of partition into fixed-order paths on bipartite graphs of maximum degree three for each order at least three. Theorem 3.3 gives the planar restriction for order three. Theorem 3.4 establishes a constant packing gap between the existence of a perfect packing and instances with a constant fraction of paths missing, for each fixed order at least three. These are established graph-theoretic results, not new complexity reductions internal to this project. The gradient-engineering reduction transfers them because matching every target path edge is equivalent to packing a path through each block, and each non-full block misses at least one unit of squared derivative reward.

**[DMM]** O. Duginov, D. Malyshev, and D. Mokeev, *Partitioning vertices of graphs into paths of the same length*, [Discrete Applied Mathematics 373, 179–195 (2025)](https://doi.org/10.1016/j.dam.2025.04.054).

Section 2 expands fixed-order path-partition NP-completeness to planar bipartite graphs of maximum degree three with additional girth and forbidden-subgraph restrictions. In particular, planar subcubic bipartite source graphs suffice for the exact hardness theorem at every fixed block order at least three. This does not by itself imply the corresponding planar approximation gap.

**[KS]** M. Karpinski and R. Schmied, *Approximation hardness of graphic TSP on cubic graphs*, [RAIRO—Operations Research 49, 651–668 (2015)](https://www.numdam.org/item/RO_2015__49_4_651_0/), [arXiv:1304.6800](https://arxiv.org/abs/1304.6800).

Theorem 5.2 of the published paper proves the cubic unit-edge-graph (1,2)-TSP approximation lower bound of 1141/1140. We transfer that bound to the single-path gradient objective through the rounding theorem, path closure, and explicit additive-to-multiplicative error accounting. The original approximation hardness constant is due to Karpinski and Schmied; the conservative gradient approximation constant is a consequence of the conversion described in [complexity.md](../science/complexity.md).

## Scope of the comparison

The novelty claim is a new theorem about the structure and complexity of the CHEM-style gradient-engineering subproblem. Neither binary signature matching, classical Clifford simulation, maximum-weight matching, nor graph partition/TSP hardness is claimed as new in itself. Particular initializations may still be found effectively in practice, and the proposed tractable subclass does not establish a general speedup for molecular simulations. The analysis is worst-case over the stated explicit Pauli Hamiltonians. The cited comparisons support this distinction rather than an exhaustive priority claim.
