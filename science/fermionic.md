# A number-preserving fermionic realization

The [graph Hamiltonian](model.md) demonstrates hardness of initial
gradient alignment even when the original many-body ground state is
already known. Its reference is a computational basis state, not a
Hartree–Fock minimum for that qubit Hamiltonian. The following separate
realization places the same transition-signature problem in a
number-preserving electronic-structure model with a rigorously known
global Hartree–Fock minimum. The model has general one- and two-body
fermionic integrals; we do not assume that these particular integrals
arise from the Coulomb interaction of any physical molecule.

## Orbitals and paired double excitations

Use $`n+1`$ initially occupied spin orbitals
$`0,1,\ldots,n`$ and $`n+1`$ virtual spin orbitals
$`0',1',\ldots,n'`$, with $`n+1`$ fermions. Fix the
orbital ordering for occupation-basis signs. The reference
$`|\Phi\rangle`$ is the determinant occupying all unprimed
orbitals and none of the primed orbitals. Denote its virtual
occupation operator by

```math
N_{\mathrm v}=\sum_{r=0}^{n}a_{r'}^\dagger a_{r'}.
```

Here $`a_p,a_p^\dagger`$ obey the canonical fermionic
anticommutation relations. Define the double-excitation operators

```math
D_i=a_{0'}^\dagger a_{i'}^\dagger a_i a_0,
\qquad
D_{ij}=a_{i'}^\dagger a_{j'}^\dagger a_j a_i
\quad(i\lt j).
```

Both these operators and their adjoints conserve total particle number.
Let $`\alpha_i,\beta_{ij}`$ be real coefficients and take a gap
$`\Lambda>0`$ specified below:

```math
H_{\mathrm f}=\Lambda N_{\mathrm v}
+\sum_i\alpha_i(D_i+D_i^\dagger)
+\sum_{ij\in E}\beta_{ij}(D_{ij}+D_{ij}^\dagger).
```

A fixed ordering determines a real sign for the matrix element of
each listed excitation on the reference. These signs can be absorbed
into the real coefficients if a particular transition-amplitude sign
is desired; only the squared magnitudes will matter.

Shift the occupation-basis reference to the all-zero qubit word by
bit flips on the initially occupied orbitals. Write $`e_p`$ for
the unit vector at orbital $`p`$. The signature of the excitation
$`D_i`$ is then

```math
v_i=e_0+e_{0'}+e_i+e_{i'}.
```

The signature of $`D_{ij}`$ is

```math
v_i+v_j=e_i+e_{i'}+e_j+e_{j'}.
```

The family $`v_1,\ldots,v_n`$ is linearly independent because the
coordinates at the unprimed orbitals $`1,\ldots,n`$ distinguish
its members. The diagonal term annihilates the reference and the
adjoints of the excitation operators also annihilate it. Hence the
only off-diagonal amplitudes from the reference are the stated graph
signatures, with magnitudes $`|\alpha_i|`$ and
$`|\beta_{ij}|`$. There are no single-excitation amplitudes.
Setting

```math
|\alpha_i|^2=a_i,\qquad |\beta_{ij}|^2=b_{ij}
```

realizes the weighted graph model of the [rounding theorem](rounding.md).

## A global Hartree–Fock minimum, not just vanishing singles

We prove that when

```math
\Lambda>W:=\sum_i|\alpha_i|+\sum_{ij\in E}|\beta_{ij}|,
```

the reference $`|\Phi\rangle`$ uniquely minimizes the expectation
of $`H_{\mathrm f}`$ over normalized Slater determinants of the
specified particle number, up to the phase of the determinant. Thus
one need not assume that absence of single-excitation matrix elements
by itself certifies a global Hartree–Fock optimum.

Let $`P`$ be the one-particle density matrix of any such
determinant, using
$`P_{pq}=\langle a_q^\dagger a_p\rangle`$. It is an
orthogonal projector of rank $`n+1`$. Partition it by unprimed
and primed orbital subspaces, and set

```math
x=\mathrm{Tr}\,P_{\mathrm{vv}}
=\langle N_{\mathrm v}\rangle\ge0.
```

From $`P^2=P`$ we obtain

```math
\|P_{\mathrm{vo}}\|_{\mathrm F}^2
=\mathrm{Tr}\,(P_{\mathrm{vv}}-P_{\mathrm{vv}}^2)\le x.
```

For any one of the displayed double excitations, Wick's rule for
Slater determinants expresses its expectation as a two-by-two
determinant of the off-diagonal occupied–virtual block of $`P`$
(or its adjoint under this index convention). For example,

```math
\langle a_{p'}^\dagger a_{q'}^\dagger a_q a_p\rangle
=P_{p,p'}P_{q,q'}-P_{q,p'}P_{p,q'}.
```

For a two-by-two matrix $`B`$ with singular values
$`s_1,s_2`$, its determinant satisfies

```math
|\det B|=s_1s_2
\le\frac{s_1^2+s_2^2}{2}
=\frac{\|B\|_{\mathrm F}^2}{2}.
```

Since $`B`$ is a submatrix of one of the occupied–virtual
blocks, each excitation expectation has magnitude at most $`x/2`$,
and the magnitude of the corresponding Hermitian excitation plus
adjoint expectation is at most $`x`$. Triangle inequality
therefore yields

```math
\langle H_{\mathrm f}\rangle
\ge(\Lambda-W)x.
```

The reference has $`x=0`$ and energy zero. With
$`\Lambda>W`$ every determinant with $`x>0`$ has
strictly larger energy. If $`x=0`$, then the positive
semidefinite virtual block vanishes; the projector relation forces the
off-diagonal blocks to vanish as well. Its rank fills the entire
unprimed orbital subspace. The determinant is consequently the
reference up to phase. This establishes the claimed global
Hartree–Fock minimum, including arbitrary orbital rotations.

For the unweighted subcubic family,
$`|\alpha_i|=2`$, $`|\beta_{ij}|=1`$, so the integer
gap $`\Lambda=2n+|E|+1`$ is sufficient. The number of integrals
is linear in $`n`$ for subcubic graphs, and the gap and all
coefficients have polynomial-size descriptions. This proof does not
assert that the correlated many-body ground state equals the
Hartree–Fock reference.

## Number preservation after encoding

Apply the rounding theorem with a single path of $`n`$ active
qubits among the $`2n+2`$ occupation-encoding qubits. It maps the
independent signatures $`v_i`$ to distinct singleton slots in that
path. The remaining qubits are idle. The optimized variational
circuit may then be interpreted in the original occupation basis by
applying the real Clifford $`C`$ (where $`H_C=C^\dagger H C`$ in the
shifted basis), followed by undoing the shift of reference.

Every bitstring in the binary span of the $`v_i`$ toggles the
unprimed and primed occupancy of each involved pair $`(i,i')`$
together; it toggles the common pair $`(0,0')`$ just when the
number of chosen heavy signatures is odd. Thus each pair always has
one electron, and every computational-basis ket in this encoded
subspace has exactly $`n+1`$ electrons. The entire inverse-encoded
variational state is therefore particle-number preserving for any
angles on these active qubits, not only to first order at the
reference.

More precisely, the encoded circuit acts on the coordinate span of
the mapped heavy vectors when all additional qubits remain idle.
Its inverse image is the span of the occupation words just described.
The fermionic Hamiltonian also leaves this subspace invariant: each
allowed excitation or adjoint changes a word by one of the heavy
signatures or by an edge pair-sum, or annihilates it; the diagonal term
preserves each word.

For multiple path blocks the same statement holds when all
parameterized coordinates are exactly the singleton slots assigned
to heavy vectors, with any unused slots and crossing-to-unused-slot
rotations turned off. No general number-preservation claim is made
for arbitrary unrounded Cliffords or extra variable gates on
additional coordinates.

## Resources and scope

In a Jordan–Wigner occupation encoding the model has $`2n+2`$
qubits; every one-body diagonal term is a short Pauli expression and
every displayed Hermitian quartic excitation is a sum of at most
16 Pauli words. Therefore the explicit list contains
$`O(n+|E|)`$ terms before or after the Clifford transformation.
This is a term-count statement, not a locality guarantee: the
Jordan–Wigner strings and transformed Pauli terms can be long. The
path circuit has $`2(n-1)`$ CNOTs in the stated realization;
classical selection and Hamiltonian transformation are separate.

The exact reward and complexity results apply to this family of
general number-preserving quadratic-plus-quartic Hamiltonians. We
do not claim a hardness result restricted to Coulomb-representable
molecular integrals, arbitrary ansatz architectures, final optimized
energies, or the joint cost of exact gradient alignment and cheap
quantum measurements.
