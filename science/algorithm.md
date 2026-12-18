# A polynomial-time gradient-alignment guarantee

The exact ordering problem can be computationally hard, but a classical preprocessing algorithm preserves a large fraction of the optimum on bipartite subcubic instances. It requires neither quantum gradient queries nor the execution of a Clifford circuit.

## Task and benchmark

Let $`G=(L\cup R,E)`$ be a simple bipartite graph on $`n`$ vertices with maximum degree at most three. Use the known Hamiltonian

```math
H_G=-2\sum_{i=1}^n X_i-\sum_{\{i,j\}\in E}X_iX_j
```

and the fixed reference and tangent circuit on a full path. The reward is the sum of the squared ordinary first derivatives of the energy at the reference parameter point. By the exact rounding theorem, its maximum over all reference-preserving Cliffords is

```math
\mathcal R_* = 4n+\ell_*,
```

where $`\ell_*`$ is the largest number of edges in a spanning linear forest of $`G`$ (isolated vertices are allowed). Thus a linear forest specifies a lower bound on the reward of a qubit ordering even when other graph edges happen to become adjacent too.

## Step 1 — integral capacity-two matching

Construct a directed network with source $`s`$, sink $`t`$, and a node for every vertex of the input graph.

- Add $`s\to u`$ of capacity 2 for each $`u\in L`$.
- Add $`u\to v`$ of capacity 1 for each edge $`\{u,v\}\in E`$ with $`u\in L`$, $`v\in R`$.
- Add $`v\to t`$ of capacity 2 for each $`v\in R`$.

Compute an integral maximum flow. Include an input edge exactly when its arc carries a unit of flow. The resulting spanning subgraph $`B`$ has degrees at most two and contains the largest possible number $`b_*`$ of edges among such subgraphs: a qualifying subgraph gives a feasible integral flow by routing one unit along each selected edge, and a feasible integral flow gives a qualifying subgraph by reversing this correspondence.

Every spanning linear forest has maximum degree at most two. In particular,

```math
b_*\geq\ell_*.
```

Maximum flow solves the relaxed problem; it does not solve the original linear-forest problem exactly because its selected edges may form cycles.

## Step 2 — cut the cycles

Each connected component of $`B`$ is a path, a cycle or an isolated vertex. A cycle has even length, and simplicity of the graph ensures that its length is at least four. Delete exactly one edge from each cycle, choosing any one in the unweighted case. The remaining spanning graph $`F`$ is a linear forest. No cycle loses more than one quarter of its edges.

Consequently, with $`f=|E(F)|`$,

```math
f\geq\frac34 b_*\geq\frac34\ell_*.
```

The construction needs no estimate of the unknown optimal linear forest.

## Step 3 — decode an actual Clifford

Traverse each path of $`F`$ from one endpoint to the other, giving a list of its vertices. Each isolated vertex is a singleton list. Concatenate all lists in any order. This produces a permutation of all $`n`$ vertices, so each selected forest edge is between consecutive sites on the ansatz path.

Implement that permutation by relabeling the qubits in the explicit Hamiltonian. The corresponding qubit-permutation unitary fixes the computational reference and is Clifford. It maps every heavy one-body term to a tangent generator's one-qubit flip signature and every selected two-body term to an adjacent flip signature. The summands of the reward are nonnegative, so any additional adjacency created at the join of two lists can only improve the decoded reward.

![A degree-two matching, cycle cutting and path ordering](../figures/flow-rounding.svg)

## Guarantee

The returned permutation has reward $`\mathcal R_{\rm alg}`$ satisfying

```math
\mathcal R_{\rm alg}\geq 4n+f
\geq 4n+\frac34\ell_*.
```

Since a linear forest has at most $`n-1`$ edges (for $`n\geq1`$), it follows that

```math
\begin{aligned}
\frac{\mathcal R_{\rm alg}}{\mathcal R_*}
&\geq 1-\frac{\ell_*}{4(4n+\ell_*)}\\
&\geq\frac{19}{20}.
\end{aligned}
```

Thus the algorithm obtains **at least 95% of the optimal total squared-gradient reward** in this model. The edge contribution alone is guaranteed at the 75% level, not at 95%. The difference is due to the fixed one-body contribution $`4n`$; the total-reward result must not be interpreted as a claim that almost all optimal graph edges survive.

The bound is uniform, not an assertion that this ratio is tight for the algorithm.

## Weighted extension

The combinatorial construction also applies when each edge contributes a nonnegative reward $`a_e=w_e^2`$ and each vertex has heavy coefficient $`K_i`$. Assume the pointwise domination condition of the rounding theorem,

```math
K_i^2\geq\sum_{e\ni i}a_e.
```

Let $`S=\sum_i K_i^2`$ and let $`A_*`$ be the maximum weight of a spanning linear forest. The exact total optimum is $`S+A_*`$.

In the flow network place cost $`-a_e`$ on the capacity-one edge arcs and cost zero on the other arcs. To allow any feasible matching size, add a direct zero-cost source-to-sink arc of capacity $`2|L|`$, then minimize cost subject to flow value $`2|L|`$. The bypass carries only the unused capacity and does not select a graph edge. This computes a maximum-weight capacity-two matching, not necessarily a maximum-cardinality matching; the distinction matters when the weights vary.

For every selected cycle, delete an edge of minimum weight. Its loss is at most a quarter of the cycle weight. The decoded ordering therefore attains at least $`S+3A_*/4`$. Summing the domination condition over vertices establishes $`S\geq 2\sum_{e\in E}a_e\geq 2A_*`$, giving, for positive optimal reward,

```math
\mathcal R_{\rm alg}\geq\frac{11}{12}(S+A_*).
```

This universal weighted result assumes the exact rounding theorem's coefficient condition; it need not apply when the condition fails. When $`K_i=2`$, $`|w_e|\leq1`$ and the graph remains subcubic, $`A_*\leq n-1`$ and the stronger 19/20 total-reward guarantee still holds. For polynomial bit-complexity in the weighted case, the nonnegative squared edge coefficients are supplied as explicitly encoded rationals; the classical optimization is a rational-cost min-cost flow.

## Charged resources and simpler baselines

The unweighted network has $`n+2`$ nodes and $`n+m`$ arcs, where $`m=|E|`$. An augmenting-path implementation starts from zero flow and performs at most $`n`$ augmentations because the maximum source-to-sink flow is at most $`2\min(|L|,|R|)\leq n`$. Each residual-network search costs $`O(n+m)`$, yielding the simple polynomial runtime $`O(n(n+m))`$ and storage $`O(n+m)`$. Cycle cutting and path decoding both take $`O(n+m)`$ time. On the promised subcubic graph, $`m\leq 3n/2`$, so these bounds are quadratic time and linear storage. If the bipartition is not supplied, a breadth-first search computes it or detects a violation of the bipartite promise.

The explicit Hamiltonian contains at most $`n+m`$ Pauli terms before and after relabeling. The algorithm returns a list of qubit labels, and no physical permutation gates are required in the model where the Hamiltonian is conjugated classically. Executing the permutation physically instead would require separate routing resources; those are not included in the result.

The fixed full-path ansatz has $`n`$ one-qubit Pauli rotations and $`n-1`$ nearest-neighbor two-qubit Pauli rotations. Schedule the bonds in two disjoint matchings, with the one-qubit rotations in another layer. The ansatz has constant depth. In a CNOT plus one-qubit gate set each two-qubit Pauli rotation can be decomposed into two CNOTs with local basis changes, so the circuit uses at most $`2(n-1)`$ such entangling gates and constant entangling depth. All gradient rewards refer to the common zero-parameter reference point; the choice of this fixed gate ordering does not change their first derivatives.

For comparison:

- **Unoptimized ordering.** Every permutation preserves the one-body terms, giving at least $`4n`$, hence at least 80% of the optimum total reward. It need not preserve any graph edge. A uniformly random ordering preserves $`2m/n`$ graph edges in expectation when $`n\geq2`$, because each edge has adjacency probability $`2/n`$.
- **Use only pair blocks.** A maximum matching is the exact block-packing procedure for the two-site architecture and also gives a linear forest on the full path. The capacity-two relaxation can retain longer paths.
- **Exact search.** Enumerating vertex orderings gives an exact benchmark for small instances. The approximation does not provide an optimality certificate except when an independently established upper bound is reached.
- **Optimized heuristic.** A heuristic may outperform the returned ordering on individual instances, or even find an optimum. The result supplies a worst-case guarantee against the exact optimum over the promised model, not pointwise superiority to another optimizer.

Reference-point Clifford gradient matching is an initialization objective. Larger gradient norms at that point do not in themselves imply a lower optimized energy, faster convergence, absence of barren plateaus elsewhere, improved sampling cost, or superior performance on electronic-structure workloads. No actual molecular Coulomb integrals, VQE optimization trajectories, or hardware noise model are used in this approximation proof.
