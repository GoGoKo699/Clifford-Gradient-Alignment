# Initial gradients as a binary alignment problem

The task is to choose one reference-preserving Clifford transformation of a
known Hamiltonian before a *fixed* shallow variational circuit is run. The
objective here is the squared Euclidean norm of the independent initial
energy derivatives, not the final variational energy, the number of optimizer
iterations, or the cost of measuring the transformed Hamiltonian.

This objective is the one introduced for Clifford-based Hamiltonian engineering
by Sun, Cheng, and Li ([J. Chem. Theory Comput. 20, 695–707 (2024)](https://doi.org/10.1021/acs.jctc.3c00886)),
in their equations (9)–(10) and (16)–(18). We study the exact optimization of its
fixed-ansatz subproblem.

## Reference and fixed circuit

Let the register have $`N`$ qubits. A computational-basis reference can be moved
to $`|0^N\rangle`$ by known single-qubit bit flips. We use this shifted
basis throughout. The supplied Hamiltonian $`H`$ is Hermitian, with real
computational-basis transition amplitudes from the reference:

```math
h_x=\langle x|H|0^N\rangle\in\mathbb R,\qquad
x\in\mathbb F_2^N.
```

Only the off-diagonal amplitudes matter to the following gradient score; the
reference energy $`h_0`$ is unconstrained. The input Hamiltonian may be
specified by an explicit Pauli list or by a polynomial-size description from
which these nonzero transition amplitudes can be computed.

The fixed circuit has one independent angle for each generator in a set
$`\{Q_t\}`$, and every variable gate is the Pauli rotation
$`\exp(-i\theta_t Q_t/2)`$. The circuit is the product of these rotations
in a fixed order, so that $`V(0)=I`$. We choose distinct nonzero bit
signatures $`t`$ with generators satisfying
$`Q_t|0^N\rangle=i|t\rangle`$. Its tangent vectors are therefore

```math
\left.\partial_{\theta_t}V(\theta)|0^N\rangle\right|_{\theta=0}
=\frac{1}{2}|t\rangle.
```

They are mutually orthogonal and have equal norm $`1/2`$. No
redundant tangent directions are counted. If $`C`$ is a Clifford that
fixes the reference up to a global phase, set
$`H_C=C^\dagger H C`$. With energy
$`E_C(\theta)=\langle 0^N|V(\theta)^\dagger H_C V(\theta)|0^N\rangle`$,
the exact initial derivative is

```math
g_t(C)=\left.\partial_{\theta_t}E_C(\theta)\right|_{\theta=0}
=\mathrm{Re}\langle t|H_C|0^N\rangle.
```

The factor of $`1/2`$ in the circuit rotation is offset by the two
terms in the derivative of the expectation. We optimize
$`R(C)=\sum_t |g_t(C)|^2`$, with exactly this normalization.

## All admissible Cliffords, including phases

A reference-preserving Clifford normalizes the group of stabilizers
$`Z^z`$ of $`|0^N\rangle`$. More precisely,
$`C^\dagger Z^z C=Z^{Az}`$ for an invertible binary map $`A`$:
it is a Pauli that stabilizes the reference, and conjugation acts bijectively
on this group. This excludes any minus sign on these stabilizers.

The computational-basis rays are the simultaneous one-dimensional
eigenspaces of these commuting Paulis. Indeed, $`Z^z C|x\rangle=C Z^{Az}|x\rangle`$ has eigenvalue
$`(-1)^{z\cdot A^{\mathsf T}x}`$ on the state $`C|x\rangle`$.
Thus $`C`$ permutes the rays by the invertible binary linear map
$`A^{\mathsf T}`$, with some unit-modulus phases. Write its inverse signature action as
$`M\in\mathrm{GL}(N,2)`$, so that, after removing the irrelevant
global phase,

```math
C^\dagger|x\rangle=e^{i\phi(x)}|Mx\rangle,
\qquad C|0^N\rangle=|0^N\rangle.
```

It follows that

```math
g_t(C)=\mathrm{Re}\left[e^{i\phi(M^{-1}t)}
h_{M^{-1}t}\right],\qquad
|g_t(C)|^2\le |h_{M^{-1}t}|^2.
```

Conversely, every invertible binary $`M`$ is the signature action of a
real reference-preserving Clifford with all these phases equal to one.
Gaussian elimination over $`\mathbb F_2`$ expresses it using CNOT
gates and swaps. Since the supplied $`h_x`$ are real, this choice
simultaneously saturates every squared-gradient bound. Thus even allowing
all diagonal Clifford phases, and not merely real transformations, gives
the exact classical matching problem

```math
\max_C R(C)
=\max_{M\in\mathrm{GL}(N,2)}
\sum_{x\ne 0}|h_x|^2\,\mathbf{1}\{Mx\in S\},
```

where $`S`$ is the target signature set. The reality assumption is
important for this equality; for general complex transition amplitudes the
right-hand side remains an upper bound but need not be simultaneously
attainable using these fixed real tangent directions.

## Path signatures and their realization

Let $`e_1,\ldots,e_L`$ denote the unit vectors for a path of $`L`$
active qubits, among the $`N\ge L`$ available qubits. Its target set
is

```math
S_L=\{e_i:1\le i\le L\}
\cup\{e_i+e_{i+1}:1\le i\lt L\}.
```

Choose $`Q_{e_i}=Y_i`$ and
$`Q_{e_i+e_{i+1}}=Y_iX_{i+1}`$. With the usual Pauli convention,
both act on the reference to give $`i`$ times the desired basis
ket. All $`2L-1`$ angles are independent. To realize the circuit,
schedule the single-qubit rotations in one parallel layer, then the
two-qubit rotations on odd edges, then those on even edges. Each two-qubit
Pauli rotation is a local-basis conjugate of a ZZ rotation, implemented
using two CNOTs and a local rotation. Therefore the circuit uses exactly
$`2(L-1)`$ CNOTs in this implementation, with four entangling layers
on the path. Basis changes and local rotations also have constant total
depth.

For disjoint path blocks, take the union of the signature sets on their
disjoint coordinate sets. The same scheduling works in parallel on all
blocks. Other register qubits can remain idle.

The Hamiltonian transformation itself is done classically in the specified
task. Conjugating an explicit Pauli list by the Clifford preserves its
Pauli-term count (after combining duplicates) and costs polynomial
classical work. The circuit that physically prepares the corresponding
state in the *original* basis would additionally need to realize $`C`$
and is not included in the shallow ansatz count. The transformed Pauli
operators may have increased support; measurement grouping, readout
circuits and shot costs are not bounded by this ansatz-depth statement.

## A graph instance

Take a simple graph $`G=(V,E)`$ on $`n`$ vertices, with
$`N\ge n`$, and an independent family of binary signatures
$`v_1,\ldots,v_n`$. Use nonzero transition amplitudes only at those
signatures and at pair sums $`v_i+v_j`$ for edges of $`G`$.
Define the corresponding squared weights

```math
a_i=|h_{v_i}|^2,\qquad b_{ij}=|h_{v_i+v_j}|^2.
```

Independence and graph simplicity ensure that all these nonzero signatures
are distinct. Signs of real amplitudes do not affect the alignment reward.
The unweighted hard family on $`n`$ qubits uses
$`v_i=e_i`$ and Hamiltonian

```math
H_G=-2\sum_{i\in V}X_i-\sum_{ij\in E}X_iX_j,
\qquad a_i=4,\quad b_{ij}=1.
```

Every term commutes. This particular sign choice also makes its ground
state trivial: $`|+\rangle^{\otimes n}`$ independently minimizes
every term and has energy $`-2n-|E|`$. Nonzero single-site fields
make this product ground state unique. This is deliberately different
from arbitrary commuting X-Ising Hamiltonians, whose energy minimization
can itself be difficult. Here the ground state and minimum energy are
already known, yet [selection of the best initial tangent-alignment
Clifford](rounding.md) remains a nontrivial combinatorial problem.
