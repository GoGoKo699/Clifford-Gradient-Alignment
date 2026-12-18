# The architecture-dependent complexity boundary

For disjoint paths of fixed order, the cost of exact gradient engineering changes sharply between two-site and three-site blocks. The hard instances require neither deep circuits nor a difficult ground-state problem.

## Common reduction

Let $`G=(V,E)`$ be a simple source graph on $`n`$ vertices. Its $`n`$-qubit Hamiltonian is

```math
H=\sum_{i\in V}h_i X_i+\sum_{\{i,j\}\in E}w_{ij}X_iX_j,
\qquad h_i^2\ge\sum_{j:\{i,j\}\in E} w_{ij}^2.
```

Let $`B`$ be the target graph of the fixed ansatz, a disjoint union of paths on a total of $`n`$ qubits. Following the [model](model.md), its parameter generators are single-site $`Y_a`$ rotations and one oriented $`Y_aX_b`$ rotation for each path edge $`\{a,b\}`$. Write $`R^*`$ for the maximum sum of squared zero-parameter energy derivatives over all reference-preserving Cliffords. The [field-dominance rounding theorem](rounding.md) gives

```math
R^*=\sum_i h_i^2+
\max_{\pi:V\to V(B)\text{ bijective}}
\sum_{\{i,j\}\in E}
 w_{ij}^2\,\mathbf{1}_{\{\pi(i),\pi(j)\}\in E(B)}.
```

With the notation of the rounding theorem, the squared weights are $`a_i=h_i^2`$ and $`b_{ij}=w_{ij}^2`$. Moreover, rounding any candidate Clifford to a qubit permutation cannot lower its reward. The comparison therefore covers arbitrary Cliffords fixing the reference, rather than restricting the optimization to permutations by assumption.

### Complexity convention

The input consists of the graph and rational Hamiltonian coefficients, given explicitly, and a rational threshold. The circuit family, including the positions and number of parameters, is prescribed. The decision task asks whether $`R^*`$ is at least the threshold. This is in NP: a binary invertible map can be given using $`n^2`$ bits, tested by Gaussian elimination, and its weighted column matches evaluated exactly with polynomial-size rational arithmetic. A CNOT-only Clifford realizes this value by classical conjugation of the listed Hamiltonian terms. Thus neither computing a gradient nor verifying a proposed solution requires a quantum oracle.

## One and two sites: exact polynomial algorithms

If each target block is a single site, there are no target edges. The identity permutation achieves all the field contributions and the rounding theorem proves its optimality.

If each target block is an adjacent pair, the target edges are disjoint. Under any qubit permutation, the matched source edges form a matching. Conversely, one can map the endpoints of any matching into distinct target pairs, then fill unused qubit positions arbitrarily. Nonnegative squared weights ensure this never reduces the weight of the selected edges. Hence, when $`n`$ is even,

```math
R^*=\sum_i h_i^2+\max_{L\subseteq E\text{ matching}}
\sum_{\{i,j\}\in L} w_{ij}^2 .
```

A maximum-weight matching and the associated permutation are computable in polynomial time. Each path edge in the ansatz requires only two CNOTs and a single-qubit rotation to implement the associated Pauli rotation; the permutation is applied to the Hamiltonian description classically, not charged as additional circuit gates. This is an exact classical algorithm for the preconditioning task, not a claim about the eventual variational energy.

## Three or more sites: exact NP-completeness

**Theorem.** For each fixed integer $`q\ge 3`$, deciding whether the gradient reward reaches its full signature-coverage value is NP-complete, even with:

- a target ansatz consisting entirely of disconnected $`q`$-site path blocks of identical form;
- a bipartite source graph of maximum degree three;
- one- and two-qubit interactions of fixed magnitude, with commuting Hamiltonian and a known product ground state.

**Proof.** Use $`n=qm`$ vertices of a subcubic bipartite graph $`G`$ supplied as an instance of the $`P_q`$-partition problem: can its vertices be partitioned into $`m`$ vertex-disjoint paths on exactly $`q`$ vertices? Extra graph edges inside each selected vertex set are allowed. Monnot and Toulouse prove NP-completeness for exactly this graph class and each fixed $`q\ge3`$ [MT, Theorem 3.1](../references/RELATED_WORK.md).

Choose the ferromagnetic signs

```math
H_G=-2\sum_{i\in V} X_i-\sum_{\{i,j\}\in E} X_iX_j .
```

The squared-field weight is four while the sum of squared incident edge weights is at most three, so the rounding theorem applies. All terms commute, and $`|+\rangle^{\otimes n}`$ minimizes each term separately: the ground energy is the explicitly known value $`-2n-|E|`$. The reference used for engineering is still $`|0\rangle^{\otimes n}`$; it need not be a molecular Hartree–Fock optimum.

Set $`B`$ to $`m`$ disjoint copies of $`P_q`$. The field contribution is $`4n`$, and the number of target edges is $`(q-1)m`$. Thus the threshold is

```math
T_q=4n+(q-1)m=5n-m .
```

By rounding, a Clifford reaches this threshold if and only if a permutation matches every target edge to a source graph edge. Reading off the vertices assigned to each block then produces the desired $`P_q`$-partition. Conversely, such a partition supplies a permutation attaining the threshold. This is a polynomial reduction. Together with membership in NP it proves the theorem.

For $`q=3`$, the result also holds on planar bipartite subcubic source graphs [MT, Theorem 3.3](../references/RELATED_WORK.md). Duginov, Malyshev and Mokeev establish the planar subcubic bipartite partition hardness for every fixed $`q\ge3`$ [DMM, §2](../references/RELATED_WORK.md), so the same planar restriction is available for the whole family.

## Fixed blocks: no approximation scheme for three or more sites

The change at three sites survives approximation. For each fixed $`q\ge3`$, [MT, Theorem 3.4](../references/RELATED_WORK.md) supplies a constant $`\varepsilon_q>0`$ such that it is NP-hard to distinguish a bipartite subcubic graph on $`qm`$ vertices with a perfect $`P_q`$-packing from one in which any such packing has at most $`(1-\varepsilon_q)m`$ paths.

Use the same Hamiltonian and template as above. In any rounded permutation of a NO instance, at most $`(1-\varepsilon_q)m`$ target blocks can have all $`q-1`$ edges matched: these fully matched blocks themselves give disjoint $`P_q`$ paths in the source graph. Every other block loses at least one unit of reward. Consequently

```math
\begin{aligned}
R_{\mathrm{YES}}^*&= (5q-1)m,\\
R_{\mathrm{NO}}^*&\le (5q-1-\varepsilon_q)m.
\end{aligned}
```

An algorithm returning a feasible Clifford of reward at least $`(1-\delta)R^*`$, for any fixed $`0\lt\delta\lt\varepsilon_q/(5q-1)`$, would distinguish the promise cases by comparing its evaluated reward against the NO bound. No polynomial-time approximation scheme exists for this family unless P = NP. The argument does not specify a numerical value for $`\varepsilon_q`$, or claim planar hardness for this approximation gap.

## A single path: explicit approximation barrier

When the target is one path on $`n`$ vertices, the rounding identity becomes a maximum-adjacency ordering problem.

Take the same ferromagnetic Hamiltonian $`H_G`$ with $`G`$ any simple cubic graph, and let $`L_*`$ be the largest number of consecutive pairs in an ordering of all vertices which belong to $`E`$. The exact optimum is

```math
R^*=4n+L_*,
\qquad 0\le L_*\le n-1.
```

A reward optimal at $`5n-1`$ is equivalent to a Hamiltonian path in the source graph.

For an explicit approximation limit, complete the source graph to a graph with edge costs one for original edges and two for nonedges. This is a metric (1,2)-TSP instance. Let $`C_*`$ denote its optimal tour cost. Removing one edge of an optimal tour gives an ordering, so

```math
L_*\ge 2n-C_*-1.
```

Suppose a polynomial-time algorithm returns a Clifford of true reward at least $`(1-\delta)R^*`$. Round it to an ordering with $`L`$ matched adjacencies. Then

```math
L\ge L_* -\delta(4n+L_*)\ge L_*-5\delta n.
```

Closing that ordering into a tour, even with a nonedge closure, costs no more than $`2n-L`$. Since $`C_*\ge n`$, this implies

```math
\frac{C_{\mathrm{out}}}{C_*}
\le 1+\frac{1}{n}+5\delta.
```

Karpinski and Schmied prove that approximating (1,2)-TSP on cubic unit-edge graphs within any factor below $`1141/1140`$ is NP-hard [KS, Theorem 5.2](../references/RELATED_WORK.md). Choose $`\delta=1/20000`$. For $`n\ge2000`$, the upper bound on the tour cost ratio is $`1.00075\lt1141/1140`$. For smaller graphs, exact brute force costs bounded time independent of the asymptotic input size. This would give a forbidden approximation for cubic (1,2)-TSP.

Thus, unless P = NP, even a polynomial-time $`(1-1/20000)`$-approximation of this gradient-engineering reward on a single path is impossible in the worst case. This is a conservative constant transferred from the known graph problem, not a claimed optimal approximation threshold.

## What the boundary does and does not establish

Both the tractable and hard sides use the same classical stabilizer machinery and constant-depth circuit template. A path has maximum degree two; its edges can be colored with two colors, so the entangling rotations and their compiling CNOTs can run in parallel on each color. In particular, growing quantum depth and difficult ground-state preparation are not needed to create the classical preconditioning bottleneck.

The theorem concerns the particular sum-of-squares first-derivative objective at a fixed reference and fixed ansatz. It does not show that reaching a good final VQE energy is hard for these ferromagnetic examples; the exact ground state is already known. It does not establish a barrier when the ansatz itself can be freely redesigned, or when one selects a different initialization objective. The [related-work comparison](../references/RELATED_WORK.md) records the distinctions.
