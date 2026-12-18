# The lossless rounding theorem

The gradient objective of the [model](model.md) is an optimization over all
invertible binary signature transformations, not merely permutations.
Here a graph describes the source transition signatures, and paths describe
the target tangent signatures. Under a transparent condition on the squared
weights, a transformation using only designated singleton target
signatures is sufficient. The remaining optimization is exactly a weighted
linear-forest problem.

## Weighted statement, including path blocks

A spanning linear forest of a simple graph $`G=(V,E)`$ is a set of
edges whose components are paths, including isolated vertices. A graph
has $`n=|V|`$ vertices. Its heavy signatures
$`v_i\in\mathbb F_2^N`$, one per vertex, are linearly independent.
For each edge $`ij`$, the light signature is $`v_i+v_j`$.
The corresponding real transition amplitudes have squared weights
$`a_i\ge 0`$ and $`b_{ij}\ge 0`$, respectively, with no
other nonzero off-diagonal amplitudes.

Fix disjoint target path blocks of lengths $`L_1,\ldots,L_q`$,
where $`n\le \sum_j L_j\le N`$. Each contributes all its singleton
and adjacent-pair signatures to $`S`$. The weight condition is

```math
a_i\ge\sum_{j:\,ij\in E}b_{ij}\quad\text{for each vertex }i.
```

Let $`\mathcal F_{\boldsymbol L}`$ be the set of spanning linear
forests of $`G`$ whose components can be assigned whole to target
blocks, such that the total number of vertices assigned to each block
does not exceed its length. This includes isolated vertices, and is a
vertex-capacity constraint, not an edge-count constraint.

**Theorem.** The optimal Clifford gradient reward is

```math
\boxed{R^*=\sum_{i\in V}a_i+
\max_{F\in\mathcal F_{\boldsymbol L}}\;
\sum_{ij\in F}b_{ij}.}
```

Furthermore any admissible Clifford can be rounded in polynomial time to
a real Clifford that maps every heavy signature to a distinct target
singleton, without decreasing its reward. For already specified
standard unit input signatures $`v_i=e_i`$ and any target path-block layout
with $`\sum_j L_j=n=N`$, the rounded Clifford is a qubit permutation. For
general independent input signatures it is a binary linear change of
basis, followed by the placement into target coordinates.

## Upper bound and rounding

Fix an arbitrary invertible binary map $`M`$. The basis-overlap
formula in the [model](model.md) bounds the score of any Clifford with
this signature map by its total matched squared weight, denoted
$`R(M)`$; this value is attained by a real Clifford. A vertex $`i`$
is captured if $`Mv_i\in S`$; write $`A\subseteq V`$ for
all captured vertices. An edge $`ij`$ is matched if
$`M(v_i+v_j)\in S`$. First keep only matched edges for which both
endpoint vertices are captured:

```math
F_A=\{ij\in E:\ i,j\in A,\ M(v_i+v_j)\in S\}.
```

### The three-signature geometry

Within one path block, denote its singleton signatures by
$`e_1,\ldots,e_L`$ in their path order. The only triples of
distinct signatures in its target set that sum to zero over
$`\mathbb F_2`$ are

```math
T_r=\{e_r,e_{r+1},e_r+e_{r+1}\},\qquad 1\le r\lt L.
```

To see this, parity excludes a triple with one or three singleton
signatures. A triple with two singletons must have their sum as its
third member, and that sum belongs to the target precisely when the
singletons are adjacent. A triple of pair signatures cannot sum to zero:
the pair signatures are the edge-incidence vectors of a path over
$`\mathbb F_2`$ and are linearly independent (take the leftmost
edge with nonzero coefficient and inspect its left endpoint). Nor can
a triple span distinct path blocks: distinct blocks have disjoint
coordinate supports, and a nonzero contribution in one block cannot
cancel another block's contribution.

A captured edge in $`F_A`$ yields three members
$`Mv_i,Mv_j,M(v_i+v_j)`$ of $`S`$ summing to zero.
It therefore identifies exactly one $`T_r`$. The transformed
heavy vectors are independent, so no triangle $`T_r`$ contains
three heavy vectors. Each captured edge uses two of them, and distinct
captured edges identify distinct triangles.

A singleton member of a triangle occurs in at most two of these
triangles, while a pair member occurs in only one. Thus each vertex
of $`F_A`$ has degree at most two. A cycle of distinct edges
would give a cycle of distinct triangles, consecutive triangles
intersecting at the captured heavy vector of the shared vertex.
But the intersection graph of the triangles of a path block is a path
itself: $`T_r`$ intersects $`T_s`$ exactly when
$`|r-s|=1`$ for distinct indices. Triangles from different blocks
do not intersect. Hence such a cycle is impossible.

It follows that $`F_A`$ is a linear forest on the captured vertices
(add isolated captured vertices that have no retained edge). Every
component is contained in one target block, since each matched edge
stays within one block. In block $`j`$, the number of captured
heavy vectors cannot exceed $`L_j`$: the complete heavy family is
linearly independent after applying $`M`$, and vectors supported
in that block lie in an $`L_j`$-dimensional subspace.

### Rounding every heavy vector to a singleton

Retain the paths and isolates of $`F_A`$ in their existing target
blocks. Append every formerly uncaptured vertex in $`V\setminus A`$
as an isolate to any block with free vertex capacity. This is possible
because the total capacity is at least $`n`$, and none of the
blocks was overfilled. Denote the resulting packable spanning linear
forest by $`F`$.

In each block, concatenate the vertex sequences of the retained paths
and isolates into consecutive singleton slots, with an arbitrary
ordering and orientation of the components. The resulting distinct
singleton targets for all $`n`$ heavy vectors are linearly
independent. The supplied $`v_i`$ are independent as well. Completing
both lists to bases gives an invertible binary map $`M_0`$ with these
specified images. The matching Clifford can be chosen real by Gaussian
elimination, as in the [model](model.md).

Every edge in $`F_A`$ is now matched: its endpoints occupy adjacent
singleton slots in the same block. The new score therefore obeys

```math
R(M_0)\ge\sum_{i\in V}a_i+\sum_{ij\in F_A}b_{ij}.
```

The old score is at most the captured-heavy reward, the reward of
$`F_A`$, and the total light weight touching uncaptured vertices:

```math
\begin{aligned}
R(M)&\le\sum_{i\in A}a_i+
\sum_{ij\in F_A}b_{ij}+
\sum_{i\notin A}\;\sum_{j:\,ij\in E}b_{ij}\\
&\le\sum_{i\in V}a_i+\sum_{ij\in F_A}b_{ij}\le R(M_0).
\end{aligned}
```

The first inequality may double-count edges with both endpoints
uncaptured, which only weakens the upper bound. The second inequality
uses the weight condition. If the original Clifford has phases that
reduce its score below the matched-weight value, its true score is also
bounded by this argument. All operations in the rounding use only
polynomial-time signature tests, path extraction, block placement, and
binary elimination.

Since the retained edge set, augmented by isolated vertices, is packable,
every map satisfies the proposed upper bound.

## Attainment

Take a maximum-weight member of $`\mathcal F_{\boldsymbol L}`$.
Within each assigned block concatenate its path components. Map the
input heavy vectors to those distinct singleton slots, and complete
the two bases as above. Every forest edge is matched with its full
weight and every heavy vector is captured. The score is at least the
claimed optimum. The upper bound establishes equality; incidental
additional matched edges cannot exceed it.

For a single connected target path of length at least $`n`$,
every spanning linear forest fits, so no packing condition remains:

```math
R^*=\sum_i a_i+\mathrm{LF}_{b}(G),
\qquad
\mathrm{LF}_{b}(G)=\max_{F\;\text{linear forest}}
\sum_{ij\in F}b_{ij}.
```

With several short paths, one must retain the capacity condition. For
example, a three-vertex source path and target block lengths two and one
cannot retain both of its edges; merely having three target slots
does not suffice.

For the unweighted source family with
$`a_i=4`$, $`b_{ij}=1`$, and maximum degree at most three,
each vertex satisfies the weight condition with strict margin. Then
the exact result is $`R^*=4n+\mathrm{LF}(G)`$. If one omits
$`k`$ heavy signatures from the target, the rounding increases
the matched-weight score by at least $`k`$. This is an
optimality theorem over all reference-preserving Cliffords, not an
assumption that only qubit permutations need be searched.

The theorem does not claim this reduction for arbitrary weights lacking
the domination condition, arbitrary target topologies with additional
three-signature circuits, or general higher-order derivatives.
